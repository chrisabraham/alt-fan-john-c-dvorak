#!/usr/bin/env python3
"""Generate the 1200x630 share cards, favicon, and apple-touch icon for afjcd.org."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import io, struct

ROOT = Path(__file__).resolve().parent.parent
FONT_CP = Path("/usr/share/fonts/truetype/sand-box/google/Courier Prime")
FONT_SERIF = Path("/usr/share/fonts/truetype/liberation")
# Fall back to DejaVu if Courier Prime is not on this machine (e.g. GitHub Actions).
if not (FONT_CP / "CourierPrime-Bold.ttf").exists():
    FONT_CP = Path("/usr/share/fonts/truetype/dejavu")
    CP_BOLD = FONT_CP / "DejaVuSansMono-Bold.ttf"
    CP_REG = FONT_CP / "DejaVuSansMono.ttf"
else:
    CP_BOLD = FONT_CP / "CourierPrime-Bold.ttf"
    CP_REG = FONT_CP / "CourierPrime-Regular.ttf"
if not (FONT_SERIF / "LiberationSerif-Regular.ttf").exists():
    FONT_SERIF = Path("/usr/share/fonts/truetype/dejavu")
    SERIF_REG = FONT_SERIF / "DejaVuSerif.ttf"
    SERIF_ITALIC = FONT_SERIF / "DejaVuSerif-Italic.ttf"
    SERIF_BOLD = FONT_SERIF / "DejaVuSerif-Bold.ttf"
else:
    SERIF_REG = FONT_SERIF / "LiberationSerif-Regular.ttf"
    SERIF_ITALIC = FONT_SERIF / "LiberationSerif-Italic.ttf"
    SERIF_BOLD = FONT_SERIF / "LiberationSerif-Bold.ttf"

cream, ink, muted, rule, gold = "#fdfcf9", "#1c1a17", "#4d463c", "#8a8378", "#6b4e12"
newsbg, newsborder = "#f2eee3", "#d8d2c4"

def fnt(path, size):
    return ImageFont.truetype(str(path), size)

def double_top_bottom(d, W, H):
    d.rectangle([0, 0, W, 18], fill=rule)
    d.rectangle([0, 8, W, 11], fill=cream)
    d.rectangle([0, 0, 14, H], fill=rule)
    d.rectangle([0, H - 14, W, H], fill=rule)
    d.rectangle([0, H - 11, W, H - 8], fill=cream)

def double_rule(d, y, left, right):
    d.line([(left, y), (right, y)], fill=rule, width=3)
    d.line([(left, y + 6), (right, y + 6)], fill=rule, width=3)

def make_card(path, kicker, title_lines, subtitle, footer_left, footer_right):
    W, H, M = 1200, 630, 72
    im = Image.new("RGB", (W, H), cream)
    d = ImageDraw.Draw(im)
    double_top_bottom(d, W, H)
    d.text((M, 56), kicker, font=fnt(SERIF_ITALIC, 28), fill=gold)
    y = 118
    size = 54 if max(len(t) for t in title_lines) > 28 else 62
    tf = fnt(CP_BOLD, size)
    for line in title_lines:
        d.text((M, y), line, font=tf, fill=ink)
        y += int(size * 1.15)
    y += 10
    double_rule(d, y, M, W - M)
    y += 28
    sf = fnt(SERIF_REG, 32)
    words, lines, cur = subtitle.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=sf) <= W - 2 * M or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    for ln in lines[:3]:
        d.text((M, y), ln, font=sf, fill=muted)
        y += 42
    box_y = H - 150
    d.rectangle([M, box_y, W - M, H - 56], fill=newsbg, outline=newsborder, width=2)
    d.text((M + 28, box_y + 18), footer_left, font=fnt(CP_BOLD, 28), fill=ink)
    d.text((M + 28, box_y + 52), footer_right, font=fnt(SERIF_ITALIC, 24), fill=muted)
    im.save(path, "PNG", optimize=True)
    print("wrote", path, im.size)

def monogram(size):
    im = Image.new("RGB", (size, size), cream)
    d = ImageDraw.Draw(im)
    border = max(1, size // 16)
    inset = max(1, size // 10)
    d.rectangle([0, 0, size - 1, size - 1], outline=rule, width=border)
    if size >= 24:
        d.rectangle([inset, inset, size - inset - 1, size - inset - 1], outline=rule, width=max(1, border // 2))
    text, fs = "af", max(8, int(size * (0.42 if size < 24 else 0.48)))
    f = fnt(CP_BOLD, fs)
    bbox = d.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    while (tw > size * 0.78 or th > size * 0.7) and fs > 6:
        fs -= 1
        f = fnt(CP_BOLD, fs)
        bbox = d.textbbox((0, 0), text, font=f)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((size - tw) / 2 - bbox[0], (size - th) / 2 - bbox[1]), text, font=f, fill=ink)
    return im

def write_ico(path, sizes=(16, 32, 48)):
    images = [monogram(s) for s in sizes]
    pngs = []
    for im in images:
        buf = io.BytesIO()
        im.save(buf, format="PNG")
        pngs.append(buf.getvalue())
    n, offset, entries, data = len(images), 6 + 16 * len(images), [], b""
    for im, png in zip(images, pngs):
        w, h = im.size
        entries.append(struct.pack("<BBBBHHII", w if w < 256 else 0, h if h < 256 else 0, 0, 0, 1, 32, len(png), offset))
        data += png
        offset += len(png)
    path.write_bytes(struct.pack("<HHH", 0, 1, n) + b"".join(entries) + data)

def main():
    make_card(
        ROOT / "og-card.png",
        "In memory of John C. Dvorak  ·  1946–2026",
        ["alt.fan.john-c-dvorak"],
        "PC Magazine columnist, No Agenda co-host, author. Charter and FAQ for a proposed Usenet newsgroup.",
        "afjcd.org",
        "Charter, FAQ, and a listener's memorial",
    )
    make_card(
        ROOT / "og-card-memoriam.png",
        "alt.fan.john-c-dvorak  ·  afjcd.org",
        ["In memoriam", "John C. Dvorak"],
        "April 5, 1946 – July 20, 2026. Columnist, broadcaster, co-host of No Agenda.",
        "afjcd.org/in-memoriam.html",
        "A reader and listener's memorial",
    )
    monogram(180).save(ROOT / "apple-touch-icon.png", "PNG", optimize=True)
    monogram(32).save(ROOT / "favicon-32.png", "PNG", optimize=True)
    write_ico(ROOT / "favicon.ico")
    print("done")

if __name__ == "__main__":
    main()
