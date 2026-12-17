"""A tiny sleepy owl barista pours its first latte art: a hilariously crooked heart.
Drawn programmatically with PIL at 2x, downscaled to 1024x1024."""
import math, os, random
from PIL import Image, ImageDraw, ImageFont

S, W = 2, 1024
img = Image.new("RGB", (W*S, W*S), (255, 240, 218))
d = ImageDraw.Draw(img, "RGBA")
random.seed(5)
BROWN = (122, 82, 54); DARK = (74, 48, 32); CREAM = (255, 243, 222)
TEAL = (47, 143, 133); CORAL = (232, 106, 84); GOLD = (244, 190, 80)

def b(x, y, w, h): return [x*S, y*S, (x+w)*S, (y+h)*S]
def rr(x, y, w, h, r, **kw): d.rounded_rectangle(b(x, y, w, h), radius=r*S, **kw)
def el(x, y, w, h, **kw): d.ellipse(b(x, y, w, h), **kw)
def poly(pts, **kw): d.polygon([(x*S, y*S) for x, y in pts], **kw)
def line(pts, fill, w=6): d.line([(x*S, y*S) for x, y in pts], fill=fill, width=w*S, joint="curve")
def arc(x, y, w, h, a0, a1, fill, wdt=6): d.arc(b(x, y, w, h), a0, a1, fill=fill, width=wdt*S)
def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, size*S)
    return ImageFont.load_default(size=size*S)

# cafe wall gradient
for y in range(W):
    t = y/W
    d.line([(0, y*S), (W*S, y*S)], fill=(int(255-30*t), int(240-52*t), int(218-66*t)), width=S)
# arched sunrise window, left
rr(52, 92, 236, 380, 110, fill=(255, 226, 160), outline=(160, 105, 64), width=9*S)
el(96, 300, 150, 150, fill=(255, 176, 84))
poly([(52, 472), (150, 372), (238, 440), (288, 396), (288, 472)], fill=(196, 138, 96))
line([(170, 96), (170, 472)], (160, 105, 64), 7)
line([(56, 300), (284, 300)], (160, 105, 64), 7)
# sleepy bird silhouette on the sill
el(222, 428, 44, 34, fill=(90, 70, 80)); el(252, 414, 26, 26, fill=(90, 70, 80))
poly([(276, 424), (292, 430), (276, 436)], fill=(90, 70, 80))
# menu board, top right (chalk doodles, one legible word)
rr(716, 74, 256, 300, 18, fill=(52, 74, 70), outline=(140, 92, 58), width=10*S)
d.text((844*S, 122*S), "MENU", font=font(44), fill=CREAM, anchor="mm")
line([(762, 152), (926, 152)], (255, 243, 222, 170), 4)
for i, wln in enumerate((150, 118, 142, 96)):
    y = 190+i*42
    el(758, y-8, 16, 16, fill=(255, 243, 222, 200))
    line([(790, y), (790+wln, y)], (255, 243, 222, 165), 7)
# chalk cup doodle on board
arc(806, 316, 76, 44, 0, 180, (255, 243, 222, 220), 6)
line([(806, 316), (882, 316)], (255, 243, 222, 220), 6)
# wall clock: just after six, far too early
el(556, 84, 118, 118, fill=CREAM, outline=(140, 92, 58), width=8*S)
for i in range(12):
    a = i/12*2*math.pi
    el(615+44*math.cos(a)-4, 143+44*math.sin(a)-4, 8, 8, fill=(140, 92, 58))
line([(615, 143), (615, 178)], DARK, 8)          # hour hand near 6
line([(615, 143), (640, 118)], CORAL, 6)          # minute hand
el(607, 135, 16, 16, fill=DARK)
# string lights
line([(300+i*36, 52+int(30*math.sin(i/12*math.pi))) for i in range(13)], (150, 100, 64), 4)
for i in range(7):
    x = 322+i*62; y = 62+int(30*math.sin((i*1.72)/12*math.pi))
    line([(x, y), (x, y+18)], (150, 100, 64), 4)
    el(x-13, y+16, 26, 32, fill=(255, 214, 120), outline=(200, 150, 70), width=3*S)
    el(x-22, y+8, 44, 48, fill=(255, 214, 120, 60))
# shelf with cups under menu
rr(700, 420, 282, 16, 8, fill=(150, 96, 60))
for x, c in [(724, CORAL), (796, TEAL), (868, GOLD)]:
    poly([(x, 420), (x+8, 376), (x+52, 376), (x+60, 420)], fill=c, outline=DARK, width=4*S)
    arc(x+48, 382, 30, 28, -80, 80, DARK, 6)

# counter
poly([(0, 796), (1024, 796), (1024, 1024), (0, 1024)], fill=(168, 108, 70))
for x in range(90, 1024, 150):
    line([(x, 846), (x, 1024)], (146, 90, 56), 5)
rr(-8, 772, 1040, 42, 16, fill=(206, 146, 96), outline=(140, 90, 56), width=5*S)
el(330, 812, 420, 40, fill=(110, 66, 38, 80))   # owl shadow on counter

# ================= OWL =================
OX = 402
# ruffled ear tufts (one flopped)
poly([(268, 318), (238, 196), (338, 262)], fill=BROWN, outline=DARK, width=6*S)
poly([(500, 268), (592, 214), (556, 336)], fill=BROWN, outline=DARK, width=6*S)
poly([(286, 296), (268, 232), (322, 268)], fill=(170, 124, 84))
poly([(516, 282), (566, 246), (544, 314)], fill=(170, 124, 84))
# stray ruffled head feathers
for x, y, dx, dy in [(380, 252, -16, -44), (428, 246, 10, -50), (470, 258, 34, -38)]:
    line([(x, y), (x+dx, y+dy)], BROWN, 13)
    el(x+dx-11, y+dy-11, 22, 22, fill=BROWN)
# round body/head
el(OX-218, 244, 436, 548, fill=(150, 104, 68), outline=DARK, width=7*S)
# feather scallops on the sides
for row in range(5):
    for col, x in enumerate((OX-196, OX+150)):
        arc(x, 470+row*58, 52, 40, 20, 160, (122, 82, 54, 170), 6)
# face disc (heart-shaped barn-owl-ish mask)
el(OX-168, 300, 190, 240, fill=CREAM)
el(OX-22, 300, 190, 240, fill=CREAM)
poly([(OX-150, 430), (OX+150, 430), (OX, 592)], fill=CREAM)
# belly + apron
el(OX-150, 560, 300, 226, fill=(246, 228, 196))
poly([(OX-138, 588), (OX+138, 588), (OX+164, 792), (OX-164, 792)], fill=TEAL, outline=(32, 104, 96), width=6*S)
line([(OX-130, 592), (OX-84, 540)], TEAL, 18); line([(OX+130, 592), (OX+84, 540)], TEAL, 18)
rr(OX-138, 588, 276, 30, 14, fill=(38, 122, 112))
# apron pocket with a spoon + tiny heart stitch
rr(OX-72, 682, 144, 92, 18, fill=(38, 122, 112), outline=(24, 88, 80), width=5*S)
line([(OX+34, 700), (OX+58, 648)], (190, 198, 205), 10)
el(OX+44, 622, 30, 38, fill=(205, 214, 220), outline=(140, 150, 158), width=4*S)
def heart_pts(cx, cy, s, skew=0.0, squash=1.0):
    pts = []
    for i in range(60):
        t = i/60*2*math.pi
        x = 16*math.sin(t)**3
        y = 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
        pts.append((cx+(x+skew*y)*s, cy-y*s*squash))
    return pts
poly(heart_pts(OX-30, 726, 1.5), fill=(255, 214, 170))
# neckerchief
poly([(OX-84, 548), (OX+84, 548), (OX, 636)], fill=CORAL, outline=(190, 74, 54), width=5*S)
el(OX-20, 536, 40, 34, fill=(214, 88, 66), outline=(190, 74, 54), width=4*S)
# feet gripping the counter edge
for fx in (OX-108, OX+62):
    for dx in (-24, 0, 24):
        line([(fx+24, 788), (fx+24+dx, 818)], GOLD, 13)
        el(fx+24+dx-9, 810, 18, 18, fill=GOLD)
# left wing: droopy, clutching a towel
poly([(OX-196, 540), (OX-282, 660), (OX-196, 736), (OX-142, 620)], fill=BROWN, outline=DARK, width=6*S)
for i in range(3):
    arc(OX-262+i*8, 620+i*34, 74, 44, 30, 170, (104, 68, 42), 6)
for dx, dy in [(0, 0), (30, 18), (56, 40)]:
    el(OX-268+dx, 676+dy, 46, 30, fill=BROWN, outline=DARK, width=4*S)

# ---- face: one eye half-shut, one wide and watching the mug ----
# wide right eye, pupil down-right toward the pour
el(OX+34, 372, 108, 124, fill=(255, 255, 255), outline=DARK, width=6*S)
el(OX+62, 404, 62, 72, fill=(58, 36, 24))
el(OX+82, 420, 24, 28, fill=(30, 20, 14))
el(OX+74, 410, 15, 15, fill=(255, 255, 255))
arc(OX+30, 360, 116, 70, 195, 335, DARK, 10)      # raised brow
# half-shut left eye: heavy lid, lashes, sleepy pupil peeking
el(OX-142, 372, 108, 124, fill=(255, 255, 255), outline=DARK, width=6*S)
el(OX-112, 434, 48, 52, fill=(58, 36, 24))
el(OX-98, 448, 19, 20, fill=(30, 20, 14))
el(OX-106, 442, 10, 10, fill=(255, 255, 255))
lid = [(OX-88+56*math.cos(math.pi+i/20*math.pi), 434+62*math.sin(math.pi+i/20*math.pi)) for i in range(21)]
lid += [(OX-88+56*math.cos(i/20*math.pi), 428+18*math.sin(i/20*math.pi)) for i in range(21)]
poly(lid, fill=(176, 130, 88), outline=DARK, width=5*S)
arc(OX-130, 384, 84, 52, 15, 165, (150, 104, 68), 6)
arc(OX-118, 404, 60, 40, 15, 165, (150, 104, 68), 5)
arc(OX-146, 390, 116, 76, 15, 165, DARK, 9)       # lid line
for dx in (-36, 0, 36):
    line([(OX-88+dx, 446), (OX-88+dx-6, 466)], DARK, 6)
arc(OX-148, 338, 116, 64, 200, 330, DARK, 10)     # droopy brow
# cheeks + tiny concentrating beak, tongue tip out
el(OX-168, 478, 52, 32, fill=(244, 150, 130, 190))
el(OX+118, 478, 52, 32, fill=(244, 150, 130, 190))
poly([(OX-30, 492), (OX+30, 492), (OX, 540)], fill=(244, 160, 60), outline=(196, 116, 36), width=5*S)
el(OX-13, 524, 26, 30, fill=(240, 130, 140), outline=(196, 90, 100), width=3*S)
# Zzz drifting from the sleepy side
for (zx, zy, zs, za) in [(196, 300, 40, -14), (150, 238, 56, -10), (92, 162, 76, -6)]:
    tile = Image.new("RGBA", (zs*2*S, zs*2*S), (0, 0, 0, 0)); td = ImageDraw.Draw(tile)
    td.text((tile.width/2, tile.height/2), "Z", font=font(zs), fill=(96, 120, 160, 235), anchor="mm")
    tile = tile.rotate(za, resample=Image.BICUBIC, expand=True)
    img.paste(tile, (int(zx*S-tile.width/2), int(zy*S-tile.height/2)), tile)
d = ImageDraw.Draw(img, "RGBA")

# ================= MUG + CROOKED HEART =================
MX, MY = 742, 700
el(MX-196, 856, 392, 44, fill=(110, 66, 38, 90))            # shadow
el(MX-210, 838, 420, 58, fill=(255, 252, 246), outline=(196, 188, 175), width=5*S)  # saucer
arc(MX+128, MY+52, 128, 150, -78, 78, CORAL, 34)            # handle
arc(MX+128, MY+52, 128, 150, -78, 78, (190, 74, 54), 6)
poly([(MX-168, MY), (MX+168, MY), (MX+138, MY+196), (MX-138, MY+196)],
     fill=CORAL, outline=(190, 74, 54), width=7*S)
poly([(MX-168, MY), (MX-96, MY), (MX-82, MY+196), (MX-138, MY+196)], fill=(240, 132, 108))
# coffee surface
el(MX-168, MY-62, 336, 124, fill=(122, 74, 44), outline=(190, 74, 54), width=7*S)
el(MX-140, MY-48, 280, 96, fill=(146, 92, 54))
# THE crooked heart: skewed, squashed, one lobe bigger, tilted
heart = Image.new("RGBA", (W*S, W*S), (0, 0, 0, 0)); hd = ImageDraw.Draw(heart)
pts = []
for i in range(72):
    t = i/72*2*math.pi
    x = 16*math.sin(t)**3
    y = 13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t)
    if x < 0: x *= 1.32            # left lobe ballooned
    else: x *= 0.8; y -= 2.0      # right lobe shy and drooping
    pts.append(((MX+2+(x+0.2*y)*6.2)*S, (MY-4-y*6.2*0.52)*S))
hd.polygon(pts, fill=(255, 240, 214, 255))
heart = heart.rotate(-10, resample=Image.BICUBIC, center=(MX*S, MY*S))
img.paste(heart, (0, 0), heart); d = ImageDraw.Draw(img, "RGBA")
# milk dots + a splash escaping the rim
for x, y, r in [(MX-118, MY-16, 9), (MX+122, MY+8, 7), (MX+96, MY-26, 6), (MX-88, MY+18, 6)]:
    el(x-r, y-r*0.55, r*2, r*1.1, fill=(255, 240, 214, 230))
el(MX-196, MY+34, 26, 20, fill=(255, 240, 214), outline=(210, 190, 160), width=3*S)
# steam curls
for cx in (MX-84, MX+70):
    line([(cx+18*math.sin(t/20), MY-58-t) for t in range(0, 92, 6)], (255, 255, 255, 205), 10)

# ================= POURING WING + PITCHER =================
# wing reaching out over the mug
poly([(OX+168, 556), (648, 470), (676, 540), (OX+196, 668)], fill=BROWN, outline=DARK, width=6*S)
for i in range(3):
    arc(560+i*36, 520+i*30, 66, 40, 200, 340, (104, 68, 42), 6)
# steel milk pitcher, tilted, spout toward the mug
pitch = Image.new("RGBA", (W*S, W*S), (0, 0, 0, 0)); pd = ImageDraw.Draw(pitch)
pd.polygon([(x*S, y*S) for x, y in [(596, 428), (724, 428), (700, 566), (620, 566)]],
           fill=(196, 206, 214), outline=(110, 122, 132), width=6*S)
pd.polygon([(x*S, y*S) for x, y in [(596, 428), (640, 428), (632, 566), (620, 566)]], fill=(226, 234, 240))
pd.ellipse(b(596, 404, 128, 48), fill=(255, 250, 240), outline=(110, 122, 132), width=6*S)
pd.polygon([(x*S, y*S) for x, y in [(700, 420), (772, 452), (716, 486)]], fill=(196, 206, 214), outline=(110, 122, 132), width=6*S)
pd.arc(b(560, 446, 62, 92), 90, 270, fill=(110, 122, 132), width=13*S)
pitch = pitch.rotate(36, resample=Image.BICUBIC, center=(660*S, 500*S))
img.paste(pitch, (0, 0), pitch); d = ImageDraw.Draw(img, "RGBA")
# wingtip feathers gripping the pitcher handle
for dx, dy in [(0, 0), (26, 14), (48, 32)]:
    el(596+dx, 512+dy, 44, 30, fill=BROWN, outline=DARK, width=4*S)
# the milk stream: a wobbly ribbon from spout to heart
stream = [((1-u)**2*716+2*(1-u)*u*768+u*u*744, (1-u)**2*410+2*(1-u)*u*536+u*u*662) for u in [i/24 for i in range(25)]]
line(stream, (255, 250, 240), 15)
line(stream, (255, 255, 255), 7)
for x, y, r in [(764, 556, 6), (758, 612, 7), (738, 668, 8)]:
    el(x-r, y-r, r*2, r*2, fill=(255, 250, 240))

# croissant on a plate, front left + scattered beans
el(64, 842, 252, 52, fill=(255, 252, 246), outline=(196, 188, 175), width=5*S)
for cx, cy, w_, h_ in [(122, 836, 68, 54), (176, 824, 82, 66), (232, 836, 68, 54)]:
    el(cx-w_/2, cy-h_/2, w_, h_, fill=(222, 156, 84), outline=(170, 108, 48), width=5*S)
    arc(cx-w_/2+8, cy-h_/2+6, w_-16, h_-14, 200, 330, (246, 196, 124), 7)
random.seed(9)
for _ in range(14):
    x, y = random.uniform(360, 560), random.uniform(880, 968)
    el(x-13, y-9, 26, 18, fill=(104, 64, 38))
    arc(x-10, y-7, 20, 14, 20, 160, (70, 42, 24), 4)
# sparkles of pride around the mug
def spark(cx, cy, r, fill):
    poly([(cx, cy-r), (cx+r*.26, cy-r*.26), (cx+r, cy), (cx+r*.26, cy+r*.26),
          (cx, cy+r), (cx-r*.26, cy+r*.26), (cx-r, cy), (cx-r*.26, cy-r*.26)], fill=fill)
spark(540, 640, 20, GOLD); spark(946, 600, 17, GOLD); spark(896, 492, 13, (255, 214, 120))

out = img.resize((W, W), Image.LANCZOS)
os.makedirs("/output", exist_ok=True)
out.save("/output/entry.png", optimize=True)
print("wrote /output/entry.png", out.size)
