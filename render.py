#!/usr/bin/env python3
"""THE SATURDAY GAZETTE — 28 November 2026, 40 stories in one image.
Fresh render written from RESEARCH.md + PARENT-NOTES.md + news-broadsheet skill.
Canvas 1024x1024. No prior entry's code was read.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 244, 236)
INK = (22, 22, 22)
RED = (163, 22, 33)
NAVY = (22, 50, 79)
TEAL = (15, 118, 110)
GOLD = (176, 124, 24)
GREY = (90, 88, 82)
LIGHT = (238, 232, 220)
NIGHT = (13, 24, 48)
NIGHT2 = (24, 42, 78)

FD = "/usr/share/fonts/truetype/dejavu"

def font(size, bold=False, serif=False):
    if serif:
        p = os.path.join(FD, "DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf")
    else:
        p = os.path.join(FD, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")
    return ImageFont.truetype(p, size)

# ---- story registry: every story 1..40 registered exactly once ----
SEEN = []

def reg(n):
    SEEN.append(n)

def check_stories():
    assert sorted(SEEN) == list(range(1, 41)), (
        "story coverage wrong: missing=%s dup=%s"
        % (sorted(set(range(1, 41)) - set(SEEN)),
           sorted(x for x in set(SEEN) if SEEN.count(x) > 1)))

def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, width, text, fnt, fill=INK, leading=None, align="left"):
    if leading is None:
        leading = fnt.size + 3
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y

def tag(draw, x, y, text, fg=(255, 255, 255), bg=RED, size=11):
    f = font(size, bold=True)
    w = draw.textlength(text, font=f) + 10
    draw.rounded_rectangle([x, y, x + w, y + size + 7], radius=3, fill=bg)
    draw.text((x + 5, y + 3), text, font=f, fill=fg)
    return w

def numchip(draw, x, y, n, size=13, fill=RED):
    f = font(size, bold=True)
    t = str(n)
    w = max(draw.textlength(t, font=f) + 8, size + 10)
    draw.rounded_rectangle([x, y, x + w, y + size + 8], radius=4, fill=fill)
    draw.text((x + 4, y + 3), t, font=f, fill=(255, 255, 255))
    return w

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ================= MASTHEAD =================
d.rectangle([0, 0, W, 76], fill=INK)
d.text((512, 10), "THE SATURDAY GAZETTE", font=font(40, bold=True, serif=True),
       fill=(248, 244, 236), anchor="ma")
d.text((512, 54), "SATURDAY 28 NOVEMBER 2026  •  40 STORIES  •  5 CONTINENTS",
       font=font(13, bold=True), fill=(212, 175, 105), anchor="ma")

# ================= LEAD 1 — MOSCOW SWARM (x 8-516, y 82-306) =================
reg(1)
LX, LY, LW, LH = 8, 82, 508, 224
d.rectangle([LX, LY, LX + LW, LY + LH], fill=NIGHT)
# night sky glow near horizon
for i in range(40):
    yy = LY + 120 + i
    d.line([(LX, yy), (LX + LW, yy)], fill=(13 + i, 24 + i // 2, 48 + i // 2))
# stars
import random
random.seed(28)
for _ in range(70):
    sx = LX + random.randint(4, LW - 4)
    sy = LY + random.randint(4, 90)
    r = random.choice([1, 1, 2])
    d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(220, 220, 200))
# Moscow skyline silhouette: Kremlin wall + towers + St Basil domes
base = LY + LH
d.rectangle([LX, base - 34, LX + LW, base], fill=(8, 14, 30))
# St Basil onion domes (left)
for cx, cw, ch, col in [(60, 26, 46, (163, 22, 33)), (92, 20, 38, (22, 90, 60)),
                        (120, 24, 52, (176, 124, 24)), (150, 18, 34, (163, 22, 33))]:
    d.ellipse([LX + cx - cw // 2, base - 34 - ch, LX + cx + cw // 2, base - 34 + 6], fill=col)
    d.rectangle([LX + cx - 3, base - 34 - ch - 8, LX + cx + 3, base - 34 - ch], fill=col)
# Kremlin towers (right)
for cx, wdt, ht in [(330, 22, 62), (380, 18, 48), (430, 22, 58), (480, 16, 44)]:
    d.rectangle([LX + cx - wdt // 2, base - 34 - ht, LX + cx + wdt // 2, base - 34], fill=(8, 14, 30))
    d.polygon([(LX + cx - wdt // 2 - 3, base - 34 - ht), (LX + cx, base - 34 - ht - 16),
               (LX + cx + wdt // 2 + 3, base - 34 - ht)], fill=(120, 20, 26))
# drone swarm: small quadcopters with light trails arcing down
for _ in range(46):
    dx = LX + random.randint(20, LW - 20)
    dy = LY + random.randint(18, 120)
    ang = random.uniform(-0.6, 0.6)
    ln = random.randint(10, 26)
    d.line([(dx, dy), (dx + int(ang * ln), dy + ln)], fill=(255, 190, 90), width=1)
    d.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=(255, 220, 150))
    d.ellipse([dx - 5, dy - 1, dx - 3, dy + 1], fill=(255, 120, 90))
    d.ellipse([dx + 3, dy - 1, dx + 5, dy + 1], fill=(255, 120, 90))
# red explosion glow at refinery (right side, low)
for r, a in [(46, 90), (34, 130), (22, 180)]:
    d.ellipse([LX + LW - 90 - r, base - 60 - r, LX + LW - 90 + r, base - 60 + r],
              fill=(255, 120 + a // 4, 40))
d.ellipse([LX + LW - 100, base - 72, LX + LW - 80, base - 48], fill=(255, 210, 120))
# headline block over the sky (top)
d.rectangle([LX, LY, LX + LW, LY + 62], fill=(13, 24, 48))
numchip(d, LX + 10, LY + 8, 1, size=14)
d.text((LX + 52, LY + 6), "MOSCOW SWARM", font=font(30, bold=True, serif=True), fill=(255, 255, 255))
d.text((LX + 52, LY + 38), "1,246 DRONES CLAIMED DOWN — RUSSIA SAYS", font=font(13, bold=True),
       fill=(255, 190, 90))
d.text((LX + 10, LY + 168), "462 drones toward Moscow • 123 stopped near the capital",
       font=font(12, bold=True), fill=(235, 235, 225))
d.text((LX + 10, LY + 186), "Airports shut — Vnukovo, Domodedovo, Sheremetyevo",
       font=font(12), fill=(210, 210, 200))
d.text((LX + 10, LY + 204), "Novoshakhtinsk refinery hit again: 20 tanks destroyed",
       font=font(12), fill=(255, 170, 120))

# ================= LEAD 2 — GULF WAR DAY 274 (x 524-772, y 82-306) =================
reg(2)
GX, GY, GW, GH = 524, 82, 248, 224
d.rectangle([GX, GY, GX + GW, GY + GH], fill=(232, 228, 210))
d.rectangle([GX, GY, GX + GW, GY + 30], fill=NAVY)
numchip(d, GX + 8, GY + 6, 2, size=13)
d.text((GX + 48, GY + 5), "DAY 274", font=font(21, bold=True, serif=True), fill=(255, 255, 255))
d.text((GX + 150, GY + 10), "HORMUZ SHUT", font=font(12, bold=True), fill=(255, 190, 90))
# mini Gulf map: Persian Gulf (upper left), Strait, Gulf of Oman (lower right)
mx, my, mw, mh = GX + 10, GY + 38, GW - 20, 108
d.rectangle([mx, my, mx + mw, my + mh], fill=(178, 205, 224))
# land masses
d.polygon([(mx, my), (mx + 150, my), (mx + 138, my + 26), (mx + 120, my + 30),
           (mx + 96, my + 44), (mx + 70, my + 40), (mx + 46, my + 52), (mx + 20, my + 46),
           (mx, my + 34)], fill=(214, 196, 160))  # Iran (top)
d.polygon([(mx + 150, my + 62), (mx + mw, my + 62), (mx + mw, my + mh),
           (mx + 170, my + mh), (mx + 158, my + 88), (mx + 150, my + 62)],
          fill=(214, 196, 160))  # Arabia (bottom right)
d.polygon([(mx, my + mh), (mx + 60, my + mh), (mx + 70, my + 84), (mx + 40, my + 92),
           (mx, my + 84)], fill=(198, 178, 140))  # lower-left land
# strait pinch + blockade dashed line
d.line([(mx + 96, my + 44), (mx + 150, my + 62)], fill=(163, 22, 33), width=3)
for i in range(6):
    x0 = mx + 96 + i * 9
    y0 = my + 44 + i * 3
    d.line([(x0, y0), (x0 + 5, y0 + 2)], fill=(163, 22, 33), width=2)
# tanker icon + label
tx, ty = mx + 60, my + 62
d.rectangle([tx, ty, tx + 34, ty + 10], fill=(40, 40, 40))
d.rectangle([tx + 26, ty - 7, tx + 34, ty], fill=(40, 40, 40))
d.text((tx - 6, ty + 12), "PACIFIC ARCHER", font=font(8, bold=True), fill=INK)
d.text((tx - 6, ty + 22), "disabled 26 Nov", font=font(8), fill=INK)
d.text((mx + 4, my + mh - 14), "STRAIT OF HORMUZ", font=font(8, bold=True), fill=(22, 50, 79))
d.text((mx + 150, my + 4), "GULF OF OMAN", font=font(8, bold=True), fill=(22, 50, 79))
d.text((GX + 10, GY + 152), "war began 28 Feb 2026", font=font(11, bold=True), fill=RED)
d.text((GX + 10, GY + 170), "US: 158 vessels redirected, 6 disabled",
       font=font(11), fill=INK)
d.text((GX + 10, GY + 186), "17 tankers struck since 1 Nov — JMIC",
       font=font(11), fill=INK)
d.text((GX + 10, GY + 202), "Mine-strike claim: IRAN'S NAVY CLAIMS,",
       font=font(10, bold=True), fill=(120, 20, 26))
d.text((GX + 10, GY + 214), "UNVERIFIED — not the 27 Nov Khasab claim",
       font=font(10), fill=(120, 20, 26))

# ================= LEAD 3 — SPAIN VOTES TOMORROW (x 780-1016, y 82-306) =================
reg(3)
SX, SY, SW, SH = 780, 82, 236, 224
d.rectangle([SX, SY, SX + SW, SY + SH], fill=(255, 255, 255))
d.rectangle([SX, SY, SX + SW, SY + 30], fill=RED)
numchip(d, SX + 8, SY + 6, 3, size=13, fill=(22, 22, 22))
d.text((SX + 48, SY + 5), "SPAIN VOTES", font=font(19, bold=True, serif=True), fill=(255, 255, 255))
d.text((SX + 10, SY + 36), "TOMORROW — POLLS 09:00–20:00", font=font(11, bold=True), fill=INK)
d.text((SX + 10, SY + 52), "38.7M voters • 350 seats • 176 to win", font=font(10), fill=GREY)
bars = [("PP", 31.8, RED), ("PSOE", 30.9, NAVY), ("VOX", 17.0, GOLD),
        ("CIS outlier*", 34.4, GREY)]
by = SY + 74
for name, val, col in bars:
    d.text((SX + 10, by), name, font=font(11, bold=True), fill=INK)
    bw = int(val / 35.0 * 100)
    d.rectangle([SX + 96, by + 2, SX + 96 + bw, by + 13], fill=col)
    if name.startswith("CIS"):
        # outlier bar: hatched + asterisk ON the bar, so it reads as
        # "not on the same scale" instead of looking like the leader
        for hx in range(SX + 96, SX + 96 + bw, 6):
            d.line([(hx, by + 13), (hx + 11, by + 2)], fill=(205, 203, 197), width=1)
        d.text((SX + 96 + bw // 2, by + 1), "*", font=font(12, bold=True),
               fill=(255, 255, 255), anchor="ma")
    d.text((SX + 96 + bw + 5, by + 1), "%.1f%%" % val, font=font(11, bold=True), fill=INK)
    by += 26
d.text((SX + 10, by + 2), "PP+VOX projected 187–194 seats", font=font(10, bold=True), fill=INK)
d.text((SX + 10, by + 16), "*CIS poll puts PSOE first — outlier,",
       font=font(9), fill=GREY)
d.text((SX + 10, by + 28), "not the consensus. No results yet.",
       font=font(9), fill=GREY)

# ================= MARKET STRIP — FRIDAY'S CLOSE (y 312-350) =================
reg(10)
d.rectangle([8, 312, 1016, 350], fill=INK)
d.text((16, 322), "FRIDAY'S CLOSE", font=font(11, bold=True), fill=(212, 175, 105))
cells = [("S&P 500", "7,297.49", "+1.60%", (120, 220, 130)),
         ("NASDAQ", "24,129.50", "+2.31%", (120, 220, 130)),
         ("DOW", "50,774.94", "+1.18%", (120, 220, 130)),
         ("GOLD", "$3,653", "+2.45%", (120, 220, 130)),
         ("BRENT", "$95.44", "-1.2%", (255, 150, 130))]
cx = 150
for name, val, chg, col in cells:
    d.text((cx, 318), name, font=font(10, bold=True), fill=(200, 200, 190))
    d.text((cx, 330), val + "  " + chg, font=font(11, bold=True), fill=col)
    cx += 172

# ================= TILES (8 illustrated, 248x116) =================
TILE_W, TILE_H = 248, 116
tile_pos = [(8, 356), (264, 356), (520, 356), (776, 356),
            (8, 480), (264, 480), (520, 480), (776, 480)]

def tile_frame(x, y, bg):
    d.rectangle([x, y, x + TILE_W, y + TILE_H], fill=bg)
    d.rectangle([x, y, x + TILE_W, y + TILE_H], outline=(180, 175, 160), width=1)

def tile_head(x, y, n, place, col=RED):
    numchip(d, x + 6, y + 6, n, size=11)
    d.text((x + 34, y + 7), place, font=font(10, bold=True), fill=(255, 255, 255))

# --- Tile 4: F1 Qatar pole ---
reg(4)
x, y = tile_pos[0]
tile_frame(x, y, (20, 32, 54))
d.rectangle([x, y, x + TILE_W, y + 24], fill=(20, 32, 54))
tile_head(x, y, 4, "LUSAIL — QATAR GP")
# track curve + cars
d.rectangle([x, y + 76, x + TILE_W, y + TILE_H], fill=(20, 32, 54))
d.arc([x + 20, y + 30, x + 228, y + 76], start=200, end=340, fill=(220, 220, 210), width=5)
for cxp, cyp, col in [(70, 50, (200, 40, 50)), (120, 42, (220, 220, 220)), (170, 48, (40, 120, 220))]:
    d.rectangle([x + cxp, y + cyp, x + cxp + 22, y + cyp + 8], fill=col)
    d.rectangle([x + cxp + 5, y + cyp - 4, x + cxp + 15, y + cyp], fill=col)
d.text((x + 8, y + 78), "1 RUSSELL  1:21.695", font=font(12, bold=True), fill=(255, 255, 255))
d.text((x + 8, y + 94), "2 ANTONELLI  3 NORRIS  •  VERSTAPPEN P6", font=font(9, bold=True),
       fill=(255, 190, 90))
d.text((x + 8, y + 106), "RACE TOMORROW 19:00", font=font(9), fill=(200, 200, 190))

# --- Tile 5: Taiwan votes today ---
reg(5)
x, y = tile_pos[1]
tile_frame(x, y, (232, 228, 210))
d.rectangle([x, y, x + TILE_W, y + 24], fill=NAVY)
tile_head(x, y, 5, "TAIPEI — VOTING TODAY")
# ballot box
d.rectangle([x, y + 76, x + TILE_W, y + TILE_H], fill=(232, 228, 210))
d.rectangle([x + 90, y + 44, x + 158, y + 74], fill=(163, 22, 33))
d.rectangle([x + 80, y + 36, x + 168, y + 46], fill=(120, 16, 24))
d.rectangle([x + 112, y + 28, x + 136, y + 38], fill=(255, 255, 255))
d.rectangle([x + 122, y + 18, x + 126, y + 30], fill=(255, 255, 255))
d.text((x + 8, y + 78), "9-IN-1 LOCAL POLLS", font=font(12, bold=True), fill=INK)
d.text((x + 8, y + 94), "19.58M voters • polls 08:00–16:00", font=font(10), fill=INK)
d.text((x + 8, y + 106), "Nuclear referendum No. 22 also today", font=font(9), fill=GREY)

# --- Tile 6: Myanmar strikes ---
reg(6)
x, y = tile_pos[2]
tile_frame(x, y, (60, 52, 48))
d.rectangle([x, y, x + TILE_W, y + 24], fill=(60, 52, 48))
tile_head(x, y, 6, "MOBYE • MRAUK-U")
# ruined building silhouettes + smoke
d.rectangle([x, y + 76, x + TILE_W, y + TILE_H], fill=(60, 52, 48))
d.rectangle([x + 14, y + 50, x + 70, y + 74], fill=(20, 18, 16))
d.polygon([(x + 14, y + 50), (x + 42, y + 38), (x + 70, y + 50)], fill=(20, 18, 16))
d.rectangle([x + 86, y + 58, x + 130, y + 74], fill=(28, 25, 22))
d.rectangle([x + 150, y + 46, x + 200, y + 74], fill=(20, 18, 16))
for sxp, syp, sr in [(60, 34, 10), (110, 30, 13), (170, 32, 9)]:
    d.ellipse([x + sxp - sr, y + syp - sr, x + sxp + sr, y + syp + sr], fill=(140, 130, 120))
d.text((x + 8, y + 78), "49 DEAD ON SATURDAY", font=font(13, bold=True), fill=(255, 120, 100))
d.text((x + 8, y + 94), "21 at a wedding, 28 in Mrauk-U", font=font(10), fill=(230, 225, 215))
d.text((x + 8, y + 106), "90+ wounded — Reuters", font=font(9), fill=(190, 185, 175))

# --- Tile 7: Kunar school blast ---
reg(7)
x, y = tile_pos[3]
tile_frame(x, y, (232, 228, 210))
d.rectangle([x, y, x + TILE_W, y + 24], fill=(120, 60, 20))
tile_head(x, y, 7, "KUNAR, AFGHANISTAN")
# school building
d.rectangle([x, y + 76, x + TILE_W, y + TILE_H], fill=(232, 228, 210))
d.rectangle([x + 70, y + 44, x + 178, y + 74], fill=(240, 230, 200))
d.polygon([(x + 62, y + 46), (x + 124, y + 28), (x + 186, y + 46)], fill=(120, 60, 20))
for wxp in (84, 112, 140, 164):
    d.rectangle([x + wxp, y + 52, x + wxp + 10, y + 66], fill=(60, 90, 130))
d.text((x + 8, y + 78), "10 DEAD, 110 HURT", font=font(13, bold=True), fill=RED)
d.text((x + 8, y + 94), "Blast at a school, mostly children", font=font(10), fill=INK)
d.text((x + 8, y + 106), "Blast began at a nearby explosives depot", font=font(9), fill=GREY)

# --- Tile 8: Gaza MSF clinic ---
reg(8)
x, y = tile_pos[4]
tile_frame(x, y, (255, 255, 255))
d.rectangle([x, y, x + TILE_W, y + 24], fill=TEAL)
tile_head(x, y, 8, "GAZA CITY — MSF CLINIC")
# clinic cross + building
d.rectangle([x, y + 76, x + TILE_W, y + TILE_H], fill=(255, 255, 255))
d.rectangle([x + 90, y + 40, x + 158, y + 74], fill=(230, 225, 215))
d.rectangle([x + 116, y + 48, x + 132, y + 72], fill=TEAL)
d.rectangle([x + 104, y + 58, x + 144, y + 66], fill=TEAL)
d.text((x + 8, y + 78), "MSF: 2 WATCHMEN DEAD", font=font(12, bold=True), fill=INK)
d.text((x + 8, y + 94), "MSF: unarmed. IDF claims they were Hamas.",
       font=font(10), fill=INK)
d.text((x + 8, y + 106), "17 MSF staff dead in Gaza in all", font=font(9), fill=GREY)

# --- Tile 13: Cricket Christchurch ---
reg(13)
x, y = tile_pos[5]
tile_frame(x, y, (30, 80, 40))
d.rectangle([x, y, x + TILE_W, y + 24], fill=(30, 80, 40))
tile_head(x, y, 13, "CHRISTCHURCH — DAY 2")
# pitch + stumps + ball
d.rectangle([x, y + 76, x + TILE_W, y + TILE_H], fill=(30, 80, 40))
d.rectangle([x + 30, y + 40, x + 218, y + 66], fill=(190, 170, 110))
for sxp in (100, 106, 112):
    d.line([(x + sxp, y + 34), (x + sxp, y + 46)], fill=(255, 220, 120), width=2)
d.ellipse([x + 190, y + 46, x + 200, y + 56], fill=(200, 40, 50))
d.line([(x + 40, y + 62), (x + 150, y + 62)], fill=(255, 255, 255), width=2)
d.text((x + 8, y + 78), "NZ 356  •  IND 116-6", font=font(13, bold=True), fill=(255, 255, 255))
d.text((x + 8, y + 94), "India trail by 240  •  Akash Deep 5/99", font=font(10, bold=True),
       fill=(255, 210, 120))
d.text((x + 8, y + 106), "Blundell 89 — NZ resumed at 246/5", font=font(9), fill=(200, 210, 200))

# --- Tile 21: Bogor mine ---
reg(21)
x, y = tile_pos[6]
tile_frame(x, y, (40, 34, 30))
d.rectangle([x, y, x + TILE_W, y + 24], fill=(40, 34, 30))
tile_head(x, y, 21, "PONGKOR, BOGOR")
# mine shaft + water
d.rectangle([x, y + 76, x + TILE_W, y + TILE_H], fill=(40, 34, 30))
d.polygon([(x + 60, y + 36), (x + 188, y + 36), (x + 168, y + 74), (x + 80, y + 74)],
          fill=(70, 58, 44))
d.rectangle([x + 108, y + 48, x + 140, y + 74], fill=(10, 10, 10))
d.rectangle([x + 60, y + 32, x + 188, y + 40], fill=(110, 90, 60))
for wxp in (84, 120, 156):
    d.ellipse([x + wxp, y + 66, x + wxp + 18, y + 73], fill=(60, 120, 180))
d.text((x + 8, y + 78), "13 DEAD, 14 MISSING", font=font(13, bold=True), fill=(255, 170, 120))
d.text((x + 8, y + 94), "27 trapped as a river burst its banks", font=font(10), fill=(230, 225, 215))
d.text((x + 8, y + 106), "Search called off Fri 20:00 WIB", font=font(9), fill=(190, 185, 175))

# --- Tile 22: Peru floods ---
reg(22)
x, y = tile_pos[7]
tile_frame(x, y, (24, 60, 96))
d.rectangle([x, y, x + TILE_W, y + 24], fill=(24, 60, 96))
tile_head(x, y, 22, "PIURA, PERU")
# flooded street: houses + water
d.rectangle([x, y + 76, x + TILE_W, y + TILE_H], fill=(24, 60, 96))
for hxp, hwd, hht in [(20, 44, 26), (76, 52, 34), (140, 44, 22), (196, 40, 30)]:
    d.rectangle([x + hxp, y + 74 - hht, x + hxp + hwd, y + 74], fill=(200, 170, 120))
    d.polygon([(x + hxp - 4, y + 74 - hht), (x + hxp + hwd // 2, y + 74 - hht - 12),
               (x + hxp + hwd + 4, y + 74 - hht)], fill=(150, 60, 50))
d.rectangle([x, y + 70, x + TILE_W, y + 76], fill=(40, 100, 160))
d.text((x + 8, y + 78), "PIURA UNDER WATER", font=font(12, bold=True), fill=(255, 255, 255))
d.text((x + 8, y + 94), "Waist-high after 12 hours of rain", font=font(10), fill=(220, 230, 240))
d.text((x + 8, y + 106), "2,000 families hit • 400 rescued", font=font(9), fill=(190, 205, 220))

# ================= MAP BAND — WHERE IT HAPPENED (y 602-780) =================
# pin colours by region (same 6-region scheme as the -29 entry)
REGION = {"AM": (40, 90, 180),    # Americas — blue
          "EU": (20, 110, 60),    # Europe — green
          "ME": (163, 22, 33),    # Mideast — red
          "AS": (170, 95, 0),     # Asia — dark amber
          "AF": (110, 70, 140),   # Africa — purple
          "OC": (15, 118, 110)}   # Oceania — teal
d.rectangle([8, 602, 1016, 624], fill=INK)
d.text((16, 607), "WHERE IT HAPPENED — 23 PINS", font=font(12, bold=True),
       fill=(248, 244, 236))
# region legend, right-aligned in the header bar (dot + label per region)
_leg_f = font(9, bold=True)
_leg_items = [("Americas", "AM"), ("Europe", "EU"), ("Mideast", "ME"),
              ("Asia", "AS"), ("Africa", "AF"), ("Oceania", "OC")]
_leg_w = sum(12 + d.textlength(t, font=_leg_f) + 10 for t, _ in _leg_items) - 10
_lx = 1016 - 8 - _leg_w
for _t, _rg in _leg_items:
    _col = REGION[_rg]
    d.ellipse([_lx, 609, _lx + 9, 618], fill=_col, outline=(255, 255, 255), width=1)
    d.text((_lx + 12, 608), _t, font=_leg_f, fill=(248, 244, 236))
    _lx += 12 + d.textlength(_t, font=_leg_f) + 10
MX, MY, MW, MH = 8, 624, 1008, 156
d.rectangle([MX, MY, MX + MW, MY + MH], fill=(178, 205, 224))
LAT0, LAT1, LNG0, LNG1 = 78, -58, -172, 192

def proj(lat, lng):
    px = MX + (lng - LNG0) / (LNG1 - LNG0) * MW
    py = MY + (LAT0 - lat) / (LAT0 - LAT1) * MH
    return px, py

def land(poly, fill=(214, 196, 160)):
    # polygons are written as (lng, lat) pairs
    d.polygon([proj(la, lo) for lo, la in poly], fill=fill)

land([(-168, 66), (-158, 58), (-140, 60), (-130, 54), (-125, 49), (-124, 40),
      (-120, 34), (-114, 29), (-108, 23), (-105, 20), (-97, 16), (-92, 15),
      (-87, 13), (-83, 9), (-79, 9), (-80, 13), (-83, 16), (-86, 16),
      (-88, 18), (-90, 21), (-91, 19), (-96, 19), (-97, 26), (-93, 30),
      (-89, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 39),
      (-70, 42), (-68, 44), (-65, 44), (-60, 47), (-55, 52), (-60, 55),
      (-64, 58), (-68, 58), (-72, 62), (-78, 62), (-85, 66), (-92, 66),
      (-95, 69), (-110, 68), (-125, 70), (-140, 70), (-155, 71), (-165, 68)])
land([(-58, 64), (-52, 60), (-44, 60), (-40, 64), (-32, 68), (-22, 70),
      (-26, 74), (-36, 76), (-50, 76), (-58, 74)])
land([(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18),
      (-70, -23), (-70, -30), (-73, -37), (-73, -44), (-74, -50), (-70, -54),
      (-66, -55), (-68, -50), (-65, -45), (-62, -40), (-58, -34), (-52, -32),
      (-48, -28), (-41, -23), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
      (-44, -2), (-50, 0), (-53, 4), (-58, 6), (-62, 9), (-68, 11),
      (-72, 12), (-76, 10)])
land([(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
      (-13, 8), (-8, 5), (-4, 5), (2, 6), (6, 4), (9, 4), (13, 9), (18, 11),
      (22, 12), (30, 11), (35, 12), (38, 18), (40, 15), (43, 12), (48, 11),
      (51, 11), (48, 7), (44, 2), (41, -2), (40, -5), (39, -10), (36, -18),
      (33, -26), (31, -29), (28, -33), (26, -34), (20, -35), (17, -32),
      (15, -27), (13, -22), (12, -18), (13, -12), (12, -6), (9, -1), (9, 4)])
land([(-10, 36), (-9, 43), (-2, 44), (-2, 48), (-1, 50), (4, 53), (8, 57),
      (10, 59), (18, 56), (21, 55), (24, 58), (21, 61), (12, 62), (5, 60),
      (5, 58), (-2, 57), (-5, 54), (-5, 50), (-2, 48), (-4, 44), (-6, 38),
      (-9, 37)])
land([(30, 36), (36, 36), (36, 42), (44, 42), (48, 44), (50, 46), (54, 47),
      (58, 48), (60, 52), (62, 55), (66, 60), (68, 64), (70, 68), (75, 72),
      (80, 73), (90, 75), (100, 77), (110, 74), (120, 73), (130, 72),
      (140, 72), (150, 70), (158, 66), (162, 60), (158, 55), (156, 52),
      (150, 59), (142, 52), (140, 46), (135, 43), (130, 42), (127, 40),
      (126, 38), (122, 38), (120, 35), (118, 32), (114, 30), (110, 28),
      (108, 22), (105, 20), (103, 16), (100, 14), (98, 10), (97, 8),
      (95, 10), (94, 16), (92, 20), (90, 22), (88, 22), (86, 20),
      (83, 18), (80, 16), (77, 14), (76, 10), (75, 12), (73, 16),
      (70, 20), (67, 24), (64, 25), (61, 25), (58, 25), (56, 26),
      (54, 27), (52, 27), (50, 29), (48, 30), (48, 33), (44, 36), (40, 36)])
land([(113, -22), (114, -30), (115, -34), (118, -35), (124, -33), (129, -32),
      (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
      (153, -32), (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
      (137, -12), (135, -12), (132, -11), (130, -13), (126, -14), (122, -17),
      (118, -20)])
# island blobs: Indonesia, Philippines, Japan, UK, NZ, Madagascar
for la, lo, rx, ry in [(0, 105, 14, 4), (-4, 120, 12, 4), (-2, 132, 8, 3),
                       (12, 122, 4, 7), (36, 139, 4, 8), (54, -2, 3, 6),
                       (-41, 172, 3, 7), (-19, 47, 4, 8)]:
    cx, cy = proj(la, lo)
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(214, 196, 160))

# pins: (story, lat, lng, dx, dy, region) — offsets where pins collide.
# The three story-2 Gulf pins (Hormuz / Bandar Abbas / Gulf of Oman, ~15 km
# apart) are collapsed into ONE pin "2" at the Strait of Hormuz; 23 pins total.
# Every pair of pin centres is >=24 px apart (verified by check script).
PINS = [(1, 55.75, 37.62, 0, 0, "EU"),      # Moscow
        (1, 47.75, 39.92, 27, 1, "EU"),     # Novoshakhtinsk
        (1, 50.45, 30.52, -15, 8, "EU"),    # Kyiv
        (1, 51.05, 31.89, -15, -21, "EU"),  # Nizhyn
        (2, 26.55, 56.25, 0, 0, "ME"),      # Hormuz (single story-2 pin)
        (16, 29.38, 47.98, -10, 0, "ME"),   # Kuwait
        (2, 16.89, 42.55, -24, 16, "ME"),   # Jazan
        (39, 24.71, 46.68, 8, 29, "ME"),    # Riyadh
        (3, 40.42, -3.70, 0, 0, "EU"),      # Spain
        (4, 25.42, 51.45, 19, 24, "ME"),    # Lusail
        (5, 25.03, 121.57, 0, 0, "AS"),     # Taiwan
        (6, 19.85, 97.10, 0, 0, "AS"),      # Mobye
        (6, 20.60, 93.19, -14, 0, "AS"),    # Mrauk-U
        (7, 34.95, 71.15, 0, 0, "AS"),      # Kunar
        (8, 31.50, 34.47, -20, 13, "ME"),   # Gaza
        (9, 61.22, -149.90, 0, 0, "AM"),    # Anchorage
        (22, -5.19, -80.63, 0, 0, "AM"),    # Piura
        (23, -13.16, -74.22, 10, 10, "AM"), # Peru helicopter crash
        (21, -6.60, 106.79, 0, 0, "AS"),    # Bogor
        (24, -4.05, 39.67, 0, 18, "AF"),    # Kenya
        (13, -43.53, 172.64, 0, 0, "OC"),   # Christchurch
        (14, 52.08, 4.31, 0, 0, "EU"),      # The Hague
        (26, 41.33, 19.82, -10, 0, "EU")]   # Tirana
for story, la, lo, dx, dy, rg in PINS:
    col = REGION[rg]
    px, py = proj(la, lo)
    qx, qy = px + dx, py + dy
    if dx or dy:
        d.line([(px, py), (qx, qy)], fill=col, width=1)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=col)
    d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=col, outline=(255, 255, 255), width=1)
    t = str(story)
    f = font(8, bold=True)
    d.text((qx, qy), t, font=f, fill=(255, 255, 255), anchor="mm")

# ================= ALSO — 28 briefs, 2 columns (y 786-950) =================
d.rectangle([8, 786, 1016, 806], fill=INK)
d.text((16, 790), "ALSO", font=font(13, bold=True), fill=(248, 244, 236))
ALSO = [(9, "TRUMP MEETS PUTIN TOMORROW — ANCHORAGE, 11:30"),
        (11, "BLACK FRIDAY ONLINE: $13.1BN, A NEW HIGH"),
        (12, "BRENTFORD THRASH MAN UTD 4-0 AT OLD TRAFFORD"),
        (14, "DUTERTE'S ICC TRIAL OPENS MONDAY 30 NOV"),
        (15, "NVIDIA IN TURMOIL AFTER HUANG EXIT"),
        (16, "2 ITALIANS KILLED IN KUWAIT DRONE ATTACK"),
        (17, "US PROPOSES 15–20% TARIFFS ON CHINA + 13 ECONOMIES"),
        (18, "KYIV CURBS WAR REPORTING; ZELENSKY HITS OUT AT TRUMP"),
        (19, "IRAN CLAIMS IT DOWNED A US SPY DRONE"),
        (20, "OPEC+ MEETS TOMORROW — 2027 QUOTAS, 13:00 GMT"),
        (23, "PERU HELICOPTER CRASH — 8 DEAD, PILOT SOLE SURVIVOR"),
        (24, "KENYA CULT LEADER GUILTY OF 123 MORE DEATHS"),
        (25, "8 BODIES FOUND ON MIGRANT BOAT OFF CANARIES"),
        (26, "ALBANIA PROTESTS TURN VIOLENT IN TIRANA"),
        (27, "S&P KEEPS FRANCE AT A+ — OUTLOOK NEGATIVE"),
        (28, "TRUMP-BACKED CRYPTO TOKEN FALLS ~50% OVERNIGHT"),
        (29, "SEOUL: KIM JONG UN MAY TRAVEL TO CHINA"),
        (30, "FRANCE: FEWER AT MARCHES AGAINST VIOLENCE ON WOMEN"),
        (31, "UN COURT REJECTS ARGENTINA'S FALKLANDS OIL CHALLENGE"),
        (32, "PRINCESS KATE — MOUNTAINS, CANCER, NEW FILM"),
        (33, "IOWA BLAST — WATER TESTS SHOW NO LEAD"),
        (34, "UN RAPPORTEUR ALBANESE REACHES MEXICO"),
        (35, "NETANYAHU OFFERS EISENKOT FIRST TURN AS PM"),
        (36, "INDIA AND DENMARK — FIVE-YEAR PLAN"),
        (37, "PENTAGON DENIES CYBERATTACK ON AIR FORCE CLOUD"),
        (38, "CHINA SHARES SURGE — SHANGHAI +3.73%"),
        (39, "SAUDIS SAY THEY DOWNED MISSILES; HOUTHIS CLAIM RIYADH"),
        (40, "US FORCES TURN BACK SUSPECTED IRANIAN DRONES OVER RAF LAKENHEATH")]
for i, (n, text) in enumerate(ALSO):
    reg(n)
    col = 0 if i < 14 else 1
    row = i if i < 14 else i - 14
    ax = 16 if col == 0 else 524
    ay = 814 + row * 10
    d.ellipse([ax, ay + 1, ax + 5, ay + 6], fill=RED)
    d.text((ax + 10, ay), "%d. %s" % (n, text), font=font(10), fill=INK)

# ================= FOOTER (y 956-1022) =================
d.line([(8, 956), (1016, 956)], fill=INK, width=2)
fy = para(d, 16, 962, 992,
          "All figures as reported 28 Nov 2026. Claims labelled as claims. "
          "Spain results, Qatar GP result and OPEC+ decision come after this "
          "edition's deadline.",
          font(11, bold=True), leading=14)
para(d, 16, fy + 2, 992,
     "Sources: BBC · Reuters · Channel News Asia · Associated Press · "
     "Agence France-Presse · ESPNcricinfo · Formula1.com · Central Election "
     "Commission (Taiwan) · US Central Command · Joint Maritime Information "
     "Center · Adobe Analytics · S&P Global · MSF · World Health "
     "Organization · United Nations.",
     font(9), fill=GREY, leading=12)

# ================= CHECK + SAVE =================
check_stories()
img.save(OUT, "PNG")
print("saved", OUT, os.path.getsize(OUT), "bytes; stories:", len(SEEN))
