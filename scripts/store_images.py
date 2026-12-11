import sys
from PIL import Image, ImageDraw, ImageFont
root = sys.argv[1]
F = "/System/Library/Fonts/HelveticaNeue.ttc"
def font(size, bold=False): return ImageFont.truetype(F, size, index=1 if bold else 0)
BG, CARD, LINE, FG, MUTED, RED = (0,0,0), (22,24,28), (47,51,54), (231,233,234), (113,118,123), (244,33,46)
icon = Image.open(f"{root}/icons/icon512.png")

def text_lines(d, x, y, w, n):
    for i in range(n):
        ww = w if i < n-1 else int(w*0.6)
        d.rounded_rectangle([x, y+i*18, x+ww, y+i*18+9], 4, fill=LINE)
    return y + n*18

def post(d, x, y, w, video):
    d.ellipse([x, y, x+36, y+36], fill=(60,64,68))
    d.rounded_rectangle([x+48, y+4, x+48+110, y+14], 5, fill=(90,95,100))
    y = text_lines(d, x+48, y+26, w-48, 2) + 6
    if video:
        h = 150
        d.rounded_rectangle([x+48, y, x+w, y+h], 14, fill=(40,44,52))
        cx, cy = x+48+(w-48)//2, y+h//2
        d.ellipse([cx-26, cy-26, cx+26, cy+26], fill=(29,155,240))
        d.polygon([(cx-8, cy-13), (cx-8, cy+13), (cx+14, cy)], fill=(255,255,255))
        y += h + 6
    return y + 18

def column(img, x, y, w, h, label, pattern, dim_video=False):
    d = ImageDraw.Draw(img)
    d.text((x, y-44), label, font=font(26, True), fill=MUTED if dim_video else FG)
    card = Image.new("RGB", (w, h), CARD)
    cd = ImageDraw.Draw(card)
    cy = 22
    for v in pattern:
        if cy > h - 40: break
        cy = post(cd, 22, cy, w-44, v)
        cd.line([0, cy-9, w, cy-9], fill=LINE, width=1)
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w-1, h-1], 20, fill=255)
    img.paste(card, (x, y), mask)

def screenshot():
    img = Image.new("RGB", (1280, 800), BG)
    d = ImageDraw.Draw(img)
    img.paste(icon.resize((96, 96), Image.LANCZOS), (80, 80), icon.resize((96, 96), Image.LANCZOS))
    d.text((200, 86), "Unslop X", font=font(52, True), fill=FG)
    d.text((202, 148), "Short-form video, gone from your X feed.", font=font(26), fill=MUTED)
    cards = [("Hides every post with a video", "Home, lists, search, profiles, replies"),
             ("Or keep the text, drop the video", "Switch modes in one click"),
             ("Private by design", "No tracking. No data leaves your browser."),
             ("Open source", "github.com/deepweather/unslop-x")]
    y = 270
    for t, s in cards:
        d.ellipse([80, y+6, 96, y+22], fill=RED)
        d.text((114, y), t, font=font(26, True), fill=FG)
        d.text((114, y+36), s, font=font(20), fill=MUTED)
        y += 106
    # before / after
    column(img, 620, 290, 290, 470, "Before", [True, False, True, True], dim_video=True)
    column(img, 940, 290, 290, 470, "After", [False, False, False, False, False])
    # arrow
    d.polygon([(914, 508), (914, 542), (936, 525)], fill=RED)
    img.save(f"{root}/store/screenshot-1.png")

def promo():
    img = Image.new("RGB", (440, 280), BG)
    d = ImageDraw.Draw(img)
    ic = icon.resize((120, 120), Image.LANCZOS)
    img.paste(ic, (160, 40), ic)
    w = d.textlength("Unslop X", font=font(40, True))
    d.text(((440-w)/2, 176), "Unslop X", font=font(40, True), fill=FG)
    s = "No more video on X."
    w = d.textlength(s, font=font(20))
    d.text(((440-w)/2, 228), s, font=font(20), fill=MUTED)
    img.save(f"{root}/store/promo-small.png")

screenshot(); promo()
