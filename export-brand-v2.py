from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root = Path(__file__).parent
out = root / "brand-v2"
out.mkdir(exist_ok=True)
S = 16
size = 64 * S
tile = Image.new("RGBA", (size, size))
draw = ImageDraw.Draw(tile)
draw.rounded_rectangle((S,S,63*S,63*S), radius=17*S, fill="#10183f")
def polygon(points, color):
    draw.polygon([(round(x*S),round(y*S)) for x,y in points], fill=color)
polygon([(15,47),(15,18),(22,18),(41,39),(41,18),(49,18),(49,47),(42,47),(23,26),(23,47)], "#f3f6ff")
polygon([(15,47),(15,35),(23,26),(23,47)], "#a9baff")
polygon([(32,28),(39,20),(49,31),(49,43)], "#65dded")
polygon([(41,18),(49,18),(49,31),(41,22)], "#70deef")
for n in (32,48,64,128,180,192,256,512,1024):
    tile.resize((n,n), Image.Resampling.LANCZOS).save(out / f"narayani-icon-{n}.png")
tile.resize((256,256),Image.Resampling.LANCZOS).save(out / "narayani.ico", sizes=[(n,n) for n in (16,32,48,64,128,256)])

W,H = 1920,1080
home = Image.new("RGB",(W,H))
p = home.load()
for y in range(H):
    for x in range(W):
        t = min(1, (((x-W*.5)/(W*.65))**2 + ((y-H*.38)/(H*.9))**2)**.5)
        p[x,y] = tuple(round(a+(b-a)*t) for a,b in zip((32,49,103),(9,16,39)))
home = home.convert("RGBA")
mark = tile.resize((220,220),Image.Resampling.LANCZOS)
home.alpha_composite(mark,((W-220)//2,245))
d = ImageDraw.Draw(home)
fonts = Path("C:/Windows/Fonts")
title = ImageFont.truetype(str(fonts/"segoeuib.ttf"),86)
tag = ImageFont.truetype(str(fonts/"segoeui.ttf"),36)
d.text((W//2,555),"Narayani Tech Lab",font=title,fill="#f3f6ff",anchor="mm")
d.text((W//2,635),"Where ideas become systems.",font=tag,fill="#b9c8f0",anchor="mm")
home.convert("RGB").save(out/"narayani-home-1920x1080.png")
