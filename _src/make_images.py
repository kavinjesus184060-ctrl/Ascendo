"""Make the website's poster images from the full-size originals.

Each web image is:
  - resized to 720 px (and a 360 px "-sm" copy), too small to print well at A4
  - watermarked with "ascendoposters.in" in the bottom-right corner
  - tagged with copyright information inside the file (EXIF)

The full-size originals are never uploaded.

Usage (from the website folder):
  python _src/make_images.py "C:\\Users\\kavin\\Documents\\Ascendo Wall Posters"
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
    main(sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\kavin\Documents\Ascendo Wall Posters")
