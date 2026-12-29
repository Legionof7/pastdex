#!/usr/bin/env python3
"""
Two helpers for pictures in a finding. Needs Pillow (`pip install pillow`) and, for `boxes`, PyYAML.

  python3 scripts/picture.py join left.jpg right.jpg --labels "Debt list" "Torn will" --out findings/assets/<id>/figure.webp
      Puts pictures side by side at the same height and labels them. Writes figure.webp (under 150 KB) and a sharper
      figure-large.webp (under 500 KB) that the page loads when a reader zooms in. Also works on one picture.

  python3 scripts/picture.py boxes findings/<id>.md
      Draws the entry's `viewer_data.highlights` on its picture, with a ruler in percent, so you can see if each box is in the
      right place. Add `--zoom 0 20 50 30` (left, top, width, height in percent) to look closer. The result goes to your
      temporary folder, not into the repository. With several pictures, there is one result for each.
"""
from __future__ import annotations

import argparse
import io
import pathlib
import sys
import tempfile

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    sys.exit("This needs Pillow: pip install pillow")

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAX_BYTES, MAX_LARGE_BYTES = 148 * 1024, 490 * 1024
COLOURS = ("#ff5a4f", "#3fc1ff", "#ffd23f", "#6ee787", "#d59bff", "#ff9f45")


def save(im: Image.Image, target: pathlib.Path, limit: int) -> None:
    for quality in range(88, 25, -4):
        data = io.BytesIO()
        im.save(data, "WEBP", quality=quality, method=6)
        if data.tell() <= limit:
            target.write_bytes(data.getvalue())
            return
    sys.exit(f"{target.name} is still over {limit // 1024} KB. Try a smaller --height")


def join(paths: list[str], labels: list[str], out: str, height: int) -> pathlib.Path:
    if labels and len(labels) != len(paths):
        sys.exit("Give one label for each picture")
    pictures = [Image.open(p).convert("RGB") for p in paths]
    pictures = [im.resize((max(1, round(im.width * height / im.height)), height), Image.LANCZOS) for im in pictures]
    gap, top = height // 50, height // 22 if labels else 0
    sheet = Image.new("RGB", (sum(im.width for im in pictures) + gap * (len(pictures) - 1), height + top), "#181612")
    draw, x = ImageDraw.Draw(sheet), 0
    for n, im in enumerate(pictures):
        sheet.paste(im, (x, top))
        if labels:
            draw.text((x + top // 9, top // 5), labels[n], font=ImageFont.load_default(size=top // 2), fill="#f3f2ee")
        x += im.width + gap
    target = pathlib.Path(out)
    target.parent.mkdir(parents=True, exist_ok=True)
    save(sheet, target.with_name(f"{target.stem}-large.webp"), MAX_LARGE_BYTES)
    sheet.thumbnail((1400, 1400), Image.LANCZOS)
    save(sheet, target, MAX_BYTES)
    return target


def boxes(finding: str, zoom: list[float] | None) -> list[pathlib.Path]:
    import yaml

    meta = yaml.safe_load(pathlib.Path(finding).read_text(encoding="utf-8").split("---", 2)[1])
    images = meta.get("images") or {}
    figures = [(f["label"].strip(), f.get("large") or f["src"]) for f in images.get("figures") or []]
    if not figures and images.get("figure"):
        figures = [("", images.get("figure_large") or images["figure"])]
    if not figures:
        sys.exit("The finding has no `images.figure` or `images.figures`")
    highlights = (meta.get("viewer_data") or {}).get("highlights") or []
    return [draw_boxes(label, figure, highlights, zoom, f"{pathlib.Path(finding).stem}-boxes{f'-{n + 1}' if label else ''}.png")
            for n, (label, figure) in enumerate(figures)]


def draw_boxes(label: str, figure: str, highlights: list, zoom: list[float] | None, name: str) -> pathlib.Path:
    im = Image.open(ROOT / figure).convert("RGB")
    left, top, width, height = zoom or (0, 0, 100, 100)
    im = im.crop(tuple(round(v) for v in (left * im.width / 100, top * im.height / 100,
                                          (left + width) * im.width / 100, (top + height) * im.height / 100)))
    scale = 1400 / max(im.size)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    draw, font = ImageDraw.Draw(im), ImageFont.load_default(size=18)
    at = lambda x, y: ((x - left) / width * im.width, (y - top) / height * im.height)
    step = 10 if max(width, height) > 50 else 5 if max(width, height) > 25 else 2
    for v in range(0, 101, step):
        if left <= v <= left + width:
            draw.line([at(v, top), at(v, top + height)], fill="#ffffff", width=1)
            draw.text((at(v, top)[0] + 3, 2), str(v), font=font, fill="#ffffff", stroke_width=2, stroke_fill="#000000")
        if top <= v <= top + height:
            draw.line([at(left, v), at(left + width, v)], fill="#ffffff", width=1)
            draw.text((3, at(left, v)[1] + 2), str(v), font=font, fill="#ffffff", stroke_width=2, stroke_fill="#000000")
    for n, mark in enumerate(highlights):
        colour = COLOURS[n % len(COLOURS)]
        found = mark["boxes"]
        if isinstance(found, dict):
            found = next((v for k, v in found.items() if str(k).strip() == label), [])
        for x, y, w, h in found:
            draw.rectangle([at(x, y), at(x + w, y + h)], outline=colour, width=3)
            draw.text((at(x, y)[0] + 5, at(x, y)[1] + 2), str(n + 1), font=font, fill=colour, stroke_width=2, stroke_fill="#000000")
    target = pathlib.Path(tempfile.gettempdir()) / name
    im.save(target)
    return target


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    one = sub.add_parser("join", help="put pictures side by side")
    one.add_argument("pictures", nargs="+")
    one.add_argument("--labels", nargs="+", default=[])
    one.add_argument("--out", required=True)
    one.add_argument("--height", type=int, default=2000)
    two = sub.add_parser("boxes", help="draw a finding's highlight boxes on its picture")
    two.add_argument("finding")
    two.add_argument("--zoom", nargs=4, type=float, metavar=("LEFT", "TOP", "WIDTH", "HEIGHT"))
    args = ap.parse_args()
    made = [join(args.pictures, args.labels, args.out, args.height)] if args.command == "join" else boxes(args.finding, args.zoom)
    print(*made, sep="\n")


if __name__ == "__main__":
    main()
