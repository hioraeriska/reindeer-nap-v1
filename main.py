import os
import math
import random
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
rng = random.Random(20261220)
img = Image.new("RGB", (W, W), (16, 24, 64))
d = ImageDraw.Draw(img, "RGBA")


def X(v):
    return v * S


def box(a, b, c, e):
    return [X(a), X(b), X(c), X(e)]


def ell(a, b, c, e, fill, outline=None, width=1):
    d.ellipse(box(a, b, c, e), fill=fill, outline=outline, width=max(1, int(width * S)))


def poly(pts, fill, outline=None, width=1):
    p = [(X(x), X(y)) for x, y in pts]
    d.polygon(p, fill=fill)
    if outline:
        d.line(p + [p[0]], fill=outline, width=max(1, int(width * S)), joint="curve")


def line(pts, fill, width=4):
    p = [(X(x), X(y)) for x, y in pts]
    d.line(p, fill=fill, width=max(1, int(width * S)), joint="curve")
    r = width * S / 2
    for x, y in p:
        d.ellipse([x - r, y - r, x + r, y + r], fill=fill)


def arc(a, b, c, e, start, end, fill, width=4):
    d.arc(box(a, b, c, e), start, end, fill=fill, width=max(1, int(width * S)))


def glow(cx, cy, r, color, alpha=90):
    layer = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    for i in range(18, 0, -1):
        rr = r * S * i / 18
        ld.ellipse([cx * S - rr, cy * S - rr, cx * S + rr, cy * S + rr],
                   fill=color + (int(alpha * (1 - i / 19)),))
    return Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")


# ---- sky gradient ----
top = (10, 18, 58)
mid = (28, 52, 104)
low = (86, 92, 140)
for y in range(1024):
    t = y / 1023
    if t < 0.55:
        k = t / 0.55
        col = tuple(int(top[i] + (mid[i] - top[i]) * k) for i in range(3))
    else:
        k = (t - 0.55) / 0.45
        col = tuple(int(mid[i] + (low[i] - mid[i]) * k) for i in range(3))
    d.rectangle([0, y * S, W, (y + 1) * S], fill=col)

for _ in range(260):
    x, y = rng.uniform(0, 1024), rng.uniform(0, 560)
    r = rng.uniform(0.8, 2.6)
    a = rng.randint(90, 255)
    ell(x - r, y - r, x + r, y + r, (255, 246, 210, a))

img = glow(852, 138, 190, (255, 214, 130), 70)
d = ImageDraw.Draw(img, "RGBA")
ell(772, 58, 932, 218, (255, 232, 170))
ell(742, 44, 890, 196, (38, 58, 112, 235))
for cx, cy, r in [(884, 104, 11), (896, 152, 8)]:
    ell(cx - r, cy - r, cx + r, cy + r, (238, 204, 140, 110))


def pine(x, base, h, col):
    w = h * 0.34
    poly([(x, base - h), (x - w * 0.55, base - h * 0.55), (x + w * 0.55, base - h * 0.55)], col)
    poly([(x, base - h * 0.78), (x - w * 0.75, base - h * 0.28), (x + w * 0.75, base - h * 0.28)], col)
    poly([(x, base - h * 0.52), (x - w, base), (x + w, base)], col)
    d.rectangle(box(x - 5, base - 8, x + 5, base + 22), fill=(52, 34, 28))


for x, h in [(28, 300), (92, 380), (160, 270), (958, 340), (1010, 260), (700, 210), (250, 190)]:
    pine(x, 640, h, (14, 44, 58))
for x, h in [(58, 240), (130, 300), (985, 290)]:
    pine(x, 660, h, (10, 36, 50))

# ---- snow ground ----
poly([(0, 618), (220, 588), (480, 612), (760, 586), (1024, 620), (1024, 1024), (0, 1024)],
     (226, 236, 250))
poly([(0, 700), (300, 662), (650, 696), (1024, 668), (1024, 1024), (0, 1024)], (240, 246, 255))
for cx, cy, rx, ry, a in [(300, 860, 330, 70, 70), (760, 800, 260, 54, 60), (520, 960, 420, 66, 55)]:
    ell(cx - rx, cy - ry, cx + rx, cy + ry, (168, 192, 230, a))
img = glow(500, 700, 430, (255, 190, 110), 42)
d = ImageDraw.Draw(img, "RGBA")

# decorated pine, left edge
pine(66, 760, 470, (16, 74, 62))
for i in range(26):
    t = i / 25
    x = 66 + math.sin(t * 9.0) * (18 + 62 * t)
    y = 330 + t * 400
    col = [(255, 84, 84), (255, 205, 80), (110, 220, 255), (140, 255, 170)][i % 4]
    ell(x - 7, y - 7, x + 7, y + 7, col + (255,))
    ell(x - 2.5, y - 3, x + 1, y, (255, 255, 255, 220))

# ---- sleigh, right background ----
# runners
line([(612, 742), (700, 768), (880, 768), (962, 724)], (212, 160, 64), 13)
line([(628, 716), (716, 738), (872, 738), (946, 700)], (240, 190, 84), 9)
line([(690, 700), (682, 752)], (160, 110, 44), 12)
line([(872, 696), (884, 752)], (160, 110, 44), 12)
# body
poly([(618, 612), (700, 566), (902, 560), (958, 600), (930, 700), (860, 730),
      (680, 730), (622, 686)], (176, 30, 42))
poly([(618, 612), (700, 566), (902, 560), (958, 600), (946, 632), (660, 644), (622, 686)],
     (214, 48, 58))
line([(640, 676), (760, 700), (910, 684)], (255, 196, 84), 10)
for cx in (700, 790, 880):
    ell(cx - 17, 640, cx + 17, 674, (255, 205, 90))
    ell(cx - 7, 650, cx + 7, 664, (176, 30, 42))
# curl at front
arc(576, 540, 690, 660, 90, 330, (240, 190, 84), 15)
ell(618, 556, 652, 590, (255, 214, 110))

# gift sack + gifts in sleigh
ell(700, 448, 902, 626, (122, 66, 38))
ell(724, 466, 884, 610, (150, 88, 50))
poly([(760, 470), (820, 420), (862, 476), (812, 510), (772, 508)], (104, 54, 32))
for gx, gy, gw, gh, col, rib in [
        (648, 500, 92, 80, (36, 150, 110), (255, 220, 120)),
        (850, 486, 96, 88, (64, 110, 210), (255, 120, 140)),
        (756, 452, 84, 72, (238, 170, 44), (190, 40, 60))]:
    d.rounded_rectangle(box(gx, gy, gx + gw, gy + gh), radius=X(10), fill=col)
    d.rectangle(box(gx + gw / 2 - 7, gy, gx + gw / 2 + 7, gy + gh), fill=rib)
    d.rectangle(box(gx, gy + gh / 2 - 7, gx + gw, gy + gh / 2 + 7), fill=rib)
    ell(gx + gw / 2 - 26, gy - 22, gx + gw / 2 - 2, gy + 4, rib)
    ell(gx + gw / 2 + 2, gy - 22, gx + gw / 2 + 26, gy + 4, rib)

# lantern on sleigh
line([(946, 560), (946, 512)], (90, 60, 30), 8)
img = glow(946, 486, 110, (255, 190, 90), 95)
d = ImageDraw.Draw(img, "RGBA")
d.rounded_rectangle(box(922, 452, 970, 522), radius=X(12), fill=(70, 44, 26))
d.rounded_rectangle(box(930, 462, 962, 512), radius=X(9), fill=(255, 214, 120))
ell(938, 474, 954, 502, (255, 160, 60))

# ---- Santa beside sleigh, exasperated ----
# legs + boots
line([(838, 700), (830, 782)], (178, 32, 44), 34)
line([(884, 700), (908, 776)], (178, 32, 44), 34)
poly([(796, 776), (856, 776), (862, 806), (792, 806)], (40, 30, 34))
poly([(884, 770), (946, 756), (958, 786), (892, 800)], (40, 30, 34))
# tapping foot motion
for i in range(3):
    arc(884 - i * 14, 724 - i * 10, 980 + i * 14, 812 + i * 8, 300, 352, (120, 150, 200, 200), 5)
# coat belly
ell(772, 520, 934, 736, (204, 38, 50))
ell(796, 540, 912, 716, (222, 56, 64))
d.rectangle(box(838, 540, 868, 720), fill=(250, 246, 238))
d.rectangle(box(780, 646, 926, 684), fill=(52, 36, 34))
d.rounded_rectangle(box(832, 642, 876, 688), radius=X(8), outline=(255, 205, 90), width=X(9))
# (alarm arm is drawn in the foreground layer below)
# other arm: hand on hip
line([(916, 574), (972, 630), (922, 678)], (204, 38, 50), 36)
ell(900, 656, 946, 702, (250, 246, 238))
# head, beard, hat (bare-headed tuft: his hat is on the reindeer)
ell(798, 398, 908, 516, (248, 196, 158))
ell(786, 452, 920, 596, (250, 248, 244))
ell(812, 438, 894, 540, (250, 248, 244))
ell(824, 452, 848, 476, (248, 196, 158))
ell(858, 452, 882, 476, (248, 196, 158))
ell(830, 460, 842, 472, (40, 34, 44))
ell(864, 460, 876, 472, (40, 34, 44))
line([(822, 446), (848, 440)], (250, 248, 244), 9)
line([(858, 440), (884, 446)], (250, 248, 244), 9)
ell(842, 470, 866, 494, (238, 140, 120))
ell(810, 482, 840, 506, (244, 150, 140, 160))
ell(868, 482, 898, 506, (244, 150, 140, 160))
arc(832, 492, 878, 530, 200, 340, (150, 80, 80), 6)
for cx, cy in [(820, 398), (852, 384), (884, 398)]:
    ell(cx - 24, cy - 20, cx + 24, cy + 20, (250, 248, 244))

# awake teammate reindeer head peeking over the sleigh gifts
ell(676, 392, 764, 486, (146, 96, 60))
ell(694, 440, 746, 492, (238, 214, 182))
ell(692, 422, 712, 444, (30, 26, 34))
ell(728, 422, 748, 444, (30, 26, 34))
ell(697, 427, 705, 435, (255, 255, 255))
ell(733, 427, 741, 435, (255, 255, 255))
line([(700, 400), (674, 344), (646, 332)], (120, 82, 50), 10)
line([(688, 366), (656, 364)], (120, 82, 50), 8)
line([(742, 400), (768, 344), (796, 332)], (120, 82, 50), 10)
line([(754, 366), (786, 364)], (120, 82, 50), 8)
ell(706, 462, 736, 486, (214, 48, 58))

# ---- HERO reindeer sprawled asleep, foreground ----
# shadow / snow bed
ell(96, 792, 760, 936, (150, 178, 222, 150))
ell(130, 806, 720, 918, (196, 216, 244, 170))
# gift sack pillow under head
ell(104, 690, 430, 900, (150, 82, 46))
ell(132, 712, 404, 878, (176, 104, 60))
poly([(150, 724), (226, 656), (292, 724), (226, 762)], (128, 66, 38))
line([(150, 760), (300, 742)], (255, 205, 90), 10)
# tail
ell(676, 640, 748, 716, (238, 222, 198))
# far legs sprawled
line([(560, 800), (700, 852), (792, 838)], (128, 82, 52), 44)
poly([(776, 812), (836, 824), (832, 862), (772, 858)], (62, 44, 40))
line([(430, 828), (520, 896), (612, 900)], (128, 82, 52), 44)
poly([(596, 876), (656, 884), (650, 922), (592, 916)], (62, 44, 40))
# body: big rounded mass lying on side
ell(250, 560, 740, 880, (146, 96, 60))
ell(282, 584, 712, 852, (166, 112, 72))
ell(330, 650, 660, 866, (196, 144, 96))
# cream belly
ell(360, 690, 648, 868, (244, 226, 196))
ell(392, 712, 616, 850, (250, 238, 214))
# fur strokes on back
for _ in range(90):
    x = rng.uniform(300, 690)
    y = rng.uniform(586, 700)
    if ((x - 495) / 245) ** 2 + ((y - 720) / 160) ** 2 < 1:
        line([(x, y), (x + rng.uniform(14, 34), y + rng.uniform(4, 14))],
             (126, 80, 48, 70), 4)
# near front leg draped over belly, hoof up
line([(392, 760), (300, 836), (214, 850)], (156, 104, 66), 48)
poly([(176, 824), (232, 820), (240, 864), (182, 872)], (62, 44, 40))
# hind leg kicked up in sleep
line([(620, 720), (716, 640), (760, 548)], (156, 104, 66), 48)
poly([(736, 512), (792, 528), (778, 574), (724, 556)], (62, 44, 40))
ell(706, 606, 762, 662, (238, 222, 198))

# harness half on: collar askew + chest strap + loose dangling strap with bells
line([(330, 606), (430, 760), (560, 826)], (196, 36, 48), 30)
line([(330, 606), (430, 760), (560, 826)], (226, 62, 72), 18)
line([(560, 610), (520, 760), (420, 848)], (196, 36, 48), 26)
for cx, cy in [(372, 676), (430, 752), (500, 806), (538, 682), (492, 782)]:
    ell(cx - 17, cy - 17, cx + 17, cy + 17, (255, 205, 90))
    ell(cx - 6, cy - 8, cx + 2, cy, (255, 244, 200))
# unbuckled strap trailing into snow
line([(560, 826), (650, 884), (748, 884), (820, 852)], (196, 36, 48), 22)
d.rounded_rectangle(box(806, 828, 856, 874), radius=X(8), outline=(255, 205, 90), width=X(10))
for cx, cy in [(664, 890), (724, 892), (778, 876)]:
    ell(cx - 15, cy - 15, cx + 15, cy + 15, (255, 205, 90))
# loose reins from collar toward sleigh, sagging
line([(348, 618), (500, 560), (640, 612)], (120, 70, 40), 9)
line([(348, 640), (510, 596), (636, 640)], (120, 70, 40), 9)

# neck + huge head resting on sack
ell(220, 540, 460, 790, (156, 104, 66))
ell(120, 470, 440, 790, (166, 112, 72))
ell(150, 500, 412, 762, (182, 128, 84))
# muzzle
ell(118, 620, 330, 790, (244, 226, 196))
ell(140, 644, 306, 772, (250, 238, 214))
# drooping ears, angled ovals
poly([(330, 470), (420, 442), (462, 486), (430, 548), (356, 566), (322, 522)], (146, 96, 60))
poly([(352, 488), (412, 470), (436, 498), (414, 534), (366, 544), (346, 518)], (238, 178, 160))
poly([(176, 478), (96, 430), (52, 470), (70, 540), (140, 568), (182, 528)], (146, 96, 60))
poly([(158, 492), (104, 462), (82, 488), (94, 532), (138, 546), (164, 520)], (238, 178, 160))
# antlers, big, with tangled string lights
for pts in [[(250, 492), (214, 382), (150, 300), (96, 262)],
            [(206, 398), (140, 380), (96, 330)],
            [(176, 338), (168, 262), (196, 208)],
            [(330, 486), (372, 372), (448, 292), (516, 262)],
            [(392, 362), (466, 350), (516, 304)],
            [(424, 316), (440, 238), (414, 182)]]:
    line(pts, (110, 74, 46), 17)
    line(pts, (138, 98, 62), 9)
lights = [(214, 382), (176, 338), (140, 380), (372, 372), (424, 316), (466, 350),
          (250, 430), (340, 428), (448, 292), (150, 300)]
for i, (x, y) in enumerate(lights):
    col = [(255, 84, 84), (255, 205, 80), (110, 220, 255), (140, 255, 170)][i % 4]
    ell(x - 12, y - 12, x + 12, y + 12, col + (255,))
    ell(x - 4, y - 5, x + 1, y, (255, 255, 255, 230))
line([(214, 382), (250, 430), (340, 428), (372, 372)], (40, 70, 60), 5)
# Santa hat slipped over one antler, tip flopping down
poly([(322, 486), (380, 404), (458, 372), (500, 416), (452, 452), (392, 536), (348, 540)],
     (204, 38, 50))
poly([(348, 486), (392, 536), (452, 452), (420, 428), (368, 500)], (178, 30, 44))
line([(322, 486), (348, 540), (392, 536)], (250, 246, 238), 30)
ell(476, 392, 528, 444, (250, 246, 238))
# closed happy eyes (crescents), brows, cheeks
arc(176, 566, 262, 640, 15, 165, (52, 36, 30), 11)
arc(292, 556, 378, 630, 15, 165, (52, 36, 30), 11)
line([(190, 560), (244, 548)], (110, 74, 46), 9)
line([(306, 550), (360, 540)], (110, 74, 46), 9)
ell(150, 650, 216, 700, (244, 150, 140, 150))
ell(330, 640, 396, 690, (244, 150, 140, 150))
# glowing red nose, dimmed in sleep
img = glow(196, 706, 96, (255, 70, 70), 66)
d = ImageDraw.Draw(img, "RGBA")
ell(148, 662, 248, 750, (214, 40, 52))
ell(166, 676, 214, 716, (244, 92, 100))
ell(176, 682, 198, 702, (255, 220, 220))
# open snoring mouth + tongue lolling
ell(238, 716, 330, 796, (110, 48, 48))
poly([(268, 772), (322, 780), (330, 846), (282, 858), (262, 812)], (244, 130, 150))
line([(296, 792), (300, 838)], (214, 96, 120), 6)
# snore bubbles rising
for cx, cy, r in [(330, 690, 16), (376, 632, 24), (434, 560, 34), (504, 476, 46)]:
    ell(cx - r, cy - r, cx + r, cy + r, (210, 235, 255, 90), outline=(235, 248, 255, 220), width=5)
    ell(cx - r * 0.45, cy - r * 0.5, cx - r * 0.1, cy - r * 0.15, (255, 255, 255, 200))

# foreground props: tipped coffee cup, half carrot, cookie plate
poly([(92, 892), (172, 880), (186, 948), (108, 960)], (250, 248, 244))
poly([(96, 912), (178, 900), (182, 926), (102, 938)], (204, 38, 50))
ell(88, 884, 178, 908, (120, 74, 44))
arc(168, 892, 224, 946, 300, 80, (250, 248, 244), 12)
ell(196, 936, 300, 968, (120, 74, 44, 200))
poly([(838, 904), (952, 882), (962, 900), (852, 934), (838, 922)], (244, 140, 52))
line([(880, 900), (884, 922)], (214, 110, 40), 6)
line([(916, 892), (920, 912)], (214, 110, 40), 6)
line([(946, 896), (986, 862)], (70, 170, 90), 10)
line([(946, 896), (996, 892)], (70, 170, 90), 10)
ell(420, 920, 560, 972, (210, 224, 244))
for cx, cy in [(462, 940), (504, 934), (528, 950)]:
    ell(cx - 22, cy - 15, cx + 22, cy + 15, (196, 140, 84))
    for dx, dy in [(-8, -4), (6, 2), (0, 7)]:
        ell(cx + dx - 3, cy + dy - 3, cx + dx + 3, cy + dy + 3, (110, 66, 38))

# sleigh side panel + runner peeking past the sleeper, so the waiting sleigh reads
poly([(648, 600), (770, 584), (806, 624), (788, 700), (690, 712), (650, 662)], (190, 36, 50))
line([(656, 648), (726, 668), (796, 648)], (255, 196, 84), 9)
ell(706, 618, 740, 652, (255, 205, 90))
ell(716, 628, 730, 642, (190, 36, 50))
arc(600, 540, 700, 648, 80, 320, (240, 190, 84), 14)
line([(640, 742), (760, 762), (900, 758)], (212, 160, 64), 12)

# Santa's ringing alarm clock held high over the sleeper (foreground layer)
line([(806, 560), (712, 492), (648, 478)], (204, 38, 50), 38)
ell(622, 452, 672, 502, (250, 246, 238))
for i in range(3):
    arc(540 - i * 18, 398 - i * 16, 686 + i * 18, 544 + i * 16, 140, 220, (255, 190, 80, 230), 7)
    arc(540 - i * 18, 398 - i * 16, 686 + i * 18, 544 + i * 16, 320, 40, (255, 190, 80, 230), 7)
ell(566, 434, 660, 528, (250, 248, 240), outline=(210, 60, 70), width=11)
line([(613, 481), (613, 452)], (50, 44, 54), 8)
line([(613, 481), (638, 494)], (50, 44, 54), 8)
ell(604, 472, 622, 490, (210, 60, 70))
ell(556, 406, 596, 444, (255, 205, 90))
ell(632, 406, 672, 444, (255, 205, 90))
line([(584, 528), (572, 552)], (120, 80, 40), 9)
line([(642, 528), (654, 552)], (120, 80, 40), 9)

# falling snow
for _ in range(340):
    x, y = rng.uniform(0, 1024), rng.uniform(0, 1024)
    r = rng.uniform(1.2, 4.2)
    ell(x - r, y - r, x + r, y + r, (255, 255, 255, rng.randint(90, 220)))

img = img.resize((1024, 1024), Image.LANCZOS)
img = img.filter(ImageFilter.UnsharpMask(radius=2, percent=68, threshold=2))
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
img.save(os.path.join(out_dir, "entry.png"), "JPEG", quality=90, optimize=True)
print("wrote entry.png 1024x1024")
