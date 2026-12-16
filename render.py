"""Render entry.png: a snowman on his first day selling ice cream at the beach.

Drawn from scratch with Pillow at 2x supersampling, downscaled to 1024x1024.
The grading program (main.py) only copies the pre-rendered entry.png; this
script is included in the repo so the artwork's authorship is visible.
"""
import math
from PIL import Image, ImageDraw

S = 2                      # supersample factor
W = H = 1024
img = Image.new("RGB", (W * S, H * S), (120, 220, 245))
d = ImageDraw.Draw(img, "RGBA")

INK = (23, 63, 79)         # dark teal outline
WHITE = (255, 255, 255)
SHADE = (196, 234, 246)
CORAL = (255, 90, 95)
TEAL = (0, 169, 183)
SUNNY = (255, 214, 59)
ORANGE = (255, 122, 26)


def P(points):
    return [(x * S, y * S) for x, y in points]


def ellipse(box, fill=None, outline=None, width=1):
    d.ellipse([c * S for c in box], fill=fill, outline=outline, width=width * S)


def circle(cx, cy, r, fill=None, outline=None, width=1):
    ellipse([cx - r, cy - r, cx + r, cy + r], fill, outline, width)


def poly(points, fill=None, outline=None, width=1):
    d.polygon(P(points), fill=fill)
    if outline:
        d.line(P(points + [points[0]]), fill=outline, width=width * S, joint="curve")


def line(points, fill=INK, width=6):
    d.line(P(points), fill=fill, width=width * S, joint="curve")
    for x, y in (points[0], points[-1]):
        circle(x, y, width / 2, fill=fill)


def rrect(box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle([c * S for c in box], radius=radius * S,
                        fill=fill, outline=outline, width=width * S)


def arc(box, start, end, fill=INK, width=6):
    d.arc([c * S for c in box], start, end, fill=fill, width=width * S)


def drip(cx, top, length, w=16, fill=(214, 244, 252)):
    """A melting droplet: slim neck flowing into a round bulb at the bottom."""
    bulb_y = top + length - w
    pts = [(cx - w * 0.38, top), (cx - w * 0.72, top + length * 0.34)]
    for i in range(13):
        a = math.pi - i * math.pi / 12          # left -> bottom -> right
        pts.append((cx + w * math.cos(a), bulb_y + w * math.sin(a)))
    pts += [(cx + w * 0.72, top + length * 0.34), (cx + w * 0.38, top)]
    poly(pts, fill=fill, outline=INK, width=4)
    circle(cx - w * 0.34, bulb_y + w * 0.18, w * 0.2, fill=WHITE)


def sweat(cx, cy, size=18, flip=1):
    """A classic flying sweat drop: pointed tip up, round belly below."""
    pts = [(cx + flip * size * 0.25, cy - size * 1.7)]
    for i in range(1, 9):
        t = i / 8
        pts.append((cx + size * math.sin(t * math.pi * 0.58),
                    cy - size * 1.7 + t * size * 1.9))
    for i in range(1, 13):
        a = -math.pi * 0.08 + i * math.pi * 1.16 / 12
        pts.append((cx + size * math.cos(a), cy + size * 0.25 + size * math.sin(a)))
    for i in range(7, 0, -1):
        t = i / 8
        pts.append((cx - size * math.sin(t * math.pi * 0.58),
                    cy - size * 1.7 + t * size * 1.9))
    poly(pts, fill=(140, 225, 250), outline=INK, width=4)
    circle(cx - size * 0.32, cy + size * 0.35, size * 0.2, fill=WHITE)


def scoop(cx, cy, r, color, dark):
    """An ice-cream scoop with a scalloped melting bottom edge."""
    circle(cx, cy, r, fill=color, outline=INK, width=6)
    for i, fx in enumerate((-0.72, -0.36, 0.0, 0.36, 0.72)):
        rr = r * (0.30 if i % 2 else 0.24)
        circle(cx + fx * r, cy + r * 0.82, rr, fill=color)
        arc([cx + fx * r - rr, cy + r * 0.82 - rr, cx + fx * r + rr, cy + r * 0.82 + rr],
            15, 165, INK, 5)
    ellipse([cx - r * 0.62, cy - r * 0.72, cx - r * 0.08, cy - r * 0.28],
            fill=(255, 255, 255, 130))
    for fx, fy in ((-0.35, 0.05), (0.3, -0.25), (0.05, 0.4)):
        circle(cx + fx * r, cy + fy * r, r * 0.07, fill=dark)


def cone(cx, top, w, h):
    """Waffle cone pointing down from (cx, top)."""
    poly([(cx - w, top), (cx + w, top), (cx, top + h)], fill=(232, 164, 84),
         outline=INK, width=6)
    for t in (0.25, 0.5, 0.75):
        y = top + h * t
        half = w * (1 - t)
        line([(cx - half, y), (cx + half * 0.4, y + h * 0.16)], (176, 108, 44), 5)
        line([(cx + half, y), (cx - half * 0.4, y + h * 0.16)], (176, 108, 44), 5)


# ---------------------------------------------------------------- sky & sun
for y in range(0, 430):
    t = y / 430
    col = (int(47 + 140 * t), int(185 + 55 * t), int(232 + 18 * t))
    d.line([(0, y * S), (W * S, y * S)], fill=col, width=S)

# sun with rays, top right, grinning at its victim
sx, sy = 884, 126
for i in range(12):
    a = i * math.pi / 6 + 0.26
    long = 146 if i % 2 == 0 else 120
    line([(sx + 90 * math.cos(a), sy + 90 * math.sin(a)),
          (sx + long * math.cos(a), sy + long * math.sin(a))], (255, 170, 40), 16)
circle(sx, sy, 88, fill=SUNNY, outline=(240, 150, 30), width=7)
circle(sx - 30, sy - 16, 10, fill=INK)
circle(sx + 32, sy - 16, 10, fill=INK)
arc([sx - 38, sy - 4, sx + 38, sy + 54], 15, 165, INK, 8)
circle(sx - 54, sy + 20, 14, fill=(255, 160, 90, 160))
circle(sx + 54, sy + 20, 14, fill=(255, 160, 90, 160))
# heat shimmer between sun and snowman
for hx, hy in ((640, 120), (700, 210), (590, 230)):
    pts = [(hx + 16 * math.sin(t / 9), hy + t) for t in range(0, 64, 4)]
    line(pts, (255, 255, 255, 190), 7)

# clouds
for cx, cy, sc in ((150, 118, 1.0), (430, 78, 0.72)):
    for dx, dy, r in ((-58, 10, 42), (0, -14, 56), (58, 8, 44), (0, 16, 50)):
        circle(cx + dx * sc, cy + dy * sc, r * sc, fill=(255, 255, 255, 235))
# seagulls
for gx, gy, gs in ((300, 170, 1.0), (520, 130, 0.7)):
    arc([gx - 34 * gs, gy - 16 * gs, gx, gy + 16 * gs], 200, 340, INK, 6)
    arc([gx, gy - 16 * gs, gx + 34 * gs, gy + 16 * gs], 200, 340, INK, 6)

# ---------------------------------------------------------------- sea & sand
d.rectangle([0, 400 * S, W * S, 560 * S], fill=(20, 168, 200))
for i, wy in enumerate((438, 482, 524)):
    for wx in range(30 + (i % 2) * 90, 1024, 180):
        arc([wx, wy, wx + 92, wy + 30], 195, 345, (255, 255, 255, 210), 6)
# sailboat on the horizon, clear of the hero's waving arm
poly([(528, 462), (578, 462), (566, 484), (540, 484)], fill=CORAL, outline=INK, width=5)
poly([(553, 458), (553, 406), (584, 458)], fill=WHITE, outline=INK, width=5)
poly([(548, 458), (548, 418), (526, 458)], fill=SUNNY, outline=INK, width=5)

# sand with a wavy shoreline
shore = [(x, 548 + 20 * math.sin(x / 150)) for x in range(0, 1025, 32)]
poly(shore + [(1024, 1024), (0, 1024)], fill=(255, 224, 150))
line(shore, (255, 255, 255), 13)
for i in range(90):
    x = (i * 173) % 1000 + 12
    y = 600 + (i * 97) % 400
    circle(x, y, 4, fill=(240, 196, 110))

# ---------------------------------------------------------------- ice-cream cart (right)
# umbrella: shade covers the cart, pointedly not the snowman
line([(806, 300), (806, 620)], (140, 90, 60), 13)
for i in range(6):
    a0 = math.pi + i * math.pi / 6
    a1 = math.pi + (i + 1) * math.pi / 6
    pts = [(806, 318)]
    for k in range(9):
        a = a0 + (a1 - a0) * k / 8
        pts.append((806 + 215 * math.cos(a), 318 + 150 * math.sin(a)))
    poly(pts, fill=CORAL if i % 2 == 0 else WHITE, outline=INK, width=5)
circle(806, 292, 15, fill=SUNNY, outline=INK, width=5)

# cart body
rrect([618, 586, 958, 806], 26, fill=(255, 248, 235), outline=INK, width=8)
rrect([618, 586, 958, 656], 26, fill=TEAL, outline=INK, width=6)
d.rectangle([618 * S, 630 * S, 958 * S, 656 * S], fill=TEAL)
line([(618, 656), (958, 656)], INK, 6)
# tubs of ice cream on top
for tx, col, dark in ((676, (255, 150, 190), (214, 80, 130)),
                      (788, (170, 240, 205), (70, 175, 120)),
                      (898, (255, 230, 150), (220, 170, 60))):
    scoop(tx, 548, 52, col, dark)
    poly([(tx - 46, 586), (tx + 46, 586), (tx + 36, 632), (tx - 36, 632)],
         fill=(210, 235, 245), outline=INK, width=5)
# round sign with an ice-cream icon (no text)
circle(788, 724, 62, fill=WHITE, outline=INK, width=7)
cone(788, 724, 26, 48)
scoop(788, 700, 30, (255, 150, 190), (214, 80, 130))
# blank starburst tag on the cart corner: brand-new seller, no text needed
burst = []
for i in range(24):
    a = i * math.pi / 12
    r = 46 if i % 2 == 0 else 34
    burst.append((636 + r * math.cos(a), 640 + r * math.sin(a)))
poly(burst, fill=SUNNY, outline=INK, width=5)
cone(636, 646, 13, 26)
scoop(636, 632, 16, (255, 150, 190), (214, 80, 130))
# stripe + wheels + handle
for i in range(5):
    x = 640 + i * 64
    poly([(x, 806), (x + 32, 806), (x + 32, 772), (x, 772)], fill=CORAL)
circle(690, 838, 44, fill=(90, 60, 50), outline=INK, width=7)
circle(690, 838, 17, fill=(255, 248, 235), outline=INK, width=5)
circle(892, 838, 44, fill=(90, 60, 50), outline=INK, width=7)
circle(892, 838, 17, fill=(255, 248, 235), outline=INK, width=5)
line([(618, 700), (566, 742)], INK, 11)

# ---------------------------------------------------------------- puddle (under hero)
ellipse([66, 884, 640, 1002], fill=(150, 222, 246), outline=(90, 190, 225), width=6)
ellipse([120, 908, 560, 978], fill=(190, 238, 252))
for px, py, pr in ((180, 930, 26), (470, 950, 34), (330, 922, 18)):
    arc([px - pr, py - pr // 3, px + pr, py + pr // 3], 10, 170, WHITE, 6)
# trail of melt footprints arriving from the left
for fx, fy, fr in ((38, 852, 20), (86, 884, 24), (30, 918, 26)):
    ellipse([fx - fr, fy - fr // 2, fx + fr, fy + fr // 2], fill=(150, 222, 246),
            outline=(90, 190, 225), width=4)

# ---------------------------------------------------------------- snowman hero
hx = 352  # hero centre x
# stick legs are gone: bottom ball slumped wide and flat
ellipse([hx - 218, 656, hx + 218, 950], fill=SHADE, outline=INK, width=8)
ellipse([hx - 218, 640, hx + 196, 922], fill=WHITE)
arc([hx - 218, 656, hx + 218, 950], 300, 130, INK, 8)
# middle ball, sagging
ellipse([hx - 168, 452, hx + 168, 742], fill=SHADE, outline=INK, width=8)
ellipse([hx - 168, 436, hx + 146, 714], fill=WHITE)
arc([hx - 168, 452, hx + 168, 742], 300, 130, INK, 8)
# head, slightly squashed
ellipse([hx - 140, 196, hx + 140, 488], fill=SHADE, outline=INK, width=8)
ellipse([hx - 140, 180, hx + 118, 460], fill=WHITE)
arc([hx - 140, 196, hx + 140, 488], 300, 130, INK, 8)
# soft blue blush of shade on the sunny side + sparkles
ellipse([hx + 40, 250, hx + 128, 430], fill=(214, 244, 252, 120))
for sxp, syp in ((hx - 90, 300), (hx - 120, 560), (hx - 140, 780)):
    line([(sxp - 12, syp), (sxp + 12, syp)], WHITE, 6)
    line([(sxp, syp - 12), (sxp, syp + 12)], WHITE, 6)

# apron (first-day uniform), narrow enough to show his round snowy sides
poly([(hx - 78, 528), (hx + 78, 528), (hx + 104, 846), (hx - 104, 846)],
     fill=(255, 248, 235), outline=INK, width=7)
for i in range(4):
    x = hx - 88 + i * 52
    poly([(x, 846), (x + 26, 846), (x + 22, 790), (x - 4, 790)], fill=CORAL)
line([(hx - 78, 528), (hx - 132, 462)], CORAL, 12)   # apron straps
line([(hx + 78, 528), (hx + 132, 462)], CORAL, 12)
rrect([hx - 50, 664, hx + 50, 750], 14, fill=(255, 240, 210), outline=INK, width=6)
line([(hx - 50, 696), (hx + 50, 696)], INK, 5)
# spare cone poking out of the pocket
cone(hx + 18, 668, 20, 52)
scoop(hx + 18, 650, 24, (170, 240, 205), (70, 175, 120))
# coal buttons sliding down beside the apron
for bx, by in ((hx - 138, 580), (hx - 152, 668), (hx + 150, 612)):
    circle(bx, by, 15, fill=INK)
    circle(bx - 5, by - 5, 4, fill=WHITE)
# star name badge (no text), pinned crooked
bx, by = hx + 74, 566
star = []
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5 + 0.3
    r = 30 if i % 2 == 0 else 13
    star.append((bx + r * math.cos(a), by + r * math.sin(a)))
poly(star, fill=SUNNY, outline=INK, width=5)

# bow tie, drooping in the heat
poly([(hx, 478), (hx - 58, 448), (hx - 58, 508)], fill=CORAL, outline=INK, width=6)
poly([(hx, 478), (hx + 58, 458), (hx + 52, 518)], fill=CORAL, outline=INK, width=6)
circle(hx, 480, 16, fill=(214, 60, 70), outline=INK, width=5)

# employee cap: a striped dome with a brim that is itself starting to sag
cap = []
for i in range(25):
    a = math.pi + i * math.pi / 24
    cap.append((hx + 6 + 126 * math.cos(a), 258 + 92 * math.sin(a)))
poly(cap + [(hx + 132, 258), (hx - 120, 258)], fill=TEAL, outline=INK, width=6)
for fx in (-0.62, -0.2, 0.22, 0.64):
    top_y = 258 - 92 * math.sqrt(max(0.0, 1 - fx * fx)) + 8
    line([(hx + 6 + fx * 126, top_y), (hx + 6 + fx * 132, 254)],
         (255, 255, 255, 150), 13)
poly([(hx - 128, 250), (hx + 140, 250), (hx + 196, 282), (hx + 150, 300),
      (hx - 104, 282)], fill=(0, 140, 155), outline=INK, width=6)
circle(hx + 6, 164, 16, fill=CORAL, outline=INK, width=5)

# ---- face: cheerful and brave, eyes glancing up at the sun
for ex in (hx - 54, hx + 56):
    circle(ex, 326, 18, fill=INK)
    circle(ex + 7, 318, 6, fill=WHITE)
arc([hx - 88, 284, hx - 22, 328], 195, 335, INK, 9)   # raised, hopeful brows
arc([hx + 24, 280, hx + 90, 324], 205, 345, INK, 9)
circle(hx - 98, 396, 27, fill=(255, 150, 160, 170))   # cheeks
circle(hx + 102, 396, 27, fill=(255, 150, 160, 170))
# drooping carrot nose: a tapered cone wilting downward, drip on the tip
carrot_top = [(hx - 8 + 138 * t, 350 + 86 * t * t) for t in
              (0, 0.25, 0.5, 0.75, 1.0)]
carrot_bot = [(hx - 4 + 118 * t, 384 + 54 * t * t) for t in
              (1.0, 0.75, 0.5, 0.25, 0)]
poly(carrot_top + carrot_bot, fill=ORANGE, outline=INK, width=6)
for t in (0.3, 0.55, 0.8):
    nx = hx + 130 * t
    ny = 358 + 66 * t * t
    line([(nx, ny - 10), (nx + 6, ny + 13)], (200, 84, 10), 6)
drip(hx + 126, 436, 32, 10)
# open, brave, first-day grin (pretending everything is fine)
mouth = []
for i in range(25):
    a = i * math.pi / 24
    mouth.append((hx - 4 + 68 * math.cos(a), 408 + 46 * math.sin(a)))
poly(mouth, fill=(140, 50, 60), outline=INK, width=6)
rrect([hx - 62, 402, hx + 54, 428], 9, fill=WHITE, outline=INK, width=4)
line([(hx - 24, 404), (hx - 24, 426)], INK, 4)
line([(hx + 14, 404), (hx + 14, 426)], INK, 4)
ellipse([hx - 34, 430, hx + 28, 456], fill=(255, 130, 145))

# ---- arms: twig arms with finger twigs
# left arm waving eagerly at customers
line([(hx - 150, 540), (hx - 252, 448), (hx - 234, 322)], (120, 76, 44), 17)
line([(hx - 234, 322), (hx - 284, 278)], (120, 76, 44), 10)
line([(hx - 234, 322), (hx - 230, 262)], (120, 76, 44), 10)
line([(hx - 234, 322), (hx - 186, 282)], (120, 76, 44), 10)
for tx, ty, dx, dy in ((hx - 312, 252, -22, -14), (hx - 272, 216, -8, -26),
                       (hx - 214, 232, 12, -24)):
    line([(tx, ty), (tx + dx, ty + dy)], (255, 255, 255, 230), 8)
# right arm proudly offering a big melting cone to the viewer
line([(hx + 150, 548), (hx + 262, 500)], (120, 76, 44), 17)
line([(hx + 262, 500), (hx + 306, 462)], (120, 76, 44), 10)
line([(hx + 262, 500), (hx + 318, 502)], (120, 76, 44), 10)
cone(hx + 292, 452, 52, 128)
scoop(hx + 292, 404, 66, (255, 150, 190), (214, 80, 130))
scoop(hx + 292, 336, 46, (255, 248, 235), (220, 190, 140))
circle(hx + 292, 282, 15, fill=(230, 50, 70), outline=INK, width=5)
line([(hx + 292, 268), (hx + 308, 244)], (90, 140, 60), 6)
drip(hx + 238, 452, 52, 13, fill=(255, 190, 215))
drip(hx + 346, 448, 38, 11, fill=(255, 190, 215))

# melt drips off the hero himself + flying sweat
drip(hx - 150, 596, 64, 17)
drip(hx + 158, 640, 78, 18)
drip(hx - 202, 756, 72, 19)
drip(hx + 206, 800, 84, 20)
# melt blobs where his base slumps into the puddle
for mx, mr in ((hx - 168, 34), (hx - 84, 42), (hx + 96, 40), (hx + 176, 30)):
    ellipse([mx - mr, 900 - mr // 2, mx + mr, 900 + mr // 2], fill=WHITE)
    arc([mx - mr, 900 - mr // 2, mx + mr, 900 + mr // 2], 15, 165, INK, 5)
circle(hx - 196, 952, 16, fill=INK)          # a coal button lost to the puddle
circle(hx - 201, 947, 5, fill=WHITE)
sweat(hx - 190, 340, 17, flip=-1)
sweat(hx + 200, 352, 16, flip=1)
sweat(hx - 214, 470, 14, flip=-1)

# ---------------------------------------------------------------- foreground pals
# crab customer, bottom right, already enjoying a tiny cone
cx, cy = 852, 946
ellipse([cx - 62, cy - 38, cx + 62, cy + 40], fill=(255, 110, 90), outline=INK, width=6)
for ex in (cx - 22, cx + 22):
    line([(ex, cy - 34), (ex, cy - 62)], INK, 7)
    circle(ex, cy - 70, 15, fill=WHITE, outline=INK, width=5)
    circle(ex, cy - 70, 6, fill=INK)
arc([cx - 26, cy - 12, cx + 26, cy + 26], 15, 165, INK, 6)
circle(cx - 84, cy - 18, 26, fill=(255, 110, 90), outline=INK, width=6)
circle(cx + 84, cy - 26, 26, fill=(255, 110, 90), outline=INK, width=6)
cone(cx + 84, cy - 68, 17, 38)
scoop(cx + 84, cy - 80, 21, (170, 240, 205), (70, 175, 120))
for lx in (-52, -30, 30, 52):
    line([(cx + lx, cy + 32), (cx + lx * 1.5, cy + 58)], INK, 8)
# bucket + spade, bottom left
poly([(96, 936), (176, 936), (164, 1006), (108, 1006)], fill=CORAL, outline=INK, width=6)
arc([100, 902, 172, 956], 180, 360, INK, 6)
ellipse([96, 922, 176, 950], fill=(255, 220, 160), outline=INK, width=5)
# starfish + shells on the sand
stx, sty = 700, 962
star = []
for i in range(10):
    a = -math.pi / 2 + i * math.pi / 5
    r = 38 if i % 2 == 0 else 17
    star.append((stx + r * math.cos(a), sty + r * math.sin(a)))
poly(star, fill=(255, 170, 80), outline=INK, width=5)
circle(stx, sty, 6, fill=(214, 120, 40))
for shx, shy in ((560, 982),):
    ellipse([shx - 26, shy - 16, shx + 26, shy + 16], fill=(255, 205, 215),
            outline=INK, width=5)
    arc([shx - 16, shy - 10, shx + 16, shy + 10], 180, 360, (240, 150, 165), 5)

img = img.resize((W, H), Image.LANCZOS)
img.save("entry.png")
print("wrote entry.png", img.size)
