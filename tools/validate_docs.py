"""Validate public documentation links, visuals, catalog data and publication boundaries."""
from collections import Counter
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import struct
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
TEXT = {".md", ".mmd", ".json", ".py", ".yml", ".svg", ".txt", ".html"}
ALLOWED = TEXT | {".png", ".ttf"}
FILES = {".gitignore", ".gitattributes", ".nojekyll"}
EXCLUDED = {".git", ".venv", ".cache", "__pycache__"}
HOSTS = {"github.com", "docs.github.com", "registry.npmjs.org", "gethomepage.dev",
         "home-assistant.io", "www.home-assistant.io", "actualbudget.org", "lucide.dev",
         "matplotlib.org", "www.w3.org", "w3.org", "mermaid.js.org", "creativecommons.org", "purl.org", "www.npl.co.uk"}
RULES = {
    "network address": re.compile(r"(?<![\w.])(?:\d{1,3}\.){3}\d{1,3}(?![\w.])"),
    "personal deployment domain": re.compile(r"\b(?:[a-z0-9-]+\.)+(?:xyz|lan|local)\b", re.I),
    "machine filesystem path": re.compile(r"(?<![A-Z0-9])(?:[A-Z]:[\\/]|/(?:home|Users|mnt|docker)/)", re.I),
    "file URI": re.compile(r"file:/{2,}", re.I),
    "private key": re.compile(r"-----BEGIN (?:[A-Z ]+ )?PRIVATE KEY-----"),
    "email address": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
}


def files():
    return sorted(p for p in ROOT.rglob("*") if p.is_file() and not (set(p.relative_to(ROOT).parts) & EXCLUDED))


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
        self.errors = []

    def handle_starttag(self, tag, attrs):
        if tag in {"script", "iframe", "form", "object", "embed"}:
            self.errors.append("unexpected active HTML element")
        for name, value in attrs:
            if name.startswith("on"):
                self.errors.append("unexpected HTML event handler")
            if name in {"src", "href"} and value:
                self.links.append(value)
            if name == "id" and value:
                if value in self.ids:
                    self.errors.append("duplicate HTML identifier")
                self.ids.add(value)


def main():
    errors = []
    all_files = files()
    diagrams = {p.stem for p in (ROOT / "diagrams").glob("*.mmd")}
    for path in all_files:
        relative = path.relative_to(ROOT).as_posix()
        if path.suffix not in ALLOWED and path.name not in FILES:
            errors.append(relative + ": unapproved file type")
        if path.name.startswith(".env") or path.name in {"TASK_STATE.json", "production-map.json", "inventory.json", "deployment.json"}:
            errors.append(relative + ": runtime or private inventory filename")
        if path.suffix in TEXT:
            text = path.read_text(encoding="utf-8")
            if relative != "assets/branding/OFL.txt":
                for label, pattern in RULES.items():
                    if pattern.search(text):
                        errors.append(relative + ": " + label)
                for url in re.findall(r"https?://[^\s<>\"')\]]+", text):
                    host = urlsplit(url.rstrip(".,;")).hostname
                    if host not in HOSTS and not (host or "").endswith(".invalid"):
                        errors.append(relative + ": URL outside the reviewed public hosts")
            if path.suffix == ".md":
                links = re.findall(r"\]\(([^)]+)\)", text) + re.findall(r'(?:src|href)="([^"]+)"', text)
                for target in links:
                    if urlsplit(target).scheme or target.startswith("#"):
                        continue
                    destination = (path.parent / unquote(urlsplit(target).path)).resolve()
                    if not destination.is_relative_to(ROOT.resolve()) or not destination.exists():
                        errors.append(relative + ": missing or escaping local link")
            if path.suffix == ".html":
                site = SiteParser()
                site.feed(text)
                errors.extend(relative + ": " + error for error in site.errors)
                for target in site.links:
                    parts = urlsplit(target)
                    if parts.scheme:
                        if parts.scheme != "https" or parts.hostname not in HOSTS:
                            errors.append(relative + ": unapproved HTML URL")
                        continue
                    if parts.netloc:
                        errors.append(relative + ": unapproved external HTML URL")
                        continue
                    if not parts.path:
                        if parts.fragment and parts.fragment not in site.ids:
                            errors.append(relative + ": missing HTML anchor")
                        continue
                    destination = (path.parent / unquote(parts.path)).resolve()
                    if not destination.is_relative_to(ROOT.resolve()) or not destination.exists():
                        errors.append(relative + ": missing or escaping HTML link")
            if path.suffix == ".svg":
                try:
                    svg = ET.fromstring(text)
                    if not svg.tag.endswith("svg") or any(n.tag.endswith(("script", "foreignObject", "image")) for n in svg.iter()):
                        errors.append(relative + ": unsupported embedded SVG content")
                except ET.ParseError:
                    errors.append(relative + ": invalid SVG")
        elif path.suffix == ".png":
            data = path.read_bytes()
            if data[:8] != b"\x89PNG\r\n\x1a\n" or not all(struct.unpack_from(">II", data, 16)):
                errors.append(relative + ": invalid PNG")
            expected_diagram = path.parent == ROOT / "assets/diagrams" and path.stem in diagrams
            if not expected_diagram and relative not in {"assets/charts/application-profile.png", "assets/charts/service-landscape.png"}:
                errors.append(relative + ": unexpected raster asset")
        elif path.suffix == ".ttf" and relative != "assets/branding/josefin-sans.ttf":
            errors.append(relative + ": unexpected font asset")
    for name in diagrams:
        for suffix in [".svg", ".png"]:
            if not (ROOT / "assets/diagrams" / (name + suffix)).is_file():
                errors.append(name + ": missing diagram export")
    applications = json.loads((ROOT / "data/applications.json").read_text())["applications"]
    summary = json.loads((ROOT / "data/chart-summary.json").read_text())
    expected = {"interfaces": len(applications), "surface": dict(Counter(a["surface"] for a in applications)),
                "implementation": dict(Counter(a["implementation"] for a in applications))}
    if summary != expected or len({a["id"] for a in applications}) != len(applications):
        errors.append("Catalog/chart inconsistency")
    groups = json.loads((ROOT / "data/services.json").read_text(encoding="utf-8"))["groups"]
    services = [service for group in groups for service in group["services"]]
    service_summary = {"service_entries": len(services), "groups": {group["id"]: len(group["services"]) for group in groups}}
    if service_summary != json.loads((ROOT / "data/service-summary.json").read_text(encoding="utf-8")):
        errors.append("Service catalog/chart inconsistency")
    if len({s["id"] for s in services}) != len(services) or len({g["id"] for g in groups}) != len(groups):
        errors.append("Duplicate service or group identifier")
    if any(s["runtime"] not in {"native", "container", "mixed"} or not s["components"] for s in services):
        errors.append("Invalid service runtime or missing components")
    for name in ["application-profile", "service-landscape"]:
        for suffix in [".svg", ".png"]:
            if not (ROOT / "assets/charts" / (name + suffix)).is_file():
                errors.append(name + ": missing chart export")
    provenance = json.loads((ROOT / "data/render-provenance.json").read_text(encoding="utf-8"))
    if set(provenance["exports"]) != diagrams:
        errors.append("Diagram rendering provenance is out of date")
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    print(f"Validated {len(all_files)} public files, {len(diagrams)} diagram sets, {len(applications)} interfaces and {len(services)} service entries.")


if __name__ == "__main__":
    main()
