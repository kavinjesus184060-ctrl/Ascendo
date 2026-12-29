"""Turn finished room renders into the web pictures used by the wall view.

The rooms are our own 3D scenes (no stock photos, no real customer rooms).
Each picture shows exactly 180 x 150 cm of wall, so js/wall.js can hang posters at true A4 size.
Keep that size and framing if you ever replace a room.

Usage:  python _src/make_rooms.py <folder with study.png, money.png, trading.png>
"""
import os, sys
import cv2
import numpy as np
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "rooms")

def main(src):
    os.makedirs(OUT, exist_ok=True)
    for room in ("study", "money", "trading"):
        im = cv2.imread(os.path.join(src, room + ".png"))
        im = cv2.fastNlMeansDenoisingColored(im, None, 6, 6, 5, 21)
        im = cv2.resize(im, (1800, 1500), interpolation=cv2.INTER_AREA)
        # a little fine grain keeps the plain wall from turning blocky when compressed
        g = np.random.default_rng(1).normal(0, 1.3, im.shape[:2])[..., None]
        im = np.clip(im + g, 0, 255).astype("uint8")
        path = os.path.join(OUT, room + ".webp")
        Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).save(path, "WEBP", quality=88, method=6)
        print(room, os.path.getsize(path) // 1024, "KB")

if __name__ == "__main__":
    main(sys.argv[1])
