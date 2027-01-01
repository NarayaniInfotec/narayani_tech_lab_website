from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import json, zipfile

root = Path(__file__).parent
out = root / "NTL-icon-pack"
out.mkdir(exist_ok=True)
source = Image.open(r"C:/Users/Vijay/AppData/Local/Temp/codex-clipboard-f99be8b5-e483-4202-a6b2-82753d31eff4.jpg").convert("RGB")
# Flood-fill the light background from the outside, preserving white lettering.
gray = source.convert("L")
outside = gray.point(lambda v: 255 if v > 150 else 0)
ImageDraw.floodfill(outside,(0,0),128)
foreground = outside.point(lambda v: 0 if v == 128 else 255)
box = foreground.getbbox()
if not box or box[2]-box[0] < 100:
    raise RuntimeError("Icon boundary could not be detected")
# Antialias only the outer edge of the tile.
inner = foreground.filter(ImageFilter.MinFilter(5))
edge = ImageChops.subtract(foreground,inner)
soft = gray.point(lambda v: max(0,min(255,round((255-v)*255/225))))
alpha = Image.composite(soft,foreground,edge)
icon = source.convert("RGBA")
icon.putalpha(alpha)
icon = icon.crop(box)
master = Image.new("RGBA",(1024,1024))
tile = icon.resize((1024,1024),Image.Resampling.LANCZOS)
master.paste(tile,(0,0))
master.save(out/"NTL-transparent-1024.png")
for size in (16,24,32,48,64,72,96,128,144,152,180,192,256,384,512):
    master.resize((size,size),Image.Resampling.LANCZOS).save(out/f"NTL-{size}.png")
master.save(out/"NTL-windows.ico",sizes=[(s,s) for s in (16,24,32,48,64,128,256)])
master.save(out/"NTL-macos.icns",sizes=[(s,s) for s in (16,32,64,128,256,512,1024)])
maskable = Image.new("RGBA",(1024,1024),"#101c36")
maskable.alpha_composite(master.resize((800,800),Image.Resampling.LANCZOS),(112,112))
for size in (192,512):
    maskable.resize((size,size),Image.Resampling.LANCZOS).convert("RGB").save(out/f"NTL-maskable-{size}.png")
(out/"README.txt").write_text(
    "NTL icon pack\n\nTransparent PNG master: NTL-transparent-1024.png\n"
    "Windows: NTL-windows.ico\nmacOS: NTL-macos.icns\n"
    "Web favicon: NTL-32.png or NTL-48.png\nApple touch: NTL-180.png\n"
    "Android/PWA: NTL-192.png, NTL-512.png or maskable variants.\n"
    "Raster artwork extracted from the supplied JPEG. No vector tracing was applied.\n",encoding="utf-8")
with zipfile.ZipFile(root/"NTL-icon-pack.zip","w",zipfile.ZIP_DEFLATED) as z:
    for file in sorted(out.iterdir()):
        if file.is_file(): z.write(file,arcname=f"NTL-icon-pack/{file.name}")
print("Extracted bounding box:",box)
