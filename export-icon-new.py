from pathlib import Path
from PIL import Image, ImageDraw, ImageColor

root = Path(__file__).parent
S = 8
size = 128*S
parts = []
def points(p):
    return [(round(x*S),round(y*S)) for x,y in p]
def gradient(a,b):
    a,b = ImageColor.getrgb(a),ImageColor.getrgb(b)
    ramp = Image.new("RGB",(256,1))
    ramp.putdata([tuple(round(x+(y-x)*i/255) for x,y in zip(a,b)) for i in range(256)])
    return ramp.resize((size,size)).convert("RGBA")
canvas = gradient("#203a73","#080f26")
mask = Image.new("L",canvas.size)
ImageDraw.Draw(mask).rounded_rectangle((3*S,3*S,125*S,125*S),radius=29*S,fill=255)
canvas.putalpha(mask)
parts.append('<rect x="3" y="3" width="122" height="122" rx="29" fill="url(#base)"/>')
def poly(p, a, b=None):
    m = Image.new("L",canvas.size)
    ImageDraw.Draw(m).polygon(points(p),fill=255)
    layer = gradient(a,b or a)
    canvas.paste(layer,(0,0),m)
    fill = a
    if b:
        ident = f"g{len(parts)}"
        gradients.append(f'<linearGradient id="{ident}" x2="1" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')
        fill = f"url(#{ident})"
    coords = " ".join(f"{x},{y}" for x,y in p)
    parts.append(f'<polygon points="{coords}" fill="{fill}"/>')
gradients = ['<linearGradient id="base" x2="1" y2="1"><stop stop-color="#203a73"/><stop offset="1" stop-color="#080f26"/></linearGradient>']
# Faceted lower edges give the letterforms a subtle raised finish.
poly([(18,89),(18,52),(25,52),(42,76),(42,52),(49,52),(49,89),(41,89),(25,65),(25,89)],"#344e92","#162951")
poly([(51,52),(81,52),(81,60),(70,60),(70,89),(62,89),(62,60),(51,60)],"#304982","#15254c")
poly([(85,52),(93,52),(93,81),(110,81),(110,89),(85,89)],"#176aab","#124375")
poly([(18,84),(18,47),(25,47),(42,71),(42,47),(49,47),(49,84),(41,84),(25,60),(25,84)],"#ffffff","#aebeff")
poly([(51,47),(81,47),(81,55),(70,55),(70,84),(62,84),(62,55),(51,55)],"#ffffff","#c0d2ff")
poly([(85,47),(93,47),(93,76),(110,76),(110,84),(85,84)],"#76f3db","#3896ff")
poly([(47,31),(63,22),(81,31),(65,40)],"#71f4dc","#4ba3ff")
poly([(47,31),(65,40),(65,44),(47,35)],"#4e8ef5","#254eaf")
poly([(65,40),(81,31),(81,35),(65,44)],"#37c5dd","#2677c5")
canvas.save(root/"narayani-icon-new.png")
svg = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" role="img" aria-labelledby="title"><title id="title">NTL — Narayani Tech Lab</title><defs>' + ''.join(gradients) + '</defs>' + ''.join(parts) + '</svg>'
(root/"narayani-icon-new.svg").write_text(svg,encoding="utf-8")
