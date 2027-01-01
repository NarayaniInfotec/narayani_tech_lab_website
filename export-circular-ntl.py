from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import zipfile
import cv2
import numpy as np

root = Path(__file__).parent
out = root / "NTL-circular-pack"
out.mkdir(exist_ok=True)
tile = Image.open(root/"NTL-icon-pack/NTL-transparent-1024.png").convert("RGBA")
# Render the circle at high resolution for a clean antialiased boundary.
mask = Image.new("L",(2048,2048))
ImageDraw.Draw(mask).ellipse((0,0,2047,2047),fill=255)
tile = tile.resize((2048,2048),Image.Resampling.LANCZOS)
tile.putalpha(mask)
master = tile.resize((1024,1024),Image.Resampling.LANCZOS)
master.save(out/"NTL-circle-1024.png")
for n in (16,24,32,48,64,72,96,128,144,152,180,192,256,384,512):
    master.resize((n,n),Image.Resampling.LANCZOS).save(out/f"NTL-circle-{n}.png")
master.save(out/"NTL-circle.ico",sizes=[(n,n) for n in (16,24,32,48,64,128,256)])
master.save(out/"NTL-circle.icns",sizes=[(n,n) for n in (16,32,64,128,256,512,1024)])

src = Path(r"C:/Users/Vijay/AppData/Local/Temp/codex-clipboard-e582cb46-6c70-408a-9dc0-82ed3bf07ecd.png")
rgb = np.array(Image.open(src).convert("RGB"))
if rgb.shape[:2] != (1080,1920):
    raise ValueError("Unexpected home-screen dimensions")
erase = np.zeros(rgb.shape[:2],np.uint8)
erase[243:468,847:1073] = 255
small = cv2.resize(rgb,(480,270),interpolation=cv2.INTER_AREA)
smask = cv2.resize(erase,(480,270),interpolation=cv2.INTER_NEAREST)
fill = cv2.inpaint(small,smask,5,cv2.INPAINT_NS)
fill = cv2.resize(fill,(1920,1080),interpolation=cv2.INTER_CUBIC)
# Blend the repaired background at the perimeter.
blend = cv2.GaussianBlur(cv2.dilate(erase,np.ones((13,13),np.uint8)),(21,21),0).astype(float)/255
mixed = rgb*(1-blend[...,None]) + fill*blend[...,None]
clean = Image.fromarray(mixed.astype("uint8")).convert("RGBA")
mark = master.resize((220,220),Image.Resampling.LANCZOS)
clean.alpha_composite(mark,(850,245))
clean.convert("RGB").save(out/"Narayani-home-circular.png")
master.resize((96,96),Image.Resampling.LANCZOS).save(root/"ntl-website-icon.png")
master.resize((32,32),Image.Resampling.LANCZOS).save(root/"ntl-favicon.png")
(out/"README.txt").write_text("Circular NTL icons with transparent corners. PNG sizes 16–1024, Windows ICO, macOS ICNS and updated home screen included. Artwork is derived from the supplied raster icon.\n",encoding="utf-8")
with zipfile.ZipFile(root/"NTL-circular-pack.zip","w",zipfile.ZIP_DEFLATED) as z:
    for file in sorted(out.iterdir()):
        if file.is_file(): z.write(file,arcname=f"NTL-circular-pack/{file.name}")
