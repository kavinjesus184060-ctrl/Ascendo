"""Make the website's poster images from the full-size originals.

Each web image is:
  - resized to 720 px (and a 360 px "-sm" copy), too small to print well at A4
  - watermarked with "ascendoposters.in" in the bottom-right corner
  - tagged with copyright information inside the file (EXIF)

The full-size originals are never uploaded.

Usage (from the website folder):
  python _src/make_images.py "C:\\Users\\kavin\\Documents\\Ascendo Wall Posters"
  python _src/make_images.py --cars      (only the car posters)
"""
import os, re, sys, unicodedata, zlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "assets", "posters")
FONT = r"C:\Windows\Fonts\bahnschrift.ttf"
MARK = "ascendoposters.in"
COPYRIGHT = "Copyright 2026 ASCENDO (ascendoposters.in). All rights reserved. Do not copy, reproduce or resell."

def slug(name):
    n = unicodedata.normalize("NFKD", name.rsplit(".", 1)[0]).replace("’", "").replace("'", "")
    return re.sub(r"[^A-Za-z0-9]+", "-", n).strip("-").lower()

def font(size):
    try:
        f = ImageFont.truetype(FONT, size)
        try: f.set_variation_by_name("SemiBold")
        except Exception: pass
        return f
    except OSError:
        return ImageFont.load_default()

LOGO = os.path.join(os.path.dirname(HERE), "assets", "brand", "logo-full.png")

def _text_size(f, text):
    b = ImageDraw.Draw(Image.new("L", (1, 1))).textbbox((0, 0), text, font=f)
    return b[2] - b[0], b[3] - b[1], b[1]

def watermark(im, image_id):
    """Stock-photo style watermark:
    - a large see-through ASCENDO logo across the middle, with "ascendoposters.in" under it
    - a thin dark strip at the bottom edge with an image ID (left) and the website (right)
    White with a soft dark shadow, so it shows on dark, bright and light posters."""
    w, h = im.size
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    soft = max(1, round(w / 300))

    # 1. big centre logo (white, ~40% opacity) + soft shadow
    logo = Image.open(LOGO).convert("RGBA")
    lw = round(w * 0.74)
    lh = round(logo.height * lw / logo.width)
    alpha = logo.resize((lw, lh), Image.LANCZOS).split()[3]
    white = Image.new("RGBA", (lw, lh), (255, 255, 255, 0)); white.putalpha(alpha.point(lambda v: int(v * 0.42)))
    shade = Image.new("RGBA", (lw, lh), (0, 0, 0, 0)); shade.putalpha(alpha.point(lambda v: int(v * 0.30)))
    shade = shade.filter(ImageFilter.GaussianBlur(soft))
    x, y = (w - lw) // 2, round(h * 0.55) - lh // 2
    layer.alpha_composite(shade, (x + soft, y + soft))
    layer.alpha_composite(white, (x, y))

    # 2. credit line under the logo
    f = font(max(10, round(h * 0.024)))
    tw, th, top = _text_size(f, MARK)
    tx, ty = (w - tw) // 2, y + lh + round(h * 0.018) - top
    t_shade = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(t_shade).text((tx + soft, ty + soft), MARK, font=f, fill=(0, 0, 0, 90))
    layer.alpha_composite(t_shade.filter(ImageFilter.GaussianBlur(soft)))
    ImageDraw.Draw(layer).text((tx, ty), MARK, font=f, fill=(255, 255, 255, 120))

    # 3. bottom ID strip
    sh = max(14, round(h * 0.03))
    ImageDraw.Draw(layer).rectangle((0, h - sh, w, h), fill=(0, 0, 0, 170))
    fs = font(max(8, round(sh * 0.5)))
    code = f"ASC{zlib.crc32(image_id.encode()) % 10_000_000:07d}"
    cw, ch, ctop = _text_size(fs, code)
    pad = round(w * 0.025)
    cy = h - sh + (sh - ch) // 2 - ctop
    d = ImageDraw.Draw(layer)
    d.text((pad, cy), code, font=fs, fill=(255, 255, 255, 215))
    mw, _, _ = _text_size(fs, MARK)
    d.text((w - mw - pad, cy), MARK, font=fs, fill=(255, 255, 255, 215))

    return Image.alpha_composite(im.convert("RGBA"), layer).convert("RGB")

def exif():
    e = Image.Exif()
    e[0x8298] = COPYRIGHT          # Copyright
    e[0x013B] = "ASCENDO"          # Artist
    e[0x010E] = "ASCENDO wall poster preview, ascendoposters.in"  # ImageDescription
    return e.tobytes()

# Car posters live in their own folder: <src>/Car Posters/Single A4/*.png and <src>/Car Posters/<name> (set of N)/<name> - <n> *.png
CAR_IDS = {"M2": "bmw-m2-car-poster", "GT-R": "nissan-gt-r-car-poster", "Supra": "toyota-supra-car-poster", "GT3 RS": "gt3-rs-car-poster",
           "Charger": "dodge-charger-car-poster", "Huracan": "huracan-car-poster"}
GAP_COLOUR = (22, 22, 22)  # same as --surface in css/style.css

def save(im, name, q):
    im.save(os.path.join(OUT, name + ".webp"), "WEBP", quality=q, method=6, exif=exif())

def cars(src):
    """Singles are made like every other poster. A split set gets:
      <id>-1.webp ... <id>-5.webp   one small picture per A4 sheet (360 px), for the wall view
      <id>.webp and <id>-sm.webp    the whole set side by side (720 / 360 px)
    The watermark runs across the joined picture, so every sheet carries part of it."""
    root = os.path.join(src, "Car Posters")
    if not os.path.isdir(root):
        return
    for f in sorted(os.listdir(os.path.join(root, "Single A4"))):
        n = f[:-4]
        if not f.endswith(".png") or n not in CAR_IDS:
            continue
        im = Image.open(os.path.join(root, "Single A4", f)).convert("RGB")
        for width, suffix, q in ((720, "", 82), (360, "-sm", 78)):
            save(watermark(im.resize((width, round(width * im.height / im.width)), Image.LANCZOS), CAR_IDS[n]), CAR_IDS[n] + suffix, q)
        print("ok", CAR_IDS[n])
    for d in sorted(os.listdir(root)):
        m = re.fullmatch(r"(.+) \(set of (\d)\)", d)
        if not m:
            continue
        name, count = m[1], int(m[2])
        pid = slug(name + ".x") + "-car-set"
        files = sorted(f for f in os.listdir(os.path.join(root, d)) if re.match(re.escape(name) + r" - \d .*\.png$", f))
        assert len(files) == count, (d, files)
        w, h = 360, 509
        row = Image.new("RGB", (w * count, h))
        for i, f in enumerate(files):
            row.paste(Image.open(os.path.join(root, d, f)).convert("RGB").resize((w, h), Image.LANCZOS), (i * w, 0))
        row = watermark(row, pid)
        sheets = [row.crop((i * w, 0, (i + 1) * w, h)) for i in range(count)]
        gap = 20
        whole = Image.new("RGB", (w * count + gap * (count - 1), h), GAP_COLOUR)
        for i, s in enumerate(sheets):
            save(s, f"{pid}-{i + 1}", 80)
            whole.paste(s, (i * (w + gap), 0))
        for width, suffix, q in ((720, "", 84), (360, "-sm", 78)):
            save(whole.resize((width, round(width * h / whole.width)), Image.LANCZOS), pid + suffix, q)
        print("ok", pid, count, "sheets")

def main(src):
    files = sorted(f for f in os.listdir(src) if f.lower().endswith(".png"))
    ex = exif()
    for f in files:
        s = slug(f)
        im = Image.open(os.path.join(src, f)).convert("RGB")
        for width, suffix, q in ((720, "", 82), (360, "-sm", 78)):
            r = im.resize((width, round(width * im.height / im.width)), Image.LANCZOS)
            watermark(r, s).save(os.path.join(OUT, f"{s}{suffix}.webp"), "WEBP", quality=q, method=6, exif=ex)
        print("ok", s)
    print(len(files), "posters written to", OUT)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--cars"]
    folder = args[0] if args else r"C:\Users\kavin\Documents\Ascendo Wall Posters"
    if "--cars" not in sys.argv:  # --cars: only the car posters
        main(folder)
    cars(folder)
