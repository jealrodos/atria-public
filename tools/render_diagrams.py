"""Render authored Mermaid sources with an isolated browser and export SVG/PNG."""
import base64
import hashlib
from html.parser import HTMLParser
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
import urllib.request
import xml.etree.ElementTree as ET

import resvg_py

ROOT = Path(__file__).resolve().parents[1]
MERMAID_VERSION = "11.12.2"


class Result(HTMLParser):
    def __init__(self):
        super().__init__()
        self.active = False
        self.parts = []
    def handle_starttag(self, tag, attrs):
        if tag == "pre" and dict(attrs).get("id") == "result":
            self.active = True
    def handle_endtag(self, tag):
        if tag == "pre":
            self.active = False
    def handle_data(self, value):
        if self.active:
            self.parts.append(value)


def browser():
    if os.environ.get("ATRIA_DOCS_BROWSER"):
        return os.environ["ATRIA_DOCS_BROWSER"]
    for name in ["google-chrome", "chromium", "chromium-browser", "msedge", "chrome"]:
        if executable := shutil.which(name):
            return executable
    for variable, relative in [
        ("PROGRAMFILES", "Google/Chrome/Application/chrome.exe"),
        ("PROGRAMFILES(X86)", "Microsoft/Edge/Application/msedge.exe"),
    ]:
        candidate = Path(os.environ.get(variable, "")) / relative
        if candidate.is_file():
            return str(candidate)
    raise RuntimeError("Set ATRIA_DOCS_BROWSER to an installed Chrome/Chromium executable.")


def main():
    definitions = {p.stem: p.read_text(encoding="utf-8") for p in sorted((ROOT / "diagrams").glob("*.mmd"))}
    config = json.loads((ROOT / "data/mermaid-config.json").read_text())
    with tempfile.TemporaryDirectory(prefix="atria-docs-render-") as folder:
        temporary = Path(folder).resolve()
        with urllib.request.urlopen(f"https://registry.npmjs.org/mermaid/{MERMAID_VERSION}", timeout=30) as response:
            package = json.load(response)
        with urllib.request.urlopen(package["dist"]["tarball"], timeout=45) as response:
            archive = response.read()
        algorithm, expected = package["dist"]["integrity"].split("-", 1)
        assert algorithm == "sha512" and base64.b64encode(hashlib.sha512(archive).digest()).decode() == expected
        with tarfile.open(fileobj=io.BytesIO(archive), mode="r:gz") as bundle:
            for member in bundle.getmembers():
                if member.isfile() and member.name.startswith("package/dist/"):
                    target = (temporary / member.name).resolve()
                    assert target.is_relative_to(temporary)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(bundle.extractfile(member).read())
        script = (temporary / "package/dist/mermaid.min.js").as_uri()
        source = json.dumps(definitions).replace("<", "\\u003c")
        page = temporary / "render.html"
        page.write_text(
            '<!doctype html><meta charset="utf-8"><pre id="result"></pre><script src="' + script + '"></script><script>'
            + "const definitions=" + source + ";const config=" + json.dumps(config) + ";"
            + "mermaid.initialize(config);(async()=>{const rows={};try{for(const [name,text] of Object.entries(definitions)){"
            + "const result=await mermaid.render('atria-'+name,text);rows[name]=result.svg;}"
            + "const bytes=new TextEncoder().encode(JSON.stringify({ok:true,rows}));let raw='';for(const byte of bytes)raw+=String.fromCharCode(byte);document.getElementById('result').textContent=btoa(raw);"
            + "}catch(error){document.getElementById('result').textContent=btoa(JSON.stringify({ok:false,error:String(error)}));}})();</script>",
            encoding="utf-8",
        )
        args = [browser(), "--headless=new", "--disable-gpu", "--disable-background-networking",
                "--no-first-run", "--no-default-browser-check", "--allow-file-access-from-files",
                "--user-data-dir=" + str(temporary / "profile"), "--virtual-time-budget=20000", "--dump-dom", page.as_uri()]
        result = subprocess.run(args, capture_output=True, timeout=90,
                                creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        if result.returncode:
            raise RuntimeError("The isolated diagram renderer failed.")
        parser = Result()
        parser.feed(result.stdout.decode("utf-8"))
        if not parser.parts:
            raise RuntimeError("The diagram renderer returned no result.")
        data = json.loads(base64.b64decode("".join(parser.parts)))
        assert data["ok"], data.get("error", "Mermaid render failed")
        assert set(data["rows"]) == set(definitions)
        for name, markup in data["rows"].items():
            svg = ET.fromstring(markup)
            assert not any(node.tag.endswith("foreignObject") for node in svg.iter())
            box = [float(v) for v in svg.get("viewBox").split()]
            svg.set("width", str(int(box[2] + 1)))
            svg.set("height", str(int(box[3] + 1)))
            svg.set("style", "background-color:#00242d")
            svg.set("role", "img")
            ET.register_namespace("", "http://www.w3.org/2000/svg")
            output = ET.tostring(svg, encoding="utf-8", xml_declaration=True) + b"\n"
            assert b"file:" not in output and str(temporary).encode() not in output
            target = ROOT / "assets/diagrams" / name
            target.with_suffix(".svg").write_bytes(output)
            png = resvg_py.svg_to_bytes(svg_string=output.decode(), zoom=2)
            target.with_suffix(".png").write_bytes(png)
            print("Rendered", name)
        provenance = {"mermaid": MERMAID_VERSION, "package_integrity": package["dist"]["integrity"],
                      "svg_labels": "text", "exports": sorted(definitions)}
        (ROOT / "data/render-provenance.json").write_bytes((json.dumps(provenance, indent=2) + "\n").encode())


if __name__ == "__main__":
    main()
