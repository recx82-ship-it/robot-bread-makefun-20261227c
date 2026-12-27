import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

# A tiny earnest kitchen robot, dusted in flour, proudly presenting a
# hilariously lopsided sourdough loaf. Everything is drawn with PIL
# shapes at 2x and downscaled; a fixed seed keeps the flour scatter and
# tile variation identical on every run. No text anywhere in the image.
S = 2
W = 1024 * S
rng = random.Random(20261227)

img = Image.new("RGB", (W, W), (250, 231, 199))
d = ImageDraw.Draw(img, "RGBA")


def xy(*vals):
    return tuple(v * S for v in vals)


# --- kitchen wall: warm cream with soft sage tiles ---
for row in range(6):
    for col in range(8):
        shade = rng.choice([(196, 216, 196), (188, 210, 190), (204, 222, 200)])
        x0, y0 = col * 128, 40 + row * 104
        d.rounded_rectangle(xy(x0 + 4, y0 + 4, x0 + 124, y0 + 100), 10 * S, fill=shade + (255,))
# hanging pans and a shelf with jars (background storytelling)
d.line(xy(96, 84, 96, 150), fill=(120, 96, 78, 255), width=5 * S)
d.ellipse(xy(58, 148, 134, 224), fill=(96, 110, 118, 255))
d.ellipse(xy(70, 160, 122, 212), fill=(128, 142, 150, 255))
d.line(xy(928, 84, 928, 140), fill=(120, 96, 78, 255), width=5 * S)
d.ellipse(xy(894, 138, 962, 206), fill=(176, 92, 74, 255))
d.ellipse(xy(906, 150, 950, 194), fill=(198, 118, 96, 255))
for jx, jc in [(150, (232, 176, 96)), (216, (214, 120, 92)), (790, (150, 186, 170)), (856, (232, 176, 96))]:
    d.rounded_rectangle(xy(jx, 300, jx + 46, 362), 8 * S, fill=jc + (255,))
    d.rectangle(xy(jx + 4, 288, jx + 42, 304), fill=(120, 96, 78, 255))
d.rectangle(xy(120, 362, 904, 378), fill=(150, 110, 78, 255))

# --- oven glow behind the robot ---
d.rounded_rectangle(xy(330, 430, 694, 790), 36 * S, fill=(84, 72, 76, 255))
d.rounded_rectangle(xy(360, 470, 664, 720), 26 * S, fill=(58, 46, 52, 255))
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(xy(390, 500, 634, 700), fill=(255, 150, 60, 150))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow.filter(ImageFilter.GaussianBlur(30 * S))).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
d.rounded_rectangle(xy(330, 430, 694, 790), 36 * S, outline=(84, 72, 76, 255), width=10 * S)
for kx in (420, 512, 604):
    d.ellipse(xy(kx - 16, 738, kx + 16, 770), fill=(210, 190, 170, 255))

# --- counter ---
d.rectangle(xy(0, 790, 1024, 1024), fill=(172, 124, 86, 255))
d.rectangle(xy(0, 790, 1024, 822), fill=(196, 148, 104, 255))
for gx in range(0, 1024, 128):
    d.line(xy(gx, 822, gx + 40, 1024), fill=(150, 106, 72, 120), width=3 * S)

# --- the robot: small, round, mint and cream ---
cx = 512
# stubby legs and feet on the counter
for lx in (452, 540):
    d.rounded_rectangle(xy(lx, 742, lx + 34, 806), 12 * S, fill=(110, 140, 140, 255))
    d.rounded_rectangle(xy(lx - 12, 796, lx + 52, 826), 14 * S, fill=(226, 110, 86, 255))
# body
d.rounded_rectangle(xy(408, 540, 616, 764), 70 * S, fill=(168, 214, 196, 255), outline=(96, 140, 130, 255), width=6 * S)
d.rounded_rectangle(xy(448, 600, 576, 720), 36 * S, fill=(250, 244, 224, 255))
# chest dial and heart light (earnest, not text)
d.ellipse(xy(478, 626, 546, 694), fill=(255, 255, 255, 255), outline=(150, 160, 150, 255), width=4 * S)
d.line(xy(512, 660, 534, 640), fill=(226, 110, 86, 255), width=6 * S)
for hx, hy in [(466, 716), (512, 728), (558, 716)]:
    d.ellipse(xy(hx - 9, hy - 9, hx + 9, hy + 9), fill=(240, 170, 80, 255))
# head: big dome, wide proud eyes, rosy cheeks
d.rounded_rectangle(xy(386, 300, 638, 556), 110 * S, fill=(232, 244, 238, 255), outline=(96, 140, 130, 255), width=6 * S)
d.rounded_rectangle(xy(420, 348, 604, 512), 80 * S, fill=(52, 64, 72, 255))
for ex in (478, 546):
    d.ellipse(xy(ex - 30, 396, ex + 30, 456), fill=(255, 255, 255, 255))
    d.ellipse(xy(ex - 15, 412, ex + 15, 448), fill=(40, 48, 56, 255))
    d.ellipse(xy(ex - 6, 416, ex + 6, 430), fill=(255, 255, 255, 255))
# raised earnest brows and a small proud open smile
d.arc(xy(442, 372, 514, 420), 200, 330, fill=(255, 220, 170, 255), width=7 * S)
d.arc(xy(510, 372, 582, 420), 210, 340, fill=(255, 220, 170, 255), width=7 * S)
d.pieslice(xy(482, 448, 542, 500), 15, 165, fill=(255, 214, 170, 255))
d.ellipse(xy(430, 452, 472, 482), fill=(244, 150, 140, 170))
d.ellipse(xy(552, 452, 594, 482), fill=(244, 150, 140, 170))
# ears / side dials and antenna with a flour-dusted bobble
for ex in (372, 624):
    d.rounded_rectangle(xy(ex, 416, ex + 28, 478), 12 * S, fill=(226, 110, 86, 255))
d.line(xy(512, 300, 512, 238), fill=(96, 140, 130, 255), width=8 * S)
d.ellipse(xy(488, 206, 536, 254), fill=(240, 170, 80, 255), outline=(200, 130, 60, 255), width=4 * S)
# chef hat, slightly askew
hat = Image.new("RGBA", (W, W), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
for hx, hy, hr in [(452, 268, 62), (512, 238, 74), (572, 268, 62)]:
    hd.ellipse(xy(hx - hr, hy - hr, hx + hr, hy + hr), fill=(255, 252, 246, 255), outline=(214, 204, 188, 255), width=4 * S)
hd.rounded_rectangle(xy(430, 272, 594, 326), 18 * S, fill=(255, 252, 246, 255), outline=(214, 204, 188, 255), width=4 * S)
hat = hat.rotate(7, center=(512 * S, 300 * S), resample=Image.BICUBIC)
img.paste(Image.alpha_composite(img.convert("RGBA"), hat).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# --- arms raised, holding the loaf up like a trophy ---
for side, sx, hx in [(-1, 416, 330), (1, 608, 694)]:
    d.line(xy(sx, 620, hx, 648), fill=(110, 150, 144, 255), width=34 * S)
    d.ellipse(xy(hx - 26, 622, hx + 26, 674), fill=(250, 244, 224, 255), outline=(150, 160, 150, 255), width=4 * S)
    for f in range(3):
        fx = hx + side * (10 + f * 12)
        d.line(xy(fx, 630, fx + side * 8, 602), fill=(250, 244, 224, 255), width=11 * S)

# --- the hilariously lopsided loaf, held at chest height so the proud
# face stays visible above it (first render hid the face entirely) ---
loaf = Image.new("RGBA", (W, W), (0, 0, 0, 0))
ld = ImageDraw.Draw(loaf)
DY = 196
# main blob: tall bulge on the left, sad slope down to the right
ld.polygon([xy(330, 470 + DY), xy(336, 380 + DY), xy(392, 318 + DY), xy(478, 300 + DY), xy(560, 330 + DY),
            xy(648, 392 + DY), xy(694, 452 + DY), xy(688, 478 + DY), xy(340, 482 + DY)], fill=(214, 152, 84, 255))
ld.ellipse(xy(330, 300 + DY, 560, 470 + DY), fill=(226, 166, 96, 255))
ld.ellipse(xy(520, 356 + DY, 700, 486 + DY), fill=(206, 140, 76, 255))
ld.rectangle(xy(330, 440 + DY, 700, 486 + DY), fill=(196, 128, 68, 255))
# uneven scoring slashes, one heroic, the rest giving up
for sx, sy, ln, ang in [(400, 352 + DY, 92, -24), (492, 344 + DY, 70, -18), (572, 382 + DY, 46, -10), (628, 420 + DY, 26, -4)]:
    ex, ey = sx + ln * math.cos(math.radians(ang)), sy + ln * math.sin(math.radians(ang))
    ld.line(xy(sx, sy, ex, ey), fill=(250, 228, 186, 255), width=13 * S)
    ld.line(xy(sx, sy + 7, ex, ey + 7), fill=(170, 104, 52, 160), width=5 * S)
# a runaway bubble and a droopy ear of crust
ld.ellipse(xy(356, 316 + DY, 420, 372 + DY), fill=(238, 186, 116, 255), outline=(190, 124, 64, 255), width=4 * S)
ld.pieslice(xy(640, 386 + DY, 724, 470 + DY), 300, 90, fill=(188, 118, 60, 255))
loaf = loaf.rotate(-6, center=(512 * S, (430 + DY) * S), resample=Image.BICUBIC)
img.paste(Image.alpha_composite(img.convert("RGBA"), loaf).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")
# steam curls rising off the loaf, beside the cheeks
for sx in (386, 638):
    pts = [(sx + 20 * math.sin(t / 26.0), 492 - t) for t in range(0, 96, 6)]
    d.line([xy(px, py) for px, py in pts], fill=(255, 255, 255, 190), width=9 * S)

# mittens gripping the loaf's sides, drawn in front so the hold reads
for hx in (338, 686):
    d.ellipse(xy(hx - 30, 618, hx + 30, 676), fill=(250, 244, 224, 255), outline=(150, 160, 150, 255), width=4 * S)
    for f in range(3):
        d.line(xy(hx - 16 + f * 16, 626, hx - 16 + f * 16, 600), fill=(250, 244, 224, 255), width=11 * S)

# --- flour: dusted over robot, hat, loaf and counter ---
for _ in range(260):
    fx = rng.gauss(512, 210)
    fy = rng.gauss(560, 260)
    if 300 < fx < 724 and 180 < fy < 830:
        r = rng.uniform(2, 9)
        d.ellipse(xy(fx - r, fy - r, fx + r, fy + r), fill=(255, 255, 255, rng.randint(90, 220)))
for _ in range(90):
    fx, fy = rng.uniform(60, 964), rng.uniform(800, 980)
    r = rng.uniform(3, 14)
    d.ellipse(xy(fx - r, fy - r / 2, fx + r, fy + r / 2), fill=(255, 252, 244, rng.randint(80, 190)))
# a flour handprint on the robot's cheek and a white nose dab
d.ellipse(xy(556, 458, 590, 486), fill=(255, 255, 255, 200))
d.ellipse(xy(500, 446, 524, 462), fill=(255, 255, 255, 220))

# --- props: flour sack, rolling pin, scattered wheat ---
d.rounded_rectangle(xy(120, 668, 262, 828), 26 * S, fill=(238, 226, 204, 255), outline=(196, 176, 148, 255), width=5 * S)
d.ellipse(xy(138, 640, 244, 692), fill=(255, 255, 255, 255))
d.ellipse(xy(158, 700, 224, 766), fill=(226, 204, 170, 255))  # plain sack patch, no text
d.line(xy(742, 852, 946, 812), fill=(214, 172, 120, 255), width=34 * S)
d.line(xy(712, 858, 748, 850), fill=(150, 106, 72, 255), width=16 * S)
d.line(xy(940, 814, 978, 806), fill=(150, 106, 72, 255), width=16 * S)
for wx in (286, 316, 716):
    d.line(xy(wx, 900, wx + 14, 812), fill=(206, 164, 84, 255), width=5 * S)
    for g in range(5):
        gy = 824 + g * 16
        d.ellipse(xy(wx + 2 - 14, gy, wx + 2 + 4, gy + 20), fill=(228, 188, 104, 255))
        d.ellipse(xy(wx + 16, gy, wx + 34, gy + 20), fill=(228, 188, 104, 255))

out = img.resize((1024, 1024), Image.LANCZOS)
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.png")
out.save(path, format="PNG")
check = Image.open(path)
assert check.size == (1024, 1024), check.size
print(f"wrote {path} {check.size[0]}x{check.size[1]} {os.path.getsize(path)} bytes")
