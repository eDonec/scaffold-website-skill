import argparse


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--base", required=True)
    ap.add_argument("--line", required=True)
    ap.add_argument("--band", required=True)
    ap.add_argument("--accent", required=True)
    ap.add_argument("--width", type=int, default=1600)
    ap.add_argument("--height", type=int, default=900)
    ap.add_argument("--spacing", type=int, default=64)
    ap.add_argument("--thickness", type=int, default=6)
    a = ap.parse_args()

    w, h, s, t = a.width, a.height, a.spacing, a.thickness
    rise = 2 * h
    parts = [f'<rect width="{w}" height="{h}" fill="{a.base}"/>']
    x = -rise - w
    while x < w + rise:
        parts.append(f'<path d="M{x} {h}L{x + rise} 0L{x + rise + t} 0L{x + t} {h}Z" fill="{a.line}"/>')
        x += s
    bx = int(w * 0.72)
    parts.append(f'<path d="M{bx} {h}L{w} {int(h * 0.62)}L{w} {int(h * 0.74)}L{bx + int(w * 0.11)} {h}Z" fill="{a.band}"/>')
    tx = int(w * 0.8)
    parts.append(f'<path d="M{tx} {h}L{w} {int(h * 0.78)}L{w} {int(h * 0.82)}L{tx + int(w * 0.035)} {h}Z" fill="{a.accent}"/>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">' + "".join(parts) + "</svg>"
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(svg)
    print(a.out)


if __name__ == "__main__":
    main()
