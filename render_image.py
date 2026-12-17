"""Render 'BEEP Bakes Bread' — one warm kitchen scene, drawn in code.

A friendly little robot, wearing a chef hat and a flour-dusted apron,
proudly presents its very first loaf. Everything is vector shapes on a
1024x1024 canvas: morning window, glowing oven, hanging utensils,
ingredients on the counter, steam curls and a hopeful cat.
"""
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W = H = 1024
random.seed(17)

# palette
CREAM = (252, 240, 214)
WALL_TOP = (250, 226, 183)
WALL_BOT = (243, 201, 152)
WOOD = (146, 96, 58)
WOOD_DARK = (110, 69, 40)
TEAL = (64, 145, 140)
TEAL_DARK = (42, 105, 102)
CORAL = (238, 108, 84)
GOLD = (245, 176, 65)
BREAD = (214, 141, 66)
BREAD_DARK = (171, 99, 40)
METAL = (196, 214, 220)
METAL_DARK = (120, 148, 158)
INK = (58, 44, 36)
WHITE = (255, 252, 246)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


def rr(box, rad, **kw):
    d.rounded_rectangle(box, radius=rad, **kw)


def ellipse(box, **kw):
    d.ellipse(box, **kw)


def shadow(box, blur=18, alpha=70):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(layer).ellipse(box, fill=(60, 35, 15, alpha))
    img.paste(Image.alpha_composite(img.convert("RGBA"),
              layer.filter(ImageFilter.GaussianBlur(blur))).convert("RGB"), (0, 0))


# --- wall gradient -------------------------------------------------------
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=tuple(
        int(WALL_TOP[i] + (WALL_BOT[i] - WALL_TOP[i]) * t) for i in range(3)))

# tiled backsplash band
for x in range(0, W, 86):
    for y in range(560, 720, 54):
        rr([x + 4, y + 4, x + 82, y + 50], 8, fill=(248, 220, 178, 90),
           outline=(226, 182, 128, 90), width=2)

# --- window with morning sun (left) --------------------------------------
rr([64, 84, 356, 430], 26, fill=(255, 214, 140), outline=WOOD, width=14)
for i in range(26):  # sun rays
    a = i * math.pi / 13
    d.line([(150, 190), (150 + 150 * math.cos(a), 190 + 150 * math.sin(a))],
           fill=(255, 190, 90, 70), width=9)
ellipse([96, 136, 204, 244], fill=(255, 196, 84), outline=(240, 160, 60), width=5)
for cx, cy, s in [(250, 150, 1.0), (300, 250, 0.8), (140, 330, 0.9)]:
    for dx, dy, r in [(0, 0, 34), (36, 6, 26), (-36, 8, 24)]:
        ellipse([cx + dx * s - r * s, cy + dy * s - r * 0.62 * s,
                 cx + dx * s + r * s, cy + dy * s + r * 0.62 * s],
                fill=(255, 248, 232, 235))
d.line([(210, 84), (210, 430)], fill=WOOD, width=12)
d.line([(64, 257), (356, 257)], fill=WOOD, width=12)
# plant on the sill
rr([268, 372, 330, 424], 8, fill=CORAL)
for a in range(-70, 81, 24):
    x2 = 299 + 62 * math.sin(math.radians(a))
    y2 = 374 - 62 * math.cos(math.radians(a))
    d.line([(299, 378), (x2, y2)], fill=(74, 140, 84), width=7)
    ellipse([x2 - 15, y2 - 11, x2 + 15, y2 + 11], fill=(96, 168, 102))

# --- shelf with jars (right) ---------------------------------------------
rr([640, 196, 972, 220], 8, fill=WOOD)
for x, h, col, label in [(664, 96, (250, 238, 210), "FLOUR"),
                         (762, 78, (240, 196, 110), "OATS"),
                         (852, 104, (226, 150, 96), "HONEY")]:
    rr([x, 196 - h, x + 76, 196], 12, fill=col, outline=WOOD_DARK, width=3)
    rr([x - 4, 196 - h - 16, x + 80, 196 - h + 4], 7, fill=TEAL_DARK)
    d.text((x + 38, 196 - h / 2), label, font=font(17), fill=INK, anchor="mm")

# recipe card pinned up
rr([668, 262, 962, 478], 14, fill=WHITE, outline=(216, 188, 150), width=3)
ellipse([806, 248, 830, 272], fill=CORAL)
d.text((815, 300), "RECIPE No.1", font=font(30), fill=TEAL_DARK, anchor="mm")
for i, line in enumerate(["flour + water + yeast", "knead gently (beep!)",
                          "wait... wait... rise!", "bake until golden",
                          "share with friends"]):
    d.text((700, 344 + i * 27), "·  " + line, font=font(21, False),
           fill=INK, anchor="lm")

# --- counter --------------------------------------------------------------
rr([-10, 712, W + 10, 790], 10, fill=WOOD)
rr([-10, 712, W + 10, 738], 10, fill=(172, 118, 74))
d.rectangle([0, 790, W, H], fill=(196, 142, 92))
for x in range(60, W, 150):
    d.line([(x, 800), (x - 26, H)], fill=(176, 124, 78), width=5)

# oven (right, glowing)
rr([700, 560, 976, 884], 22, fill=(92, 96, 108), outline=(62, 66, 78), width=6)
rr([730, 616, 946, 790], 16, fill=(70, 38, 22))
for r in range(90, 8, -14):
    ellipse([838 - r * 1.25, 706 - r * 0.72, 838 + r * 1.25, 706 + r * 0.72],
            fill=(255, 140 + r // 2, 50, 46))
rr([762, 668, 914, 736], 34, fill=BREAD, outline=BREAD_DARK, width=4)
for x in (800, 838, 876):
    d.arc([x - 20, 664, x + 20, 700], 200, 340, fill=BREAD_DARK, width=6)
rr([724, 578, 952, 600], 10, fill=METAL_DARK)
for x in (760, 838, 916):
    ellipse([x - 17, 806, x + 17, 840], fill=METAL, outline=INK, width=3)
    d.line([(x, 823), (x + 10, 812)], fill=CORAL, width=5)

# mixing bowl + ingredients (left of robot)
ellipse([86, 640, 300, 716], fill=TEAL, outline=TEAL_DARK, width=5)
ellipse([98, 632, 288, 678], fill=(252, 244, 224))
ellipse([150, 612, 238, 664], fill=(250, 236, 204), outline=(232, 206, 164), width=3)
d.line([(238, 640), (322, 566)], fill=WOOD_DARK, width=13)  # spoon handle
ellipse([306, 540, 352, 584], fill=WOOD)
rr([28, 724, 102, 790], 8, fill=(250, 238, 210), outline=WOOD_DARK, width=3)
d.text((65, 758), "YEAST", font=font(16), fill=INK, anchor="mm")
for x, y in [(120, 730), (210, 744), (330, 736), (440, 748)]:  # flour puffs
    ellipse([x - 30, y - 10, x + 30, y + 10], fill=(255, 250, 238, 200))

shadow([300, 884, 724, 952])

# --- robot body ------------------------------------------------------------
rr([392, 520, 632, 852], 64, fill=METAL, outline=METAL_DARK, width=6)
# apron
d.polygon([(448, 560), (576, 560), (612, 848), (412, 848)],
          fill=(255, 248, 234), outline=(224, 200, 168))
d.line([(448, 560), (512, 512), (576, 560)], fill=CORAL, width=9)
rr([468, 726, 556, 800], 12, outline=CORAL, width=5)
ellipse([512 - 26, 628, 512 + 26, 680], fill=GOLD, outline=BREAD_DARK, width=3)
d.text((512, 654), "♥", font=font(30), fill=CORAL, anchor="mm")
for x, y in [(470, 700), (552, 768), (492, 812)]:  # flour smudges
    ellipse([x - 20, y - 8, x + 20, y + 8], fill=(255, 255, 255, 170))
# chest light + buttons
ellipse([486, 528, 538, 556], fill=(140, 230, 180), outline=TEAL_DARK, width=3)
# legs / feet
for x in (446, 546):
    rr([x, 848, x + 34, 904], 12, fill=METAL_DARK)
    rr([x - 14, 898, x + 62, 928], 14, fill=TEAL_DARK)

# --- arms holding the tray -------------------------------------------------
d.line([(404, 580), (306, 668), (330, 726)], fill=METAL_DARK, width=42,
       joint="curve")
d.line([(620, 580), (718, 668), (694, 726)], fill=METAL_DARK, width=42,
       joint="curve")
for x in (330, 694):  # oven mitts
    ellipse([x - 40, 688, x + 40, 764], fill=CORAL, outline=(196, 78, 58), width=4)
    for dx in (-18, 0, 18):
        d.line([(x + dx, 700), (x + dx, 752)], fill=(255, 190, 170), width=4)
# tray + the proud first loaf
rr([306, 700, 718, 730], 14, fill=(150, 158, 168), outline=(104, 112, 124), width=4)
rr([392, 612, 632, 706], 46, fill=BREAD, outline=BREAD_DARK, width=5)
rr([392, 612, 632, 662], 46, fill=(232, 168, 88))
for x in (452, 512, 572):
    d.arc([x - 30, 600, x + 30, 652], 195, 345, fill=(250, 224, 170), width=10)
    d.arc([x - 30, 600, x + 30, 652], 195, 345, fill=BREAD_DARK, width=3)
for sx in (452, 512, 572):  # steam curls
    pts = [(sx + 16 * math.sin(t / 26), 596 - t) for t in range(0, 96, 6)]
    d.line(pts, fill=(146, 178, 196, 240), width=10, joint="curve")

# --- head ------------------------------------------------------------------
rr([372, 252, 652, 528], 84, fill=METAL, outline=METAL_DARK, width=6)
rr([404, 300, 620, 478], 62, fill=(38, 52, 66))
# rosy cheeks, happy closed-arc eyes, open smile
for x in (452, 572):
    ellipse([x - 30, 404, x + 30, 440], fill=(255, 150, 140, 190))
    d.arc([x - 34, 338, x + 34, 398], 200, 340, fill=(150, 240, 210), width=11)
d.pieslice([478, 392, 546, 458], 15, 165, fill=(255, 246, 230))
d.arc([478, 392, 546, 458], 15, 165, fill=(150, 240, 210), width=8)
# ear dials + antenna heart
for x in (356, 640):
    ellipse([x, 372, x + 34, 430], fill=GOLD, outline=BREAD_DARK, width=4)
d.line([(512, 252), (512, 196)], fill=METAL_DARK, width=10)
d.text((512, 172), "♥", font=font(58), fill=CORAL, anchor="mm")
# chef hat, slightly tilted, flour-dusted
hat = Image.new("RGBA", (360, 220), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
for cx, cy, r in [(110, 110, 66), (180, 78, 78), (252, 110, 66), (180, 122, 72)]:
    hd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE,
               outline=(222, 206, 184), width=4)
hd.rounded_rectangle([84, 128, 278, 196], radius=18, fill=WHITE,
                     outline=(222, 206, 184), width=4)
for x in range(112, 262, 30):
    hd.line([(x, 138), (x, 188)], fill=(232, 218, 196), width=5)
img.paste(Image.alpha_composite(img.convert("RGBA"),
          Image.new("RGBA", (W, H), (0, 0, 0, 0))).convert("RGB"), (0, 0))
base = img.convert("RGBA")
base.alpha_composite(hat.rotate(7, expand=True, resample=Image.BICUBIC), (322, 66))
img = base.convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

# sparkles of pride
for x, y, s in [(300, 470, 20), (982, 512, 20), (664, 300, 16),
                (348, 300, 15), (760, 560, 17), (262, 560, 15)]:
    d.polygon([(x, y - s), (x + s * 0.28, y - s * 0.28), (x + s, y),
               (x + s * 0.28, y + s * 0.28), (x, y + s),
               (x - s * 0.28, y + s * 0.28), (x - s, y),
               (x - s * 0.28, y - s * 0.28)], fill=(255, 205, 92, 235))

# hopeful cat by the counter
ellipse([96, 856, 226, 952], fill=(96, 88, 104))
ellipse([118, 792, 204, 878], fill=(96, 88, 104))
for x in (128, 178):
    d.polygon([(x, 806), (x + 14, 762), (x + 30, 802)], fill=(96, 88, 104))
    d.polygon([(x + 7, 800), (x + 15, 776), (x + 23, 798)], fill=(255, 176, 188))
for x in (146, 178):
    ellipse([x - 7, 826, x + 7, 844], fill=(255, 220, 130))
d.arc([152, 840, 174, 858], 20, 160, fill=WHITE, width=4)
pts = [(222 + 8 * math.sin(t / 18), 930 - t) for t in range(0, 92, 6)]
d.line(pts, fill=(96, 88, 104), width=17, joint="curve")

# caption banner
rr([196, 946, 828, 1006], 30, fill=(58, 44, 36, 225))
d.text((512, 977), "BEEP's first loaf — baked with love",
       font=font(31), fill=(255, 236, 200), anchor="mm")

img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
img.save("entry.png")
print("entry.png", img.size)
