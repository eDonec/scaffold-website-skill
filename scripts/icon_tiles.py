import argparse
import os
import re
import sys
import xml.etree.ElementTree as ET

SVG = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", "http://www.w3.org/2000/svg")
SKIP = {"title", "desc", "metadata"}


def inner(path):
    root = ET.parse(path).getroot()
    vb = root.get("viewBox", "0 0 24 24").split()
    side = float(vb[2])
    sw = root.get("stroke-width", "1.75")
    parts = []
    for el in root:
        if el.tag.replace(SVG, "") in SKIP:
            continue
        parts.append(ET.tostring(el, encoding="unicode"))
    body = "".join(parts)
    body = re.sub(r'\sxmlns="[^"]+"', "", body)
    body = body.replace("currentColor", "{stroke}")
    return side, sw, body


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("icons", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tile", required=True)
    ap.add_argument("--stroke", required=True)
    ap.add_argument("--size", type=int, default=96)
    ap.add_argument("--radius", type=int, default=0)
    ap.add_argument("--prefix", default="tile-")
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)
    for path in a.icons:
        side, sw, body = inner(path)
        scale = (a.size / 2) / side
        offset = a.size / 4
        body = body.replace("{stroke}", a.stroke)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{a.size}" height="{a.size}" '
            f'viewBox="0 0 {a.size} {a.size}">'
            f'<rect width="{a.size}" height="{a.size}" rx="{a.radius}" fill="{a.tile}"/>'
            f'<g transform="translate({offset:g} {offset:g}) scale({scale:g})" fill="none" '
            f'stroke="{a.stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            f"{body}</g></svg>"
        )
        name = a.prefix + os.path.basename(path)
        with open(os.path.join(a.out, name), "w", encoding="utf-8") as f:
            f.write(svg)
        print(name)


if __name__ == "__main__":
    sys.exit(main())
