"""Re-create the hero photo WebP files. Usage: python make_photo.py <full.jpg> <out_dir>
Source: StockSnap QRVD8NNHOU full-size 3008x2000 (CC0, Michal Jarmoluk). 4:5 crop keeps the clasped hands centred."""
import sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
h = im.height
w = h * 4 // 5                              # 1600
left = 736                                  # round-1 box x=235 on the 960 px preview, scaled by 3008/960
im = im.crop((left, 0, left + w, h))        # 1600 x 2000
for width in (640, 960, 1280):
    im.resize((width, width * 5 // 4), Image.LANCZOS).save(f"{out}/photo-newborn-{width}.webp", "WEBP", quality=80, method=6)
