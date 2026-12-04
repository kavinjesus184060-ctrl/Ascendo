"""Make the website's poster images from the full-size originals.

Each web image is:
  - resized to 720 px (and a 360 px "-sm" copy), too small to print well at A4
  - watermarked with "ascendoposters.in" in the bottom-right corner
  - tagged with copyright information inside the file (EXIF)

The full-size originals are never uploaded.

Usage (from the website folder):
  python _src/make_images.py "C:\\Users\\kavin\\Documents\\Ascendo Wall Posters"
"""
import os, re, sys, unicodedata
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

def watermark(im):
    """Small semi-transparent text in the bottom-right corner, with a soft shadow for any background."""
    w, h = im.size
    size = max(11, round(h * 0.0175))
    f = font(size)
    box = ImageDraw.Draw(im).textbbox((0, 0), MARK, font=f)
    tw, th = box[2] - box[0], box[3] - box[1]
    x, y = w - tw - round(w * 0.03), h - th - round(h * 0.012) - box[1]
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    shadow = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(shadow).text((x, y), MARK, font=f, fill=(0, 0, 0, 150))
    shadow = shadow.filter(ImageFilter.GaussianBlur(max(1, size // 6)))
    ImageDraw.Draw(layer).text((x, y), MARK, font=f, fill=(255, 255, 255, 165))
    out = Image.alpha_composite(im.convert("RGBA"), shadow)
    return Image.alpha_composite(out, layer).convert("RGB")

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
            watermark(r).save(os.path.join(OUT, f"{s}{suffix}.webp"), "WEBP", quality=q, method=6, exif=ex)
        print("ok", s)
    print(len(files), "posters written to", OUT)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\kavin\Documents\Ascendo Wall Posters")
