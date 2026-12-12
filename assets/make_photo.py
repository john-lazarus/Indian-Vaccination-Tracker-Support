"""Re-create the hero photo WebP files. Usage: python make_photo.py <source.jpg> <out_dir>
Source: StockSnap 960px preview (CC0, Michal Jarmoluk). 4:5 crop keeps the clasped hands centred."""
import sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
h = im.height
w = h * 4 // 5
left = 235                                  # crop box x: hands span ~215-760 px
im = im.crop((left, 0, left + w, h))        # 510 x 638
for width in (510, 400):                    # never upscale the preview
    im.resize((width, width * 5 // 4), Image.LANCZOS).save(f"{out}/photo-newborn-{width}.webp", "WEBP", quality=80, method=6)
