"""Generate the public brand banner and catalog-based charts."""
from collections import Counter
from copy import deepcopy
from pathlib import Path
import json
import xml.etree.ElementTree as ET

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parents[1]
NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
BG, CARD, TEXT, TEAL, BLUE = "#00242d", "#052d37", "#eee8d5", "#2aa198", "#268bd2"


def normalize_svg(path):
    # Matplotlib emits trailing spaces inside multiline path attributes.
    # Newlines retain the separators without creating whitespace-only diffs.
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf-8", newline="\n")


def banner():
    svg = ET.Element(f"{{{NS}}}svg", {"viewBox": "0 0 1440 280", "width": "1440", "height": "280", "role": "img"})
    ET.SubElement(svg, f"{{{NS}}}title").text = "a t r i a — a shared identity for everyday apps"
    ET.SubElement(svg, f"{{{NS}}}rect", {"width": "1440", "height": "280", "fill": BG})
    rune = ET.parse(ROOT / "assets/branding/atria-rune.svg").getroot()
    group = ET.SubElement(svg, f"{{{NS}}}g", {"transform": "translate(70 50) scale(3)", "fill": "none"})
    for child in rune:
        if child.tag.endswith("path"):
            group.append(deepcopy(child))
    font = TTFont(ROOT / "assets/branding/josefin-sans.ttf")
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    scale = 76 / font["head"].unitsPerEm
    x = 245
    for character in "atria":
        name = cmap[ord(character)]
        pen = SVGPathPen(glyphs)
        glyphs[name].draw(pen)
        ET.SubElement(svg, f"{{{NS}}}path", {"d": pen.getCommands(), "fill": TEXT, "transform": f"translate({x:.3f} 136) scale({scale:.8f} {-scale:.8f})"})
        x += font["hmtx"].metrics[name][0] * scale + 76 * .3
    font.close()
    ET.SubElement(svg, f"{{{NS}}}text", {"x": "245", "y": "192", "fill": "#93a1a1", "font-family": "Arial, sans-serif", "font-size": "26"}).text = "A shared identity for everyday apps"
    (ROOT / "assets/branding/atria-banner.svg").write_bytes(ET.tostring(svg, encoding="utf-8", xml_declaration=True) + b"\n")


def charts():
    applications = json.loads((ROOT / "data/applications.json").read_text())["applications"]
    surfaces = Counter(a["surface"] for a in applications)
    ownership = Counter(a["implementation"] for a in applications)
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "svg.fonttype": "path", "svg.hashsalt": "atria-public-profile"})
    figure, axes = plt.subplots(1, 2, figsize=(12, 4.8), facecolor=BG)
    panels = [
        ("Where the interfaces run", ["Browser", "Windows"], [surfaces["browser"], surfaces["windows"]]),
        ("How the interfaces are built", ["Custom applications", "Upstream integrations"], [ownership["custom"], ownership["upstream"]]),
    ]
    for axis, (title, labels, values) in zip(axes, panels):
        axis.set_facecolor(BG)
        bars = axis.barh(labels, values, height=.48, color=[TEAL, BLUE])
        axis.invert_yaxis()
        axis.set_xlim(0, len(applications))
        axis.set_xticks(range(0, len(applications) + 1))
        axis.set_xlabel("Interfaces", color="#93a1a1", labelpad=12)
        axis.set_title(title, color=TEXT, fontsize=16, fontweight="bold", loc="left", pad=22)
        axis.tick_params(axis="both", colors=TEXT, length=0, pad=10)
        axis.grid(axis="x", color="#244751", linewidth=.8)
        axis.set_axisbelow(True)
        for spine in axis.spines.values():
            spine.set_visible(False)
        for bar, value in zip(bars, values):
            axis.text(value + .16, bar.get_y() + bar.get_height() / 2, str(value), va="center", color=TEXT, fontsize=16, fontweight="bold")
    figure.suptitle("The Atria application collection", color=TEXT, fontsize=22, fontweight="bold", x=.075, ha="left", y=.98)
    figure.text(.075, .03, f"{len(applications)} documented interfaces · Catalog composition, without live usage or infrastructure measurements", color="#93a1a1", fontsize=11)
    figure.subplots_adjust(left=.18, right=.96, top=.76, bottom=.22, wspace=.9)
    target = ROOT / "assets/charts/application-profile"
    figure.savefig(target.with_suffix(".svg"), facecolor=BG, metadata={"Date": None, "Creator": "Atria documentation"})
    figure.savefig(target.with_suffix(".png"), dpi=180, facecolor=BG, metadata={"Software": "Atria documentation"})
    normalize_svg(target.with_suffix(".svg"))
    plt.close(figure)
    (ROOT / "data/chart-summary.json").write_bytes((json.dumps({"interfaces": len(applications), "surface": dict(surfaces), "implementation": dict(ownership)}, indent=2) + "\n").encode())


def service_chart():
    groups = json.loads((ROOT / "data/services.json").read_text(encoding="utf-8"))["groups"]
    labels = [group["label"] for group in groups]
    counts = [len(group["services"]) for group in groups]
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 13, "svg.fonttype": "path", "svg.hashsalt": "atria-public-services"})
    figure, axis = plt.subplots(figsize=(12, 7.4), facecolor=BG)
    axis.set_facecolor(BG)
    bars = axis.barh(labels, counts, height=.55, color=TEAL)
    axis.invert_yaxis()
    axis.set_xlim(0, max(counts) + 1)
    axis.set_xticks(range(max(counts) + 2))
    axis.set_xlabel("Documented service entries", color="#93a1a1", labelpad=12)
    axis.tick_params(axis="both", colors=TEXT, length=0, pad=12)
    axis.grid(axis="x", color="#244751", linewidth=.8)
    axis.set_axisbelow(True)
    for spine in axis.spines.values():
        spine.set_visible(False)
    for bar, count in zip(bars, counts):
        axis.text(count + .12, bar.get_y() + bar.get_height() / 2, str(count), va="center", color=TEXT, fontsize=16, fontweight="bold")
    figure.suptitle("The server service landscape", color=TEXT, fontsize=22, fontweight="bold", x=.075, ha="left", y=.96)
    figure.text(.075, .88, f"{sum(counts)} logical service entries across {len(groups)} domains", color="#93a1a1", fontsize=13)
    figure.text(.075, .035, "Stack dependencies and related host units are grouped. Counts describe the public catalog, not live containers.", color="#93a1a1", fontsize=11)
    figure.subplots_adjust(left=.3, right=.95, top=.82, bottom=.16)
    target = ROOT / "assets/charts/service-landscape"
    figure.savefig(target.with_suffix(".svg"), facecolor=BG, metadata={"Date": None, "Creator": "Atria documentation"})
    figure.savefig(target.with_suffix(".png"), dpi=180, facecolor=BG, metadata={"Software": "Atria documentation"})
    normalize_svg(target.with_suffix(".svg"))
    plt.close(figure)
    summary = {"service_entries": sum(counts), "groups": {group["id"]: len(group["services"]) for group in groups}}
    (ROOT / "data/service-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    banner()
    charts()
    service_chart()
    print("Generated the Atria banner, application profile and server landscape charts.")
