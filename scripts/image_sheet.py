import argparse
import os
import sys

from PIL import Image, ImageDraw

EXTS = (".jpg", ".jpeg", ".png", ".gif", ".webp")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("out")
    ap.add_argument("--min", type=int, default=150)
    ap.add_argument("--cols", type=int, default=6)
    a = ap.parse_args()

    items = []
    for name in sorted(os.listdir(a.folder)):
        if not name.lower().endswith(EXTS):
            continue
        path = os.path.join(a.folder, name)
        try:
            im = Image.open(path)
            w, h = im.size
            if w * h < a.min * a.min:
                continue
            items.append((name, im.convert("RGB"), w, h))
        except Exception as e:
            print(f"skip {name}: {e}", file=sys.stderr)

    if not items:
        sys.exit("no images at or above the minimum size")

    tw, th = 220, 190
    rows = (len(items) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * tw, rows * th), "white")
    d = ImageDraw.Draw(sheet)
    for i, (name, im, w, h) in enumerate(items):
        im.thumbnail((tw - 10, th - 34))
        x, y = (i % a.cols) * tw, (i // a.cols) * th
        sheet.paste(im, (x + 5, y + 5))
        d.text((x + 5, y + th - 28), f"{i} {name[-22:]}", fill="black")
        d.text((x + 5, y + th - 15), f"{w}x{h}", fill="#B3261E" if w < 600 else "#375225")
        print(i, name, w, h)
    sheet.save(a.out)
    print(f"{len(items)} images -> {a.out}")


if __name__ == "__main__":
    main()
