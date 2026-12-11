import sys
from PIL import Image, ImageDraw
out = sys.argv[1]
S = 1024
img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rounded_rectangle([40, 40, S-40, S-40], radius=220, fill=(15, 20, 25, 255))
# play triangle
d.polygon([(390, 290), (390, 734), (770, 512)], fill=(255, 255, 255, 255))
# strike-through (dark outline, then red bar)
d.line([(250, 250), (774, 774)], fill=(15, 20, 25, 255), width=150)
d.line([(250, 250), (774, 774)], fill=(244, 33, 46, 255), width=90)
for n in (16, 32, 48, 128):
    img.resize((n, n), Image.LANCZOS).save(f"{out}/icon{n}.png")
img.resize((512, 512), Image.LANCZOS).save(f"{out}/icon512.png")
