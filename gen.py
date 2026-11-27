#!/usr/bin/env python3
"""news-26 b150 — layout V146 'banded broadsheet'. Renders entry.png 1024x1024.
Thursday 26 November 2026. 50 stories (3 hero + 10 cards + 37 ALSO), 10 regions.
All text in English. Drawn fresh with PIL; asserts check geometry before saving."""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (22, 22, 22)
NAVY = (20, 38, 74)
NAVY2 = (34, 58, 110)
RED = (179, 39, 30)
TEAL = (14, 107, 107)
GOLD = (176, 134, 22)
SKY = (178, 214, 235)
SKY2 = (122, 178, 210)
SEA = (16, 52, 84)
SEAC = (214, 232, 238)
LAND = (198, 184, 148)
GREEN = (27, 94, 32)
GREY = (90, 88, 82)
WHITE = (255, 255, 255)
ORANGE = (232, 120, 24)

FD = "/usr/share/fonts/truetype/dejavu"
def F(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

FB30 = F("DejaVuSans-Bold.ttf", 30)
FB26 = F("DejaVuSans-Bold.ttf", 26)
FB20 = F("DejaVuSans-Bold.ttf", 20)
FB19 = F("DejaVuSans-Bold.ttf", 19)
FB14 = F("DejaVuSans-Bold.ttf", 14)
FB12 = F("DejaVuSans-Bold.ttf", 12)
FB11 = F("DejaVuSans-Bold.ttf", 11)
FB10 = F("DejaVuSans-Bold.ttf", 10)
FB9 = F("DejaVuSans-Bold.ttf", 9)
FB8 = F("DejaVuSans-Bold.ttf", 8)
FR13 = F("DejaVuSans.ttf", 13)
FR12 = F("DejaVuSans.ttf", 12)
FR11 = F("DejaVuSans.ttf", 11)
FR10 = F("DejaVuSans.ttf", 10)
FR9 = F("DejaVuSans.ttf", 9)
FR8 = F("DejaVuSans.ttf", 8)
FI11 = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf", 11)
FI10 = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf", 10)
FB44 = F("DejaVuSans-Bold.ttf", 44)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- registries for asserts ----
TEXTS = []   # dicts: bbox, parent, label_of, s
ARTS = []    # dicts: name, bbox, kind ('scene' | 'container')
PANELS = []  # (name, box)
PINS = []    # dicts: n, cx, cy, r, true_xy or None

def reg_panel(name, box):
    PANELS.append((name, box))

def reg_art(name, box, kind="scene"):
    ARTS.append({"name": name, "box": box, "kind": kind})

def inter(a, b):
    x0 = max(a[0], b[0]); y0 = max(a[1], b[1])
    x1 = min(a[2], b[2]); y1 = min(a[3], b[3])
    return x1 > x0 and y1 > y0

def txt(xy, s, font, fill, parent, label_of=None, anchor="la"):
    bb = d.textbbox(xy, s, font=font, anchor=anchor)
    d.text(xy, s, font=font, fill=fill, anchor=anchor)
    TEXTS.append({"s": s, "box": bb, "parent": parent, "label_of": label_of})
    return bb

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(x, y, s, font, fill, maxw, parent, lh=None, label_of=None):
    if lh is None:
        lh = font.size + 4
    lines = wrap(s, font, maxw)
    for ln in lines:
        txt((x, y), ln, font, fill, parent, label_of=label_of)
        y += lh
    return y, lines

def badge(x, y, s, font, fg, bg, parent, pad=4):
    w_ = d.textlength(s, font=font) + pad * 2
    h_ = font.size + pad * 2
    d.rounded_rectangle([x, y, x + w_, y + h_], radius=3, fill=bg)
    reg_art("badge:" + s, (x, y, x + w_, y + h_), kind="container")
    txt((x + pad, y + pad), s, font, fg, parent, label_of="badge:" + s)
    return (x, y, x + w_, y + h_)

# ================= MASTHEAD =================
reg_panel("masthead", (0, 0, 1024, 64))
d.rectangle([0, 0, 1024, 64], fill=NAVY)
txt((14, 8), "THE WORLD IN ONE PAGE", FB30, WHITE, (0, 0, 1024, 64))
txt((1010, 10), "THURSDAY 26 NOVEMBER 2026", FB14, (255, 214, 90), (0, 0, 1024, 64), anchor="ra")
txt((1010, 34), "50 STORIES  ·  10 REGIONS  ·  $100 TOP-50", FB10, WHITE, (0, 0, 1024, 64), anchor="ra")

# ================= HERO 1 (full-width band) =================
H1 = (12, 72, 1012, 252)
reg_panel("hero1", H1)
d.rectangle(H1, fill=WHITE, outline=NAVY, width=2)
txt((24, 80), "HERO 1 — UNITED STATES  [C]", FB10, RED, H1)
txt((24, 100), "MACY'S 100TH PARADE POSTPONED", FB26, NAVY, H1)
para(24, 134, "Thanksgiving's most famous parade is delayed for the first time ever "
     "by weather. A huge East Coast storm brings gusts of 60 mph and a 10:00 wind "
     "warning for New York City. The 100th parade moves to Saturday 28 Nov, 08:30 ET; "
     "Philadelphia's parade is cancelled too.", FR12, INK, 590, H1, lh=17)
para(24, 196, "WHY IT MATTERS: America's most iconic holiday ritual paused in its "
     "centenary year — the storm, not the calendar, set Thanksgiving's schedule.",
     FI11, NAVY, 590, H1, lh=15)
badge(24, 228, "100TH  ·  60 MPH GUSTS", FB10, WHITE, RED, H1)
# hero1 art zone: sky, balloons, skyline (right side, no text except its own label)
AX1 = (632, 80, 1004, 244)
d.rectangle(AX1, fill=SKY)
d.rectangle([AX1[0], AX1[1], AX1[2], AX1[1] + 56], fill=SKY2)
reg_art("h1-sky", AX1, kind="scene")
txt((644, 84), "100TH", FB44, NAVY, AX1, label_of="h1-sky")
# clouds
for (cx, cy, cw) in [(700, 148, 90), (850, 130, 110), (950, 166, 80)]:
    d.ellipse([cx, cy, cx + cw, cy + 22], fill=WHITE)
    reg_art("h1-cloud", (cx, cy, cx + cw, cy + 22), kind="scene")
# balloons: (cx, cy, rx, ry, colour)
for (cx, cy, rx, ry, col) in [(700, 188, 26, 34, RED), (800, 198, 30, 38, GOLD),
                               (905, 184, 24, 32, TEAL), (965, 208, 20, 26, NAVY2)]:
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col, outline=INK, width=1)
    d.rectangle([cx - 8, cy + ry, cx + 8, cy + ry + 10], outline=INK)
    d.line([cx - 12, cy + ry - 6, cx - 8, cy + ry], fill=INK)
    d.line([cx + 12, cy + ry - 6, cx + 8, cy + ry], fill=INK)
    reg_art("h1-balloon", (cx - rx, cy - ry, cx + rx, cy + ry + 10), kind="scene")
# skyline silhouette along bottom of art zone
for (sx, sw, sh) in [(632, 40, 26), (676, 30, 40), (710, 46, 30), (760, 34, 48),
                     (798, 40, 24), (842, 30, 36), (876, 44, 28), (924, 36, 44),
                     (964, 40, 30)]:
    d.rectangle([sx, 244 - sh, sx + sw, 244], fill=NAVY)
    reg_art("h1-skyline", (sx, 244 - sh, sx + sw, 244), kind="scene")

# ================= HERO 2 + HERO 3 (side by side) =================
H2 = (12, 260, 506, 448)
H3 = (518, 260, 1012, 448)
reg_panel("hero2", H2)
reg_panel("hero3", H3)
d.rectangle(H2, fill=WHITE, outline=NAVY, width=2)
d.rectangle(H3, fill=WHITE, outline=NAVY, width=2)

txt((24, 268), "HERO 2 — STRAIT OF HORMUZ  [CL]", FB10, RED, H2)
para(24, 288, "IRGC CLAIMS 2 TANKERS HIT BY MINES", FB19, NAVY, 272, H2, lh=23)
para(24, 338, "IRGC says two tankers exploded after hitting sea mines north of "
     "Khasab — one a supertanker with over 2 million barrels. Unverified; "
     "UKMTO confirms a blast 50 nm west of Dubai.",
     FR10, INK, 272, H2, lh=13)
para(24, 392, "WHY IT MATTERS: Unproven, yet it moved oil — the Iran war now "
     "shadows the world's top crude chokepoint.",
     FI10, NAVY, 272, H2, lh=13)
badge(24, 420, "2M BARRELS  ·  BRENT $93.8", FB10, WHITE, RED, H2)
# hero2 art: sea + tanker + flames + mines (right side)
AX2 = (312, 268, 498, 440)
d.rectangle(AX2, fill=SEA)
reg_art("h2-sea", AX2, kind="scene")
for wy in (324, 354, 386):
    d.arc([320, wy, 490, wy + 26], 0, 180, fill=(120, 180, 210), width=2)
    reg_art("h2-wave", (320, wy, 490, wy + 26), kind="scene")
d.polygon([(330, 380), (480, 380), (470, 404), (340, 404)], fill=(10, 10, 10))
d.rectangle([352, 356, 430, 380], fill=(30, 30, 30))
d.rectangle([440, 366, 458, 380], fill=(30, 30, 30))
reg_art("h2-tanker", (330, 356, 480, 404), kind="scene")
for (fx, fy, fs) in [(370, 352, 16), (396, 348, 20), (420, 354, 14)]:
    d.polygon([(fx - fs, fy), (fx, fy - fs), (fx + fs, fy)], fill=ORANGE)
    reg_art("h2-flame", (fx - fs, fy - fs, fx + fs, fy), kind="scene")
for (mx, my) in [(330, 296), (470, 292)]:
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(40, 40, 40), outline=WHITE)
    for ang in range(0, 360, 45):
        import math
        dx = int(10 * math.cos(math.radians(ang))); dy = int(10 * math.sin(math.radians(ang)))
        d.line([mx, my, mx + dx, my + dy], fill=(40, 40, 40), width=2)
    reg_art("h2-mine", (mx - 10, my - 10, mx + 10, my + 10), kind="scene")

txt((530, 268), "HERO 3 — GLOBAL MARKETS  [C]", FB10, RED, H3)
para(530, 288, "TARIFFS: MARKETS REBOUND", FB19, NAVY, 288, H3, lh=23)
para(530, 338, "Global stocks bounce as traders judge Trump's tariff salvo — "
     "14 partners, China at 20% — less bad than feared: no stacking on July's "
     "tariffs. STOXX +1.6%, MSCI +0.4%. Nvidia -3.91% to $149.30; gold $3,572.",
     FR10, INK, 288, H3, lh=13)
para(530, 392, "WHY IT MATTERS: Relief, not euphoria — the market calls the "
     "trade shock manageable, for now.",
     FI10, NAVY, 288, H3, lh=13)
badge(530, 420, "14 PARTNERS  ·  +1.6% STOXX", FB10, WHITE, GREEN, H3)
# hero3 art: rising bar chart + arrow (right side)
AX3 = (836, 268, 1004, 440)
d.rectangle(AX3, fill=(232, 243, 232))
reg_art("h3-chartbg", AX3, kind="scene")
bars = [(848, 392, 26, 40), (880, 380, 26, 52), (912, 362, 26, 70), (944, 340, 26, 92), (976, 316, 26, 116)]
for (bx, by, bw, bh) in bars:
    d.rectangle([bx, by, bx + bw, by + bh], fill=GREEN)
    reg_art("h3-bar", (bx, by, bx + bw, by + bh), kind="scene")
d.line([844, 396, 1000, 308], fill=RED, width=3)
d.polygon([(1000, 308), (984, 310), (996, 324)], fill=RED)
reg_art("h3-arrow", (844, 308, 1000, 396), kind="scene")

# ================= TIMELINE STRIP =================
TL = (12, 448, 1012, 476)
reg_panel("timeline", TL)
d.rectangle(TL, fill=NAVY)
TL_ITEMS = ["10:00 NYC wind warning", "Sat 08:30 Parade restaged",
            "UKMTO blast off Dubai", "STOXX +1.6% at open",
            "Kyiv mall hit overnight", "Bogor toll: 13 dead"]
assert all(len(s) <= 28 for s in TL_ITEMS), "timeline item >28 chars"
assert len({s.split()[0] for s in TL_ITEMS}) == len(TL_ITEMS), "dup time label"
seg = (TL[2] - TL[0]) / len(TL_ITEMS)
for i, s in enumerate(TL_ITEMS):
    x0 = TL[0] + i * seg
    txt((x0 + 8, TL[1] + 9), s, FB10, WHITE, TL)
    if i:
        d.line([x0, TL[1] + 5, x0, TL[3] - 5], fill=(120, 140, 180), width=1)

# ================= 10 CARDS =================
CARDS = [
    ("MIDDLE EAST", "[C]", "Hamas education deputy killed in Gaza strike",
     "Israeli strike on a Deir al-Balah flat kills Hamas education deputy Abu Nada "
     "and his wife; 9 dead overnight.", "9 KILLED OVERNIGHT", RED),
    ("EUROPE", "[R]", "Ballistic missiles hit Kyiv mall; 7 hurt",
     "Russian ballistic missiles and 113 drones hit Kyiv; a mall is struck, 7 hurt, "
     "18 wounded in Kryvyi Rih. Kyiv's drones damage 5 jets.", "113 DRONES · 5 JETS HIT", NAVY),
    ("SE ASIA", "[C]", "Bogor gold-mine flood: 13 dead, 13 missing",
     "Illegal gold mine in Bogor floods after heavy rain, trapping miners about "
     "100 m underground; rescuers search for the missing.", "13 DEAD · 13 MISSING", TEAL),
    ("MIDDLE EAST", "[C]", "Judge urges bribery charge against Netanyahu dropped",
     "Judges recommend prosecutors drop Case 4000, the only bribery count in the "
     "PM's corruption trial.", "CASE 4000", NAVY),
    ("EAST ASIA", "[C]", "Kim tours nuclear plant, urges tactical nukes",
     "Kim Jong Un visits a nuclear-materials factory and calls for wider deployment "
     "of tactical nuclear weapons, state media says.", "TACTICAL NUKES PUSH", RED),
    ("SPACE", "[C]", "FCC clears SpaceX plan for 1M orbit satellites",
     "US regulator approves up to 1 million 'orbital compute modules' — a first "
     "for space-based data centres. Approved 25 Nov.", "1M SATELLITES", TEAL),
    ("EUROPE", "[C]", "UK net migration falls to 77,000",
     "Net migration to Britain drops to its lowest since 1997 outside the pandemic, "
     "ONS figures for the year to June show.", "77,000 · LOWEST SINCE 1997", NAVY),
    ("EUROPE", "[C]", "Russia approves record post-Soviet military budget",
     "Moscow signs off the biggest defence budget since the Soviet era as the war "
     "in Ukraine grinds on.", "RECORD BUDGET", RED),
    ("SE ASIA", "[R]", "Blast at Bangkok oil depot injures 7",
     "Explosion and fire at a Bangkok oil depot hurt seven people and trigger "
     "evacuations; the blaze is controlled in about 30 minutes.", "7 INJURED", TEAL),
    ("EUROPE", "[C]", "Germany arrests 2 over synagogue attack plot",
     "Two Iraqi suspects are arrested in Cologne and Heidelberg over an alleged "
     "plot to attack a synagogue in late March.", "2 ARRESTED", NAVY),
]
assert len(CARDS) == 10
for i, (region, tag, title, body, stat, col) in enumerate(CARDS):
    cx = 12 + (i % 5) * 201
    cy = 484 + (i // 5) * 112
    box = (cx, cy, cx + 193, cy + 108)
    reg_panel("card%d" % (i + 1), box)
    d.rectangle(box, fill=WHITE, outline=NAVY, width=1)
    d.rectangle([cx, cy, cx + 193, cy + 4], fill=col)
    reg_art("card%d-bar" % (i + 1), (cx, cy, cx + 193, cy + 4), kind="container")
    txt((cx + 6, cy + 8), region, FB8, GREY, box)
    badge(cx + 193 - 34, cy + 7, tag, FB8, WHITE, col, box, pad=2)
    tlines = wrap(title, FB11, 181)
    assert len(tlines) <= 2, "card%d title wraps to %d" % (i + 1, len(tlines))
    yy = cy + 24
    for ln in tlines:
        txt((cx + 6, yy), ln, FB11, NAVY, box)
        yy += 14
    blines = wrap(body, FR9, 181)
    assert len(blines) <= 4, "card%d body wraps to %d" % (i + 1, len(blines))
    yy = cy + 50
    for ln in blines:
        txt((cx + 6, yy), ln, FR9, INK, box)
        yy += 11
    txt((cx + 6, cy + 94), stat, FB9, col, box)

# ================= MAP + ALSO =================
MP = (12, 712, 352, 962)
AP = (364, 712, 1012, 962)
reg_panel("map", MP)
reg_panel("also", AP)
d.rectangle(MP, fill=WHITE, outline=NAVY, width=2)
d.rectangle(AP, fill=WHITE, outline=NAVY, width=2)
txt((24, 720), "WHERE IT HAPPENED — 10 PINS = 10 CARDS", FB11, NAVY, MP)
txt((376, 720), "ALSO TODAY — 37 MORE STORIES", FB11, NAVY, AP)

# --- world map on its own layer ---
MX0, MY0, MW, MH = 22, 740, 320, 168
mlayer = Image.new("RGB", (MW, MH), SEAC)
md = ImageDraw.Draw(mlayer)
def proj(lon, lat):
    return (MX0 + (lon + 168) / 360.0 * MW, MY0 + (84 - lat) / 142.0 * MH)
def poly_ll(pts, fill=LAND):
    md.polygon([(MX0 + (lo + 168) / 360.0 * MW - MX0,
                 MY0 + (84 - la) / 142.0 * MH - MY0) for lo, la in pts], fill=fill)
NA = [(-168,66),(-156,58),(-148,61),(-140,60),(-132,56),(-126,50),(-124,40),(-120,34),
      (-114,28),(-108,23),(-102,18),(-97,16),(-94,17),(-90,14),(-87,13),(-83,9),(-79,9),
      (-81,13),(-84,16),(-88,16),(-90,21),(-91,19),(-87,21),(-84,26),(-82,28),(-81,25),
      (-80,32),(-76,35),(-75,38),(-74,40),(-70,42),(-68,44),(-65,44),(-60,46),(-56,47),
      (-55,52),(-60,55),(-65,58),(-68,58),(-72,62),(-78,62),(-80,66),(-85,66),(-90,68),
      (-95,69),(-100,68),(-110,68),(-120,69),(-130,70),(-140,70),(-150,70),(-160,58),
      (-165,60),(-168,66)]
GREENLAND = [(-55,60),(-45,60),(-40,64),(-32,68),(-22,70),(-20,74),(-30,76),(-45,78),
             (-58,76),(-58,70),(-53,64)]
SA = [(-79,9),(-77,4),(-80,-3),(-81,-6),(-77,-12),(-72,-18),(-70,-23),(-70,-30),
      (-72,-37),(-73,-44),(-70,-52),(-66,-55),(-65,-48),(-62,-41),(-57,-38),(-52,-32),
      (-48,-28),(-41,-23),(-35,-9),(-35,-6),(-40,-3),(-44,-2),(-50,0),(-53,4),(-58,6),
      (-62,9),(-68,11),(-72,12),(-77,8)]
AFRICA = [(-17,15),(-17,21),(-10,31),(-5,35),(0,36),(10,37),(11,34),(15,32),(20,32),
          (25,32),(30,31),(32,31),(34,28),(35,28),(37,22),(39,21),(43,12),(48,11),
          (51,10),(46,5),(41,0),(40,-5),(39,-10),(36,-18),(32,-26),(28,-33),(20,-35),
          (17,-29),(15,-17),(12,-6),(9,4),(4,6),(-8,5),(-13,8),(-17,12)]
EURASIA = [(-10,36),(-9,43),(-2,48),(0,46),(-4,48),(2,51),(5,53),(8,57),(10,59),(5,60),
           (5,62),(12,65),(18,69),(25,71),(30,70),(35,68),(40,68),(45,68),(50,69),
           (55,68),(60,69),(68,73),(75,73),(80,73),(90,75),(100,77),(110,74),(120,73),
           (130,72),(140,72),(150,70),(158,69),(162,66),(170,66),(178,65),(170,60),
           (162,60),(158,56),(162,56),(156,51),(150,59),(142,54),(142,50),(140,46),
           (138,44),(135,43),(132,43),(130,42),(127,40),(126,38),(122,37),(120,32),
           (122,28),(120,25),(118,24),(114,22),(110,20),(108,18),(106,10),(105,9),
           (103,7),(100,6),(98,10),(97,16),(94,17),(92,21),(89,22),(86,20),(82,17),
           (80,13),(77,8),(75,10),(73,16),(72,20),(68,22),(66,25),(62,25),(58,26),
           (57,27),(54,26),(52,28),(50,29),(48,30),(44,29),(43,28),(41,28),(39,21),
           (37,22),(35,29),(34,31),(33,35),(30,36),(27,37),(26,38),(23,36),(22,37),
           (19,40),(16,38),(15,40),(12,44),(8,44),(3,43),(0,40),(-2,37),(-6,36),(-9,37)]
UK = [(-5,50),(-3,53),(-5,56),(-2,57),(0,53),(1,51)]
IRELAND = [(-10,52),(-8,55),(-6,55),(-6,52),(-8,51)]
JAPAN = [(130,31),(132,33),(135,34),(137,35),(139,37),(140,39),(141,41),(142,42),
         (144,44),(141,45),(140,44),(139,40),(137,37),(135,35),(133,34),(130,33)]
SUMATRA = [(95,5),(98,3),(101,0),(104,-3),(106,-6),(103,-5),(100,-1),(97,3)]
JAVA = [(99,-7),(103,-7.5),(107,-8),(111,-8.5),(115,-9),(118,-9.5),
        (117.5,-11.5),(114,-13.5),(110,-13),(105,-12.5),(101,-11.5),(99,-9.5)]
BORNEO = [(109,1),(113,4),(117,2),(118,-2),(115,-4),(110,-3)]
NGUINEA = [(131,-1),(136,-2),(141,-3),(146,-6),(147,-8),(141,-8),(136,-6),(132,-4)]
PHIL = [(120,18),(122,16),(124,12),(122,10),(120,13)]
AUS = [(113,-22),(114,-30),(115,-34),(118,-35),(124,-33),(129,-32),(132,-32),(135,-35),
       (138,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-22),(146,-19),
       (142,-15),(142,-11),(137,-12),(135,-15),(132,-12),(130,-13),(126,-14),(122,-17),(118,-20)]
NZ = [(167,-45),(170,-42),(174,-39),(176,-38),(174,-41),(170,-43)]
MADAG = [(44,-16),(47,-15),(50,-17),(48,-22),(45,-25),(43,-21)]
SRILANKA = [(80,9),(81,7),(80,6),(79,8)]
TAIWAN = [(120,22),(121,25),(122,25),(121,23)]
LEVANT = [(33.5,33.5),(39,33),(39,29),(34.5,29),(33.5,31)]
ICELAND = [(-22,64),(-18,66),(-14,64),(-18,63)]
for p_ in (NA, GREENLAND, SA, AFRICA, EURASIA, UK, IRELAND, JAPAN, SUMATRA, JAVA,
           BORNEO, NGUINEA, PHIL, AUS, NZ, MADAG, SRILANKA, TAIWAN, LEVANT, ICELAND):
    poly_ll(p_)
img.paste(mlayer, (MX0, MY0))
reg_art("map-layer", (MX0, MY0, MX0 + MW, MY0 + MH), kind="scene")
# JAVA label in the sea just south of the island
jx, jy = proj(104, -16.8)
txt((jx, jy), "JAVA", FR8, NAVY, MP, label_of="map-layer")

# --- pins: (n, display lon/lat, true lon/lat or None, radius) ---
PIN_DEFS = [
    (1, (34.3, 31.4), None, 8),
    (2, (30.5, 50.4), None, 8),
    (3, (117.5, -9.5), None, 7),
    (4, (49.0, 31.5), (35.2, 31.8), 8),
    (5, (125.7, 39.0), None, 8),
    (6, (-80.6, 28.4), None, 8),
    (7, (-0.1, 51.5), None, 8),
    (8, (42.0, 57.0), (37.6, 55.7), 8),
    (9, (100.5, 13.7), None, 8),
    (10, (14.0, 52.0), (7.0, 50.9), 8),
]
def is_land(px, py):
    lx, ly = int(px - MX0), int(py - MY0)
    if not (0 <= lx < MW and 0 <= ly < MH):
        return False
    return mlayer.getpixel((lx, ly)) == LAND
for (n, (dlo, dla), true_ll, rad) in PIN_DEFS:
    cx, cy = proj(dlo, dla)
    cx, cy = int(round(cx)), int(round(cy))
    if not is_land(cx, cy):
        found = None
        for r in range(1, 11):
            for dx in range(-r, r + 1):
                for dy in (-r, r):
                    if is_land(cx + dx, cy + dy):
                        found = (cx + dx, cy + dy); break
                if found: break
                for dy in range(-r, r + 1):
                    for dx in (-r, r):
                        if is_land(cx + dx, cy + dy):
                            found = (cx + dx, cy + dy); break
                    if found: break
                if found: break
            if found: break
        assert found, "pin %d: no land within 10px of (%d,%d)" % (n, cx, cy)
        cx, cy = found
    PINS.append({"n": n, "cx": cx, "cy": cy, "r": rad, "true": true_ll})
# leader dots + lines for nudged pins
for p_ in PINS:
    if p_["true"]:
        tx, ty = proj(*p_["true"])
        tx, ty = int(round(tx)), int(round(ty))
        d.line([p_["cx"], p_["cy"], tx, ty], fill=NAVY, width=1)
        d.ellipse([tx - 2, ty - 2, tx + 2, ty + 2], fill=NAVY)
        reg_art("pin%d-leader" % p_["n"], (min(p_["cx"], tx) - 2, min(p_["cy"], ty) - 2,
                                           max(p_["cx"], tx) + 2, max(p_["cy"], ty) + 2),
                kind="container")
for p_ in PINS:
    cx, cy, r = p_["cx"], p_["cy"], p_["r"]
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=WHITE, width=1)
    reg_art("pin%d" % p_["n"], (cx - r, cy - r, cx + r, cy + r), kind="container")
    s = str(p_["n"])
    fnt = FB8 if len(s) == 1 else F("DejaVuSans-Bold.ttf", 7)
    # per-letter pixel check: every char bbox must sit inside the circle box
    tw = d.textlength(s, font=fnt)
    x0 = cx - tw / 2
    xx = x0
    for ch in s:
        cb = d.textbbox((xx, cy - fnt.size / 2), ch, font=fnt, anchor="la")
        assert cb[0] >= cx - r + 1 and cb[2] <= cx + r - 1 and \
            cb[1] >= cy - r + 1 and cb[3] <= cy + r - 1, "pin %d letter out of circle" % p_["n"]
        xx += d.textlength(ch, font=fnt)
    txt((cx, cy - fnt.size / 2), s, fnt, WHITE, MP, label_of="pin%d" % p_["n"], anchor="ma")
# legend
LEGEND = ["1 GAZA", "2 KYIV", "3 BOGOR", "4 JERUSALEM", "5 PYONGYANG",
          "6 CAPE CANAVERAL", "7 LONDON", "8 MOSCOW", "9 BANGKOK", "10 COLOGNE"]
for i, s in enumerate(LEGEND):
    lx = 24 if i < 5 else 190
    ly = 912 + (i % 5) * 9
    txt((lx, ly), s, FR8, INK, MP)

# --- ALSO: 37 items, 3 columns x 13 rows ---
ALSO = [
    "Eisenkot seals first coalition deal [C]",
    "Merz: Russia aims beyond Ukraine [C]",
    "UK on alert for drone threat to bases [C]",
    "Norse Atlantic halts all flights [C]",
    "Poundland in administration, 11k jobs [C]",
    "Malaysia sues Google for $146m [C]",
    "Kenya court halts US Ebola facility [C]",
    "Belarus offers Zelensky Moscow flight [C]",
    "Kushner: Putin 'grandmaster of politics' [C]",
    "Estonia decides to close border [C]",
    "Copernicus: longest stretch above 2\u00b0C [C]",
    "Nvidia halts AI server exports to 4 [C]",
    "US Bitcoin funds hit record $4.94bn [C]",
    "Two Italians killed in Kuwait drone hit [C]",
    "Guinea-Bissau delays vote to Nov 2028 [C]",
    "Iraq shuts two Kurdistan crossings [C]",
    "Kenya cult chief convicted on terror [C]",
    "Trump asks Putin to 'pull back' [C]",
    "Thanksgiving storm cuts power, flights [C]",
    "China factory profits grow fastest [C]",
    "Canary Islands arrivals break record [C]",
    "US urges citizens to leave Iran [C]",
    "DR Congo Ebola cases pass 12,000 [C]",
    "Myanmar defies ICJ orders [C]",
    "UK signs \u00a38bn Babcock submarine deal [C]",
    "EU picks de Cos as next ECB chief [C]",
    "Pakistan, Saudi, Turkey plan talks [C]",
    "Beijing warns Japan over S. China Sea [C]",
    "Kushner: all options open on Iran [C]",
    "Pezeshkian urges unity amid sanctions [C]",
    "Israel says ready to strike Iran alone [C]",
    "Qatar, Egypt discuss Gaza ceasefire [C]",
    "Bangladesh police tear-gas workers [C]",
    "NY court upholds Mamdani rent freeze [C]",
    "Ljubljana named tourism capital of 2027 [C]",
    "US Army hails Iowa explosives success [C]",
    "Musk offers SpaceX shares to US kids [C]",
]
assert len(ALSO) == 37, "ALSO count %d" % len(ALSO)
FORBIDDEN = ["60 mph", "$93.8", "2M", "14 partners", "20% China", "+1.6% STOXX",
             "Ras Tanura", "Philadelphia", "Bangchak", "third senior Hamas",
             "186", "161", "720"]
for s in ALSO:
    for f_ in FORBIDDEN:
        assert f_ not in s, "ALSO repeats forbidden %r in %r" % (f_, s)
    assert "[C]" in s or "[R]" in s or "[CL]" in s, "ALSO missing tag: %r" % s
    assert d.textlength(s, font=FR9) <= 204, "ALSO too wide: %r" % s
for i, s in enumerate(ALSO):
    col = i // 13
    row = i % 13
    ax = 376 + col * 216
    ay = 742 + row * 16
    txt((ax, ay), s, FR9, INK, AP)

# ================= FOOTER: DATE CHECK =================
FT = (0, 970, 1024, 1024)
reg_panel("footer", FT)
d.rectangle([0, 970, 1024, 971], fill=NAVY)
DC1 = ("DATE CHECK — NOT 26 NOV, LEFT OUT: COP31 talks failed 22 Nov · "
       "Shenzhou-24 launched 25 Nov · Cairo tanker, 31 killed, 25 Nov")
DC2 = ("Cartagena hostages freed 25 Nov · Australia–Solomon pact 25 Nov · "
       "UK energy +26% 25 Nov · Huawei convicted 24 Nov — "
       "every item above is a real story from another day.")
txt((12, 976), DC1, FB9, RED, FT)
txt((12, 990), DC2, FR9, INK, FT)
txt((12, 1004), "SOURCES: REUTERS · AP · BBC · CNN · UKMTO · ONS · FCC · KCNA", FR8, GREY, FT)
txt((1012, 1004), "REGIONS: N. AMERICA · MIDDLE EAST · EUROPE · EAST ASIA · SE ASIA · SOUTH ASIA · "
     "AFRICA · RUSSIA · GLOBAL MARKETS · SPACE", FR8, GREY, FT, anchor="ra")

# ================= ASSERTS =================
# 1. panels pairwise disjoint (area overlap)
for i in range(len(PANELS)):
    for j in range(i + 1, len(PANELS)):
        assert not inter(PANELS[i][1], PANELS[j][1]), \
            "panels overlap: %s vs %s" % (PANELS[i][0], PANELS[j][0])
# 2. every text inside its parent box with >=2px margin
for t in TEXTS:
    b, p = t["box"], t["parent"]
    assert b[0] >= p[0] + 2 and b[1] >= p[1] + 2 and b[2] <= p[2] - 2 and b[3] <= p[3] - 2, \
        "text outside parent %r: %r box=%s parent=%s" % (t["s"][:40], t["s"][:20], b, p)
# 3. text vs scene art: zero intersection (except a text's own labelled art)
scenes = [a for a in ARTS if a["kind"] == "scene"]
for t in TEXTS:
    for a in scenes:
        if t["label_of"] == a["name"]:
            continue
        if t["label_of"] and t["label_of"].startswith("pin") and a["name"] == "map-layer":
            continue  # pin numbers sit on the map by design
        assert not inter(t["box"], a["box"]), \
            "text %r overlaps scene art %s" % (t["s"][:40], a["name"])
# 4. text vs text: zero intersection
for i in range(len(TEXTS)):
    for j in range(i + 1, len(TEXTS)):
        assert not inter(TEXTS[i]["box"], TEXTS[j]["box"]), \
            "texts overlap: %r vs %r" % (TEXTS[i]["s"][:30], TEXTS[j]["s"][:30])
# 5. pins: on land (pixel check), inside panel margin, >=12px apart, number centred
for p_ in PINS:
    assert is_land(p_["cx"], p_["cy"]), "pin %d not on drawn land" % p_["n"]
    assert MP[0] + 2 + p_["r"] <= p_["cx"] <= MP[2] - 2 - p_["r"] and \
        MP[1] + 2 + p_["r"] <= p_["cy"] <= MP[3] - 2 - p_["r"], "pin %d out of panel" % p_["n"]
for i in range(len(PINS)):
    for j in range(i + 1, len(PINS)):
        dx = PINS[i]["cx"] - PINS[j]["cx"]; dy = PINS[i]["cy"] - PINS[j]["cy"]
        assert dx * dx + dy * dy >= 12 * 12, \
            "pins %d and %d too close" % (PINS[i]["n"], PINS[j]["n"])
# 6. story counts
assert 3 + len(CARDS) + len(ALSO) == 50, "story count != 50"
assert len(PIN_DEFS) == 10
# 7. DATE CHECK: exactly the seven excluded stories, nothing banned
_DC = DC1 + " " + DC2
for _p in ["COP31 talks failed 22 Nov", "Shenzhou-24 launched 25 Nov",
           "Cairo tanker, 31 killed", "Cartagena hostages freed 25 Nov",
           "Australia–Solomon pact 25 Nov", "UK energy +26% 25 Nov",
           "Huawei convicted 24 Nov"]:
    assert _p in _DC, "DATE CHECK missing: %r" % _p
for _b in ["tariffs announced", "Ras Tanura", "Riyadh"]:
    assert _b not in _DC, "DATE CHECK contains banned %r" % _b
assert "186" not in _DC and "161" not in _DC and "720" not in _DC, \
    "DATE CHECK contains banned number"

# ================= SAVE =================
out = os.environ.get("OUT", "entry.png")
img.save(out, optimize=True)
data = open(out, "rb").read()
print("saved", out, img.size, len(data), "bytes",
      "sha256", hashlib.sha256(data).hexdigest())
assert img.size[0] <= 1024 and img.size[1] <= 1024
assert len(data) <= 1048576, "over 1 MiB"
print("ASSERTS PASS: 50 stories, 10 pins, %d texts, %d panels" % (len(TEXTS), len(PANELS)))
