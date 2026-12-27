#!/usr/bin/env python3
"""Draw the shopfront: an umbrella-roofed shop that lends umbrellas and
sells bottled sunshine. 600x800 portrait. Edit SHOP_NAME / SHOP_NUMBER
to the name and number issued on The Street, then rerun this script."""
import math
from PIL import Image, ImageDraw, ImageFont

SHOP_NAME = "UMBRELLA & SUNSHINE"
SHOP_TAGLINE = "umbrellas lent - sunshine bottled"
SHOP_NUMBER = "7"

W, H = 600, 800
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img, "RGBA")

# sky gradient, dawn teal to warm cream
for y in range(640):
    d.line([(0, y), (W, y)], fill=lerp((38, 92, 110), (250, 226, 178), y / 640))
# sun top right with rays
cx, cy, r = 492, 104, 46
for i in range(12):
    a = i * math.pi / 6
    d.line([(cx + 56 * math.cos(a), cy + 56 * math.sin(a)),
            (cx + 76 * math.cos(a), cy + 76 * math.sin(a))],
           fill=(255, 190, 60), width=7)
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 205, 70), outline=(240, 160, 40), width=4)
# rain cloud top left, raining only on its side
for (x, y, rr) in [(78, 86, 42), (126, 72, 50), (172, 90, 38)]:
    d.ellipse([x - rr, y - rr * 0.7, x + rr, y + rr * 0.7], fill=(235, 242, 245))
for i in range(9):
    x = 52 + i * 19
    for y in (140, 182, 224):
        d.line([(x, y), (x - 7, y + 20)], fill=(120, 190, 225), width=4)

# pavement
d.rectangle([0, 640, W, H], fill=(96, 88, 96))
for y in (676, 716, 758):
    d.line([(0, y), (W, y)], fill=(70, 63, 72), width=3)
for x in range(0, W, 86):
    d.line([(x, 640), (x - 26, H)], fill=(70, 63, 72), width=3)
# puddles reflecting the shop
for (x, y, rx) in [(120, 742, 74), (452, 726, 62), (300, 774, 96)]:
    d.ellipse([x - rx, y - 13, x + rx, y + 13], fill=(140, 200, 220, 170))
    d.ellipse([x - rx * 0.5, y - 6, x + rx * 0.5, y + 6], fill=(255, 205, 110, 150))

# building body: warm coral walls, slightly tapered storybook shape
d.polygon([(118, 640), (132, 330), (468, 330), (482, 640)], fill=(238, 128, 92),
          outline=(120, 52, 40))
# brick hints
for y in range(360, 640, 34):
    d.line([(128, y), (472, y)], fill=(222, 108, 76), width=3)

# giant umbrella roof: alternating scarlet and cream panels, scalloped edge
ux, uy, ur = 300, 356, 262
panels = 8
for i in range(panels):
    a0 = 180 + i * 180 / panels
    a1 = 180 + (i + 1) * 180 / panels
    col = (205, 48, 58) if i % 2 == 0 else (252, 240, 214)
    d.pieslice([ux - ur, uy - ur, ux + ur, uy + ur], a0, a1, fill=col,
               outline=(120, 52, 40), width=3)
# scalloped valance along the straight rim of the umbrella
for i in range(9):
    x = ux - ur + 30 + i * 59
    col = (205, 48, 58) if i % 2 == 0 else (252, 240, 214)
    d.pieslice([x - 30, uy - 30, x + 30, uy + 30], 0, 180, fill=col,
               outline=(120, 52, 40), width=3)
# umbrella tip and finial sun
d.line([(300, 94), (300, 62)], fill=(90, 50, 30), width=7)
d.ellipse([282, 30, 318, 66], fill=(255, 205, 70), outline=(240, 160, 40), width=4)

# sign board across the front
d.rounded_rectangle([138, 372, 462, 452], 16, fill=(38, 74, 84), outline=(255, 205, 110), width=5)
name_f = font(FS, 33)
tw = d.textlength(SHOP_NAME, font=name_f)
if tw > 300:
    name_f = font(FS, int(33 * 300 / tw))
d.text((300, 402), SHOP_NAME, font=name_f, fill=(255, 232, 170), anchor="mm")
d.text((300, 434), SHOP_TAGLINE, font=font(FR, 17), fill=(190, 226, 230), anchor="mm")

# two arched windows: umbrellas for lending (left), jars of sunshine (right)
def window(x0):
    d.rounded_rectangle([x0, 478, x0 + 118, 612], 52, fill=(255, 238, 196),
                        outline=(90, 50, 30), width=6)
    d.line([(x0 + 59, 478), (x0 + 59, 612)], fill=(90, 50, 30), width=4)
    d.line([(x0, 548), (x0 + 118, 548)], fill=(90, 50, 30), width=4)

window(152)
window(330)
# little umbrellas in left window
for (x, y, col) in [(182, 520, (205, 48, 58)), (238, 520, (38, 130, 150)),
                    (182, 588, (245, 170, 40)), (238, 588, (110, 170, 90))]:
    d.pieslice([x - 24, y - 24, x + 24, y + 24], 180, 360, fill=col)
    d.line([(x, y), (x, y + 18)], fill=(90, 50, 30), width=4)
    d.arc([x - 8, y + 10, x + 8, y + 26], 0, 180, fill=(90, 50, 30), width=4)
# sunshine jars in right window
for (x, y) in [(360, 516), (416, 516), (360, 586), (416, 586)]:
    d.rounded_rectangle([x - 17, y - 20, x + 17, y + 22], 7, fill=(255, 214, 90),
                        outline=(160, 100, 30), width=3)
    d.rectangle([x - 19, y - 28, x + 19, y - 19], fill=(120, 70, 40))
    d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(255, 240, 170))

# door in the middle, teal, with the shop number big and clear
d.rounded_rectangle([258, 472, 342, 640], 40, fill=(32, 110, 120), outline=(20, 60, 70), width=6)
d.ellipse([272, 486, 328, 542], fill=(255, 238, 196), outline=(20, 60, 70), width=4)
d.text((300, 514), SHOP_NUMBER, font=font(FB, 40), fill=(160, 40, 40), anchor="mm")
d.ellipse([322, 566, 336, 580], fill=(255, 205, 70), outline=(160, 100, 30), width=2)
d.text((300, 612), "OPEN", font=font(FB, 19), fill=(255, 232, 170), anchor="mm")

# hanging sign: umbrella + sun
d.line([(486, 420), (540, 420)], fill=(90, 50, 30), width=6)
d.line([(528, 420), (528, 442)], fill=(90, 50, 30), width=4)
d.rounded_rectangle([492, 442, 564, 514], 12, fill=(252, 240, 214), outline=(90, 50, 30), width=4)
d.pieslice([504, 452, 552, 500], 180, 360, fill=(205, 48, 58))
d.line([(528, 476), (528, 498)], fill=(90, 50, 30), width=4)
d.ellipse([518, 486, 538, 506], fill=(255, 205, 70))

# planters with rain boots as pots
for x in (150, 450):
    d.polygon([(x - 34, 640), (x + 34, 640), (x + 26, 682), (x - 26, 682)],
               fill=(38, 130, 150), outline=(20, 70, 84))
    for dx, col in [(-18, (245, 120, 140)), (0, (255, 205, 70)), (18, (240, 90, 80))]:
        d.line([(x + dx, 640), (x + dx, 618)], fill=(70, 140, 80), width=4)
        d.ellipse([x + dx - 11, 600, x + dx + 11, 622], fill=col)

img.save("shopfront.png")
print("wrote shopfront.png", img.size)
