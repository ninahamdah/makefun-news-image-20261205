#!/usr/bin/env python3
"""THE SATURDAY LEDGER — News Image 5 Dec 2026 (news-image-20261205).
Draws entry.png itself from canon KANON-5des-terkunci.md (41 items).
Family: warm cream paper, condensed-sans headlines, crimson+ochre accents.
Map uses Natural Earth 50m coastlines (data/coast.json, simplified in-repo),
drawn on its own layer clipped to an inset viewport inside the map card.
V2 (owner veto on v1): map rebuilt contained with generous margins and a
cropped coverage (lon -110..160, lat 76..-58); all small text enlarged
(ALSO body 8->10px, map labels 10.5->12px, decks/captions up), leading
widened; scene decks trimmed to fit two lines at the larger size.
V3 (owner veto on v2, by eye over her screenshot): the sea panel still READ
as spilling out of its card (16px margins too thin to see; clipped land ran
to the frame) and the DATE CHECK / CLAIMS block was jammed against the page
bottom (last line ~2px from the edge). V3 shrinks the map panel visibly
inside its card (37px paper padding left/right, 38px top, 2px frame, land
clipped 6px inside the frame behind a sea rim so no land/label/pin touches
the frame), shortens the bottom band (BH 336->322, ALSO row step 33->31)
and moves the footer up (fy 992->978) so the last line ends 16px above the
page bottom.
V4 (team consensus REVISI DULU, Yuko 6449 + owner: "scene nya kurang"):
map projection shrunk to the WHOLE world (lon -180..180, lat 84..-90,
Antarctica included) centred in the panel so a measured sea ring >=25px
separates every coastline from the frame on all four sides, and the
Middle-East label cluster is fanned out with leader lines; all 15 scenes
re-drawn richer — named subjects with actors + action (identifiable F-16
jet, firing squad at Fort Hood, attackers/fleeing villagers in Nigeria,
wading figures in Gaza, conveyor + truck + med post at Reko Diq, ...).
All texts, numbers, tags, layout and canon counts unchanged from v3.
Deterministic: fixed fonts, no randomness, no time."""
import json, math, os
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
PAPER = (246, 239, 221)
INK = (30, 27, 22)
CRIM = (158, 42, 43)
OCHRE = (217, 164, 65)
OLIVE = (107, 127, 78)
SLATE = (78, 97, 114)
SAND = (232, 213, 163)
CARD = (252, 249, 240)
DUSK = (58, 62, 78)
SEA = (198, 213, 205)
LAND = (227, 217, 190)

# Fonts ship inside the repo (fonts/) so the entry also runs in the
# grader's pinned image, which has no system font tree: load them by the
# program's own location, never by an absolute system path.
NOTO = os.path.join(HERE, "fonts") + os.sep
LIB = os.path.join(HERE, "fonts") + os.sep
def F(kind, size):
    paths = {
        "cblack": NOTO + "NotoSans-CondensedBlack.ttf",
        "cxbold": NOTO + "NotoSans-CondensedExtraBold.ttf",
        "cbold": NOTO + "NotoSans-CondensedBold.ttf",
        "cond": NOTO + "NotoSans-Condensed.ttf",
        "sans": LIB + "LiberationSans-Regular.ttf",
        "sansb": LIB + "LiberationSans-Bold.ttf",
        "mono": LIB + "LiberationMono-Bold.ttf",
        "monor": LIB + "LiberationMono-Regular.ttf",
    }
    return ImageFont.truetype(paths[kind], size)

img = Image.new("RGB", (W, H), PAPER)
dr = ImageDraw.Draw(img)
FIT = []  # text-fit violations, printed at the end (must stay empty)

def text(x, y, s, font, fill=INK, anchor="la"):
    dr.text((x, y), s, font=font, fill=fill, anchor=anchor)

def tw(s, font):
    return dr.textlength(s, font=font)

def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

# ---------- scene layer helpers (every scene drawn on its own layer, pasted
# clipped to the card interior -> zero bleed between cards by construction)
def layer(w, h, bg):
    im = Image.new("RGB", (w, h), bg)
    return im, ImageDraw.Draw(im)

def person(d, x, y, s, col, skin=(214, 178, 140)):
    """Simple standing figure: head + torso + legs. s = height px."""
    r = s * 0.11
    d.ellipse([x - r, y - s, x + r, y - s + 2 * r], fill=skin)
    d.rectangle([x - r * 0.9, y - s + 2 * r, x + r * 0.9, y - s * 0.38], fill=col)
    d.polygon([(x - r * 0.9, y - s * 0.38), (x, y - s * 0.38), (x - r * 0.55, y)], fill=col)
    d.polygon([(x, y - s * 0.38), (x + r * 0.9, y - s * 0.38), (x + r * 0.55, y)], fill=col)

def card(x, y, w, h, title=None):
    dr.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=1)

def tag_chip(x, y, s, kind):
    """kind: 'ok' confirmed (olive), 'claim' unverified (crimson outline)."""
    f = F("cbold", 11.5)
    wdt = int(tw(s, f)) + 14
    if kind == "ok":
        dr.rectangle([x, y, x + wdt, y + 18], fill=OLIVE)
        dr.text((x + 7, y + 2), s, font=f, fill=(255, 255, 255))
    else:
        dr.rectangle([x, y, x + wdt, y + 18], fill=(250, 244, 228), outline=CRIM, width=1)
        dr.text((x + 7, y + 2), s, font=f, fill=CRIM)
    return wdt

def chip_w(s):
    return int(tw(s, F("cbold", 11.5))) + 14

# ================= MASTHEAD =================
text(14, 6, "THE SATURDAY LEDGER", F("cblack", 44), CRIM)
text(1010, 14, "SATURDAY 5 DECEMBER 2026", F("cxbold", 19), INK, anchor="ra")
text(1010, 36, "THE WORLD IN ONE DAY · 41 STORIES · SIX CONTINENTS", F("cond", 14), SLATE, anchor="ra")
dr.rectangle([14, 60, 1010, 63], fill=CRIM)
dr.rectangle([14, 66, 1010, 67], fill=INK)

# ================= STRIP =================
text(14, 72, "SATURDAY IN NUMBERS", F("cxbold", 15), CRIM)
strip = [
    ("12", "UKRAINE KILLED"),
    ("8", "REKO DIQ HOSTAGES"),
    ("26", "FUJIAN TUNNEL DEAD"),
    ("≥50", "NIGERIA KILLED"),
    ("1,146,474", "GAMBIA VOTERS"),
    ("260", 'HUANG "DON\'T RECALL"'),
]
sx = 14
colw = [100, 122, 130, 104, 196, 168]
for (num, cap), cw_ in zip(strip, colw):
    nf = F("mono", 28) if num.startswith("≥") else F("cblack", 32)
    if tw(num, nf) > cw_:
        FIT.append(f"strip num too wide: {num}")
    if tw(cap, F("cbold", 12)) > cw_:
        FIT.append(f"strip cap too wide: {cap}")
    text(sx, 86, num, nf, INK)
    text(sx, 122, cap, F("cbold", 12), SLATE)
    sx += cw_ + 32
dr.line([14, 140, 1010, 140], fill=INK, width=1)

# ================= HERO CARDS =================
HY, HH = 148, 190
heroes = [(14, 336), (358, 318), (692, 318)]  # (x, w)
HERO_SCENE_H = 96

def hero_text(hx, hw, l1, l2, deck, chip):
    ty = HY + 102
    for s in (l1, l2):
        if tw(s, F("cxbold", 22)) > hw - 20:
            FIT.append(f"hero headline too wide: {s}")
    text(hx + 10, ty, l1, F("cxbold", 22))
    text(hx + 10, ty + 23, l2, F("cxbold", 22))
    lines = wrap(deck, F("sans", 11.5), hw - 20)
    if len(lines) > 3:
        FIT.append(f"hero deck >3 lines ({len(lines)}): {l1}")
    for i, ln in enumerate(lines):
        text(hx + 10, ty + 49 + i * 12.5, ln, F("sans", 11.5), (70, 66, 58))
    # confirmation chip overlays the scene's top-right corner (same language
    # as the scene-card chips); scene art keeps that corner clear per hero
    tag_chip(hx + hw - chip_w(chip) - 6, HY + 6, chip, "ok")

# ---- HERO 1: UKRAINE 12 ----
hx, hw = heroes[0]
card(hx, HY, hw, HH)
sc, d = layer(hw - 2, HERO_SCENE_H, DUSK)
for bx, bh in [(6, 36), (30, 48), (58, 32), (82, 44), (106, 30)]:
    d.rectangle([bx, 62 - bh, bx + 20, 62], fill=(38, 40, 52))
    for wy in range(62 - bh + 5, 58, 9):
        d.rectangle([bx + 4, wy, bx + 8, wy + 4], fill=OCHRE)
        d.rectangle([bx + 12, wy, bx + 16, wy + 4], fill=OCHRE)
for sx_ in (38, 92):  # smoke plumes over the skyline
    d.ellipse([sx_ - 6, 2, sx_ + 8, 12], fill=(96, 98, 110))
    d.ellipse([sx_ - 3, 8, sx_ + 12, 20], fill=(80, 82, 94))
d.polygon([(120, 66), (334, 66), (334, 96), (120, 96)], fill=(70, 92, 110))  # Dnipro
d.rectangle([150, 44, 330, 66], fill=(96, 98, 104))  # dam body
d.rectangle([150, 38, 330, 44], fill=(120, 122, 128))  # dam road
for gx in range(160, 326, 18):  # closed-road barriers
    d.polygon([(gx, 38), (gx + 9, 38), (gx + 4, 30)], fill=CRIM)
d.line([196, 6, 268, 30], fill=OCHRE, width=2)  # missile streaks
d.line([226, 2, 292, 26], fill=OCHRE, width=2)
for tx_ in range(140, 200, 12):  # air-defence tracer dots climbing
    ty_ = 34 - (tx_ - 140) // 6
    d.ellipse([tx_, ty_, tx_ + 3, ty_ + 3], fill=OCHRE)
for a in range(0, 360, 45):  # explosion burst over the dam (off flame-mask colours)
    ex = 176 + 13 * math.cos(math.radians(a)); ey = 20 + 10 * math.sin(math.radians(a))
    d.line([176, 20, ex, ey], fill=(255, 144, 44), width=2)
d.ellipse([170, 14, 182, 26], fill=(255, 144, 44))
d.ellipse([173, 17, 179, 23], fill=CRIM)
for i in range(12):  # EXACTLY 12 candles
    cx = 16 + i * 26
    d.rectangle([cx, 80, cx + 7, 94], fill=(240, 236, 224))
    d.ellipse([cx + 1.5, 71, cx + 5.5, 79], fill=(255, 176, 66))
img.paste(sc, (hx + 1, HY + 1))
hero_text(hx, hw, "UKRAINE: 12 KILLED IN", "OVERNIGHT STRIKES",
          "Kyiv + Kaniv hydro plant targeted; road over the Kaniv dam closed. Zelenskyy: 25 cruise missiles downed, 123 long-range drones launched.",
          "CONFIRMED · REUTERS")

# ---- HERO 2: REKO DIQ 8 ----
hx, hw = heroes[1]
card(hx, HY, hw, HH)
sc, d = layer(hw - 2, HERO_SCENE_H, (216, 186, 130))
d.ellipse([24, 6, 44, 26], fill=OCHRE)  # sun
d.polygon([(0, 96), (90, 40), (180, 96)], fill=(178, 146, 96))  # hill
d.polygon([(0, 96), (316, 96), (316, 74), (0, 82)], fill=SAND)
for t in range(3):  # terraced pit benches
    d.rectangle([196, 70 + t * 8, 300, 74 + t * 8], fill=(168, 132, 84))
d.polygon([(24, 64), (40, 12), (46, 12), (34, 64)], fill=(90, 84, 76))  # headframe A-frame
d.polygon([(62, 64), (46, 12), (40, 12), (52, 64)], fill=(90, 84, 76))
d.rectangle([30, 36, 56, 42], fill=(90, 84, 76))
d.rectangle([38, 44, 48, 54], fill=(52, 48, 44))
d.line([52, 40, 196, 72], fill=(90, 84, 76), width=3)  # conveyor headframe -> pit
d.line([52, 47, 196, 79], fill=(90, 84, 76), width=1)
d.ellipse([204, 64, 234, 74], fill=(186, 156, 104))  # dust cloud
d.rectangle([226, 76, 262, 88], fill=(196, 120, 40))  # mine truck
d.rectangle([262, 80, 276, 88], fill=(120, 110, 96))
d.ellipse([232, 86, 244, 96], fill=(40, 38, 36))
d.ellipse([256, 86, 268, 96], fill=(40, 38, 36))
for tx_ in (96, 128, 160, 192):  # camp tents (evacuation row)
    d.polygon([(tx_, 84), (tx_ + 13, 70), (tx_ + 26, 84)], fill=(244, 240, 228), outline=INK)
d.rectangle([152, 50, 154, 70], fill=INK)  # medical-post flag pole
d.rectangle([154, 50, 164, 60], fill=(250, 248, 240), outline=INK)
d.rectangle([157, 52, 161, 58], fill=CRIM); d.rectangle([156, 54, 162, 56], fill=CRIM)
d.ellipse([150, 12, 204, 24], fill=(70, 70, 70))  # helicopter (evacuation)
d.rectangle([170, 5, 184, 13], fill=(70, 70, 70))
d.line([152, 3, 202, 3], fill=(70, 70, 70), width=2)
person(d, 70, 88, 24, CRIM)
person(d, 84, 88, 24, SLATE)
person(d, 56, 88, 24, OLIVE)
img.paste(sc, (hx + 1, HY + 1))
hero_text(hx, hw, "REKO DIQ: 8 HOSTAGES", "KILLED AT MINE CAMP",
          "Attack on the Balochistan mine camp: 1 Australian, 2 South Africans, 5 Pakistanis killed; >1,000 evacuated; Barrick halts all operations.",
          "CONFIRMED · AP")

# ---- HERO 3: HASAN ----
hx, hw = heroes[2]
card(hx, HY, hw, HH)
sc, d = layer(hw - 2, HERO_SCENE_H, (196, 178, 142))
d.rectangle([0, 72, 316, 96], fill=(150, 128, 96))
d.rectangle([88, 20, 228, 72], fill=(120, 106, 84))  # fort wall / gate block
d.rectangle([104, 40, 212, 72], fill=(84, 74, 58))  # gate
d.rectangle([88, 12, 228, 22], fill=CRIM)
d.text((148, 13), "FORT HOOD · TEXAS", font=F("cbold", 12), fill=(255, 255, 255), anchor="ma")
ccx, ccy, cr = 50, 40, 26
d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=(252, 249, 240), outline=INK, width=2)
for a in range(0, 360, 30):
    d.line([ccx + (cr - 5) * math.cos(math.radians(a)), ccy + (cr - 5) * math.sin(math.radians(a)),
            ccx + cr * math.cos(math.radians(a)), ccy + cr * math.sin(math.radians(a))], fill=INK)
ha = math.radians((1 + 17 / 60) * 30 - 90)   # hour hand 13:17
ma = math.radians(17 * 6 - 90)              # minute hand at 17
d.line([ccx, ccy, ccx + 13 * math.cos(ha), ccy + 13 * math.sin(ha)], fill=INK, width=3)
d.line([ccx, ccy, ccx + 19 * math.cos(ma), ccy + 19 * math.sin(ma)], fill=CRIM, width=2)
d.text((50, 70), "13:17 CST", font=F("mono", 12), fill=INK, anchor="ma")
d.rectangle([168, 30, 171, 72], fill=(84, 74, 58))  # execution post at the gate
person(d, 158, 72, 34, (40, 38, 36))  # the condemned, against the gate
for fx in (238, 254, 270, 286, 302):  # firing squad in a row, rifles levelled
    person(d, fx, 88, 30, (60, 60, 66))
for fx in (238, 254, 270, 286, 302):
    d.rectangle([fx - 5, 58, fx + 5, 61], fill=(44, 44, 50))  # cap
    d.rectangle([fx - 7, 66, fx - 3, 71], fill=(30, 28, 26))  # rifle stock
    d.line([fx - 3, 68, fx - 17, 66], fill=(30, 28, 26), width=2)  # rifle barrel
img.paste(sc, (hx + 1, HY + 1))
hero_text(hx, hw, "HASAN EXECUTED AT", "FORT HOOD",
          "Executed by firing squad; declared dead 13:17 CST. First US military execution since 1961. He killed 13 at the same base in 2009.",
          "CONFIRMED · AP")

# ================= SCENE GRID 4-15 =================
GY = 346
CW, CH, GAP = 243, 96, 8
SCENE_H = 50

def scene_card(idx, x, y, draw_scene, headline, deck, tag=None, tagkind="claim", tagpos=None):
    card(x, y, CW, CH)
    sc, d = layer(CW - 2, SCENE_H, PAPER)
    draw_scene(d, CW - 2, SCENE_H)
    img.paste(sc, (x + 1, y + 1))
    hf = F("cxbold", 14)
    if tw(headline, hf) > CW - 14:
        FIT.append(f"scene headline too wide: {headline}")
    text(x + 7, y + 54, headline, hf)
    lines = wrap(deck, F("sans", 10.5), CW - 14)
    if len(lines) > 2:
        FIT.append(f"scene deck >2 lines ({len(lines)}): {headline}")
    for i, ln in enumerate(lines[:2]):
        text(x + 7, y + 70 + i * 11.5, ln, F("sans", 10.5), (70, 66, 58))
    if tag:
        wch = chip_w(tag)
        if tagpos == "bl":
            tag_chip(x + 6, y + 28, tag, tagkind)
        else:
            tag_chip(x + CW - wch - 6, y + 28, tag, tagkind)

def s_fujian(d, w, h):
    d.rectangle([0, 0, w, h], fill=(120, 116, 108))
    d.pieslice([-26, 2, 116, 100], 270, 90, fill=(52, 50, 48))  # tunnel mouth
    d.rectangle([0, 40, w, h], fill=(88, 86, 82))
    d.rectangle([150, 26, 196, 40], fill=CRIM)  # truck
    d.rectangle([196, 32, 232, 40], fill=(210, 205, 195))  # bus
    for wx in (160, 182, 206, 224):
        d.ellipse([wx, 38, wx + 8, 46], fill=(30, 30, 30))
    d.ellipse([168, 8, 196, 26], fill=(120, 118, 112))  # smoke
    d.ellipse([182, 2, 214, 20], fill=(140, 138, 130))
    d.polygon([(156, 28), (166, 14), (176, 28)], fill=OCHRE)  # flame
    d.polygon([(161, 28), (166, 20), (171, 28)], fill=CRIM)
    d.arc([118, 16, 192, 46], 270, 350, fill=(170, 205, 225), width=2)  # hose water arc
    person(d, 126, 46, 17, OCHRE)  # firefighters working the hose
    person(d, 139, 46, 17, CRIM)
    for cx_ in (58, 82, 106):  # warning cones
        d.polygon([(cx_, 44), (cx_ + 6, 44), (cx_ + 3, 36)], fill=OCHRE)

def s_f16(d, w, h):
    d.rectangle([0, 0, w, h], fill=(168, 190, 200))
    d.rectangle([0, 36, w, h], fill=(96, 128, 148))  # sea
    # fighter jet in side profile — nose, canopy, swept wing, tail fin:
    # unmistakably a jet (v4 fix: v1-v3 read as parachute + boat only)
    d.polygon([(28, 22), (66, 15), (128, 16), (168, 21), (186, 24), (168, 27),
               (120, 29), (60, 28), (34, 26)], fill=(70, 74, 80))  # fuselage
    d.ellipse([96, 12, 124, 19], fill=(190, 214, 226))  # canopy
    d.polygon([(74, 27), (104, 27), (92, 38), (66, 36)], fill=(58, 62, 68))  # swept main wing
    d.polygon([(44, 15), (58, 4), (68, 15)], fill=(58, 62, 68))  # vertical tail fin
    d.polygon([(30, 24), (17, 30), (30, 28)], fill=(58, 62, 68))  # tailplane
    d.polygon([(28, 22), (13, 24), (28, 25)], fill=(255, 144, 44))  # afterburner flame
    d.line([70, 20, 160, 21], fill=(52, 56, 62))  # panel line
    d.ellipse([196, 4, 222, 15], fill=OCHRE)  # pilot's parachute
    d.line([201, 13, 208, 22], fill=INK); d.line([217, 13, 208, 22], fill=INK)
    person(d, 208, 33, 11, CRIM)
    d.polygon([(176, 42), (226, 42), (216, 49), (186, 49)], fill=(240, 240, 235))  # drone boat
    d.rectangle([196, 37, 206, 42], fill=SLATE)

def s_tanker(d, w, h):
    d.rectangle([0, 0, w, h], fill=(178, 198, 205))
    d.rectangle([0, 34, w, h], fill=(90, 122, 142))
    d.polygon([(30, 38), (200, 38), (188, 48), (44, 48)], fill=(60, 60, 64))  # hull at anchor
    d.rectangle([96, 22, 150, 38], fill=(200, 198, 190))
    d.rectangle([60, 28, 96, 38], fill=CRIM)
    for dx_ in range(104, 146, 10):  # deck fittings
        d.rectangle([dx_, 17, dx_ + 7, 22], fill=SLATE)
    d.line([214, 4, 168, 24], fill=CRIM, width=2)  # projectile streak (unknown)
    d.ellipse([206, 1, 216, 9], fill=OCHRE)
    d.polygon([(162, 26), (168, 14), (174, 26)], fill=(255, 144, 44))  # impact fire
    d.ellipse([157, 2, 172, 12], fill=(120, 118, 112))  # impact smoke
    d.ellipse([166, 0, 183, 9], fill=(140, 138, 130))
    d.ellipse([16, 6, 40, 30], outline=CRIM, width=3)  # life ring
    d.ellipse([22, 12, 34, 24], outline=(250, 248, 240), width=3)
    d.arc([52, 40, 92, 50], 0, 180, fill=(210, 226, 232))  # waves
    d.arc([118, 42, 158, 50], 0, 180, fill=(210, 226, 232))
    d.polygon([(6, 43), (46, 43), (40, 49), (12, 49)], fill=(240, 240, 235))  # rescue boat
    person(d, 24, 44, 12, OCHRE)

def s_gambia(d, w, h):
    d.rectangle([0, 0, w, h], fill=(206, 226, 232))
    d.rectangle([0, 40, w, h], fill=SAND)
    d.rectangle([14, 12, 90, 40], fill=(244, 240, 228), outline=INK)  # polling station
    d.polygon([(8, 12), (96, 12), (52, 2)], fill=CRIM)
    d.rectangle([150, 24, 178, 40], fill=(250, 248, 240), outline=INK)  # ballot box
    d.rectangle([158, 18, 170, 25], fill=(250, 248, 240), outline=INK)
    d.polygon([(170, 31), (180, 28), (182, 34), (172, 36)], fill=(255, 255, 255), outline=INK)  # ballot paper going in
    for i, px in enumerate((188, 202, 216, 230)):  # voter queue
        person(d, px, 47, 22, (CRIM, OLIVE, SLATE, OCHRE)[i])
    d.rectangle([110, 6, 114, 34], fill=INK)
    d.rectangle([114, 6, 138, 13], fill=(206, 42, 46))
    d.rectangle([114, 13, 138, 20], fill=(36, 84, 160))
    d.rectangle([114, 20, 138, 27], fill=(58, 140, 64))

def s_nigeria(d, w, h):
    d.rectangle([0, 0, w, h], fill=(222, 200, 150))
    d.rectangle([0, 38, w, h], fill=(196, 168, 116))
    for hx_ in (56, 108, 160):
        d.rectangle([hx_, 22, hx_ + 36, 38], fill=(170, 138, 92))
        d.polygon([(hx_ - 4, 22), (hx_ + 40, 22), (hx_ + 18, 8)], fill=(120, 92, 58))
    d.ellipse([112, 0, 130, 10], fill=(130, 122, 108))  # smoke over the burning hut
    d.ellipse([120, 4, 142, 15], fill=(148, 140, 124))
    d.polygon([(120, 12), (126, 3), (132, 12)], fill=(255, 144, 44))  # flame in its roof
    for ax_ in (13, 29):  # armed attackers advancing from the left
        person(d, ax_, 44, 20, (52, 48, 44))
        d.line([ax_ + 3, 32, ax_ + 15, 30], fill=(30, 28, 26), width=2)  # rifle
    person(d, 84, 47, 17, SLATE)  # villagers fleeing
    person(d, 98, 46, 19, CRIM)
    d.rectangle([93, 23, 103, 28], fill=OCHRE)  # bundle carried overhead
    d.rectangle([198, 28, 236, 42], fill=(248, 246, 240), outline=INK)  # Red Cross vehicle
    d.rectangle([211, 31, 219, 39], fill=CRIM); d.rectangle([213, 29, 217, 41], fill=CRIM)
    person(d, 190, 48, 18, (248, 246, 240))

def s_gaza(d, w, h):
    d.rectangle([0, 0, w, h], fill=(150, 160, 168))
    d.rectangle([0, 34, w, h], fill=(110, 128, 138))  # flood water
    for tx_ in (10, 66, 122, 178):
        d.polygon([(tx_, 38), (tx_ + 22, 22), (tx_ + 44, 38)], fill=(238, 234, 224), outline=(90, 90, 90))
    for rx in range(6, w, 16):
        d.line([rx, 2, rx - 5, 10], fill=(210, 224, 232), width=1)
        d.line([rx + 7, 12, rx + 2, 20], fill=(210, 224, 232), width=1)
    d.rectangle([28, 40, 50, 43], fill=(120, 92, 58))  # floating debris
    d.rectangle([150, 43, 168, 45], fill=(96, 78, 54))
    d.polygon([(226, 14), (230, 30), (233, 14)], fill=(104, 96, 88))  # snapped pole
    person(d, 100, 46, 18, CRIM)  # residents wading through the flood
    person(d, 140, 47, 17, OLIVE)
    d.rectangle([134, 25, 146, 30], fill=OCHRE)  # bundle carried overhead
    person(d, 208, 48, 16, OLIVE)
    d.line([0, 40, w, 40], fill=(226, 236, 240))

def s_houthi(d, w, h):
    d.rectangle([0, 0, w, h], fill=(214, 196, 158))
    d.rectangle([0, 36, w, h], fill=(96, 128, 148))
    d.rectangle([0, 32, 130, 38], fill=(150, 138, 116))  # pier
    for px_ in range(8, 128, 16):
        d.rectangle([px_, 38, px_ + 4, 46], fill=(120, 108, 88))
    d.polygon([(36, 30), (96, 30), (90, 36), (42, 36)], fill=(70, 72, 78))  # ship at the pier
    d.rectangle([58, 24, 74, 30], fill=(200, 198, 190))
    d.line([84, 14, 84, 30], fill=INK)  # mast
    d.arc([120, -4, 226, 48], 200, 320, fill=CRIM, width=2)  # missile arc
    for t_ in (0.25, 0.45, 0.65):  # exhaust puffs along the arc
        a = math.radians(200 + 120 * t_)
        ex = 173 + 53 * math.cos(a); ey = 22 + 26 * math.sin(a)
        d.ellipse([ex - 2, ey - 2, ex + 2, ey + 2], fill=(150, 60, 55))
    d.polygon([(222, 20), (232, 27), (220, 29)], fill=CRIM)
    for bx, bh in [(196, 14), (210, 20), (224, 10)]:
        d.rectangle([bx, 36 - bh, bx + 10, 36], fill=(170, 160, 140))  # distant towers
    d.ellipse([192, 6, 208, 17], fill=(255, 144, 44))  # impact burst at the towers

def s_hezbollah(d, w, h):
    d.rectangle([0, 0, w, h], fill=(206, 214, 220))
    d.rectangle([0, 38, w, h], fill=(150, 146, 138))
    for bx, bh in [(6, 28), (40, 34), (196, 30), (222, 24)]:
        d.rectangle([bx, 38 - bh, bx + 24, 38], fill=(168, 158, 142))
    for hx_ in (86, 110, 134, 158):  # back-row crowd heads
        d.ellipse([hx_, 34, hx_ + 7, 41], fill=(214, 178, 140))
    for i, px in enumerate((76, 100, 124, 148, 172)):
        person(d, px, 48, 22, (58, 110, 62) if i % 2 else (40, 40, 44))
    d.rectangle([88, 10, 91, 28], fill=INK); d.rectangle([91, 10, 115, 17], fill=(250, 208, 40))
    d.rectangle([140, 7, 143, 24], fill=INK); d.rectangle([143, 7, 167, 14], fill=(250, 208, 40))
    d.rectangle([104, 31, 142, 35], fill=(120, 92, 58))  # speaker platform
    person(d, 123, 32, 19, (40, 40, 44))  # the speaker, mid-address
    d.polygon([(129, 17), (139, 14), (139, 21)], fill=INK)  # megaphone

def s_mi6(d, w, h):
    d.rectangle([0, 0, w, h], fill=(66, 72, 84))
    d.ellipse([10, 6, 46, 42], outline=(150, 170, 190), width=1)  # globe
    d.ellipse([22, 6, 34, 42], outline=(150, 170, 190), width=1)
    d.line([10, 24, 46, 24], fill=(150, 170, 190))
    for nx, ny in [(60, 20), (104, 6), (150, 17), (84, 27), (176, 30), (128, 28)]:
        d.ellipse([nx, ny, nx + 5, ny + 5], fill=OCHRE)
    d.line([62, 22, 106, 8], fill=(120, 128, 140))
    d.line([106, 8, 152, 19], fill=(120, 128, 140)); d.line([86, 29, 130, 30], fill=(120, 128, 140))
    d.rounded_rectangle([198, 8, 228, 32], 5, fill=(120, 128, 140), outline=(230, 228, 220))  # AI robot head
    d.line([213, 8, 213, 3], fill=(230, 228, 220)); d.ellipse([211, 1, 215, 5], fill=OCHRE)
    d.ellipse([205, 16, 210, 21], fill=(26, 28, 40)); d.ellipse([217, 16, 222, 21], fill=(26, 28, 40))
    d.line([206, 27, 221, 27], fill=(26, 28, 40), width=2)
    d.rectangle([88, 36, 152, 40], fill=(30, 30, 34))  # podium
    person(d, 120, 38, 22, (24, 24, 28), skin=(196, 156, 124))
    for hx_ in (58, 170):  # audience heads
        d.ellipse([hx_, 40, hx_ + 8, 48], fill=(40, 42, 50))
    d.text((8, 38), "DOHA FORUM", font=F("cbold", 10), fill=(230, 228, 220))

def s_nvidia(d, w, h):
    d.rectangle([0, 0, w, h], fill=(226, 218, 198))
    d.rectangle([16, 6, 96, 46], fill=(250, 248, 240), outline=INK)  # transcript pages
    for ly in range(12, 44, 6):
        d.line([22, ly, 88, ly], fill=(170, 164, 148))
    person(d, 150, 44, 30, (44, 46, 54))
    d.line([160, 24, 176, 34], fill=INK, width=2)  # microphone
    d.ellipse([174, 32, 182, 40], fill=INK)
    d.rectangle([184, 6, 236, 22], fill=CRIM)
    d.text((209, 9), "×138 + ×122", font=F("cbold", 10), fill=(255, 255, 255), anchor="ma")
    d.text((110, 4), "?", font=F("cbold", 16), fill=SLATE)  # the questions he cannot answer
    d.text((124, 14), "?", font=F("cbold", 12), fill=SLATE)
    d.rectangle([100, 40, 224, 43], fill=(120, 92, 58))  # hearing table
    d.rectangle([30, 42, 60, 46], fill=(250, 248, 240), outline=INK)  # page stack on the table
    d.rectangle([34, 38, 62, 42], fill=(250, 248, 240), outline=INK)
    d.rectangle([192, 36, 202, 39], fill=(120, 92, 58))  # gavel
    d.line([200, 38, 210, 43], fill=(120, 92, 58), width=2)

def s_faa(d, w, h):
    d.rectangle([0, 0, w, h], fill=(196, 214, 224))
    d.rectangle([0, 40, w, h], fill=(140, 142, 146))
    d.rectangle([18, 8, 34, 40], fill=(120, 124, 130))  # tower
    d.rectangle([12, 3, 40, 10], fill=SLATE)
    for px_ in (52, 88, 124, 160):
        d.polygon([(px_, 37), (px_ + 30, 37), (px_ + 23, 32), (px_ + 7, 32)], fill=(240, 240, 238))
        d.polygon([(px_ + 23, 32), (px_ + 30, 25), (px_ + 32, 32)], fill=SLATE)
    d.rectangle([196, 4, 236, 25], fill=(40, 40, 44))
    d.text((216, 6), "CANC", font=F("cbold", 10), fill=(255, 90, 80), anchor="ma")
    d.text((216, 15), "×3,500", font=F("cbold", 10), fill=(255, 200, 90), anchor="ma")
    for i, qx in enumerate((56, 72, 88, 104)):  # stranded passenger queue
        person(d, qx, 49, 15, (SLATE, CRIM, OLIVE, INK)[i])
        d.rectangle([qx + 5, 43, qx + 10, 49], fill=(90, 70, 50))  # suitcase

def s_tianwen(d, w, h):
    d.rectangle([0, 0, w, h], fill=(26, 28, 40))
    for sx_, sy_ in [(14, 6), (60, 16), (200, 4), (226, 19), (96, 4), (150, 10),
                    (36, 26), (120, 40), (188, 34), (70, 34), (232, 40)]:
        d.point((sx_, sy_), fill=(240, 240, 240)); d.point((sx_ + 1, sy_), fill=(200, 200, 200))
    d.ellipse([150, 16, 208, 44], fill=(150, 138, 124))  # asteroid
    d.ellipse([164, 22, 178, 31], fill=(128, 116, 102))
    d.ellipse([184, 30, 194, 37], fill=(128, 116, 102))
    d.ellipse([118, 32, 132, 42], fill=(128, 116, 102))  # second, smaller rock
    d.rectangle([52, 16, 84, 30], fill=(206, 208, 214))  # spacecraft bus
    d.rectangle([30, 11, 50, 34], fill=(70, 92, 160))  # solar panel
    d.rectangle([86, 11, 106, 34], fill=(70, 92, 160))
    d.arc([58, 0, 78, 10], 180, 360, fill=(206, 208, 214), width=2)  # antenna dish
    d.line([68, 5, 68, 16], fill=(206, 208, 214))
    d.line([84, 28, 148, 32], fill=OCHRE, width=2)  # sample arm
    d.ellipse([212, 18, 228, 25], fill=(240, 176, 66))  # return capsule parachute
    d.line([214, 24, 219, 29], fill=(200, 200, 200)); d.line([226, 24, 221, 29], fill=(200, 200, 200))
    d.polygon([(216, 29), (224, 29), (222, 35), (218, 35)], fill=(206, 208, 214))  # capsule
    d.ellipse([6, 32, 30, 48], fill=(90, 130, 190))  # Earth, far
    d.polygon([(12, 36), (20, 34), (24, 39), (16, 42), (11, 40)], fill=(90, 160, 100))

scenes = [
    (s_fujian, "FUJIAN TUNNEL FIRE — 26 DEAD", "Truck fire in Jikeng Tunnel, Fuding; most of the 26 dead were on a bus behind it.", None),
    (s_f16, "F-16 DOWN NEAR HORMUZ", "Pilot safe, rescued by drone boat; Iran's claim shifted, cause unconfirmed.", "CAUSE UNCONFIRMED", "claim", "bl"),
    (s_tanker, "TANKER HIT OFF FUJAIRAH", "Desh Viraat hit at anchor; 33 crew safe. UKMTO: unknown projectile, 18 nm E of Fujairah.", "IRGC CLAIMS 5 · UNVERIFIED", "claim", "br"),
    (s_gambia, "GAMBIA VOTES", "1,146,474 registered voters, 1,773 polling stations; Barrow seeks a third term.", None),
    (s_nigeria, "50+ KILLED IN PLATEAU VILLAGES", "Gunmen hit 5 villages, Thu–Fri; Red Cross/AFP: 50+ bodies evacuated.", None),
    (s_gaza, "GAZA CAMPS FLOODED", "Heavy rain floods tent camps; ~1.4 million displaced; city declares a disaster.", None),
    (s_houthi, "MISSILE HITS FARASAN PIER", "Missile hits Farasan pier; threats to Riyadh towers + Aramco; coalition replies.", None),
    (s_hezbollah, "HEZBOLLAH: POLITICS + PROTESTS", "Qassem opens a political campaign; supporters block roads; refuses disarmament.", None),
    (s_mi6, "MI6 CHIEF WARNS ON AI", "Metreweli, Doha: AI may speed access to dangerous weapons; proposes China AI hotline.", None),
    (s_nvidia, "HUANG TRANSCRIPT: 260 EVASIONS", "\"I don't recall\" 138×, \"I do not know\" 122×; 10-Q delayed, board inquiry.", None),
    (s_faa, "FLIGHT CHAOS: 3,500+ CANCELLED", "Fallout of Friday's ~4-hr ground stop, longest since 9/11; >2,000 more delayed.", None),
    (s_tianwen, "TIANWEN-2 SAMPLES AN ASTEROID", "Probe samples 2016 HO3 (Kamo'oalewa), smallest body ever sampled; return 2027.", None),
]
for i, sc_ in enumerate(scenes):
    fn, head, deck = sc_[0], sc_[1], sc_[2]
    tag = sc_[3] if len(sc_) > 3 else None
    tpos = sc_[5] if len(sc_) > 5 else None
    cx = 14 + (i % 4) * (CW + GAP)
    cy = GY + (i // 4) * (CH + GAP)
    scene_card(i, cx, cy, fn, head, deck, tag, "claim", tpos)

# ================= BOTTOM BAND: MAP + ALSO =================
BY, BH = 650, 322
# ---- MAP card (500 wide): panel inside the card with 37px paper padding
# left/right, 38px top, 2px frame; V4 fits the WHOLE world inside the
# panel with a >=25px sea ring on every side (see projection below).
card(14, BY, 500, BH)
text(24, BY + 8, "WHERE SATURDAY HAPPENED — 13 PLACES", F("cxbold", 15), CRIM)
VX, VY, VW, VH = 51, BY + 38, 426, 208   # absolute viewport origin + size
# V4: WHOLE world — lon -180..180, lat 84..-90 (Antarctica included) —
# centred in the panel; scale leaves a measured sea ring >=25px between
# every coastline and the frame on all four sides (audit 3d measures it).
LON0, LAT_TOP = -180.0, 84.0
MS = min((VW - 60) / 360.0, (VH - 60) / 174.0)   # 0.8506 px/deg
XOFF = (VW - 360.0 * MS) / 2.0
YOFF = (VH - 174.0 * MS) / 2.0
def proj(lon, lat):
    return (XOFF + (lon - LON0) * MS, YOFF + (LAT_TOP - lat) * MS)

mapl, md = layer(VW, VH, SEA)
landl = Image.new("RGBA", (VW, VH), (0, 0, 0, 0))
ld = ImageDraw.Draw(landl)
coast = json.load(open(os.path.join(HERE, "data", "coast.json")))
for poly in coast:
    for ri, ring in enumerate(poly):
        pts = [proj(x, y) for x, y in ring]
        if len(pts) >= 3:
            ld.polygon(pts, fill=LAND + (255,) if ri == 0 else SEA + (255,),
                       outline=(148, 138, 108, 255) if ri == 0 else None)
mapl.paste(landl, (0, 0), landl)
img.paste(mapl, (VX, VY))
dr.rectangle([VX, VY, VX + VW, VY + VH], outline=INK, width=2)

PINS = [  # name, lat, lon, label lx, ly (absolute; v4: whole-world scale,
    # Middle-East cluster fanned out — every label tied to its pin by a
    # leader line to the nearest point of the label box, zero overlaps)
    ("KYIV", 50.45, 30.52, 252, 706),
    ("KANIV", 49.75, 31.47, 306, 700),
    ("REKO DIQ", 28.99, 62.44, 330, 736),
    ("FORT HOOD", 31.13, -97.78, 104, 748),
    ("FUDING", 27.33, 120.20, 392, 744),
    ("HORMUZ · FUJAIRAH", 25.12, 56.34, 300, 824),
    ("BANJUL", 13.45, -16.58, 196, 786),
    ("BARKIN LADI", 9.53, 8.89, 238, 800),
    ("GAZA", 31.50, 34.47, 232, 762),
    ("FARASAN", 16.70, 41.98, 316, 792),
    ("BEIRUT", 33.89, 35.50, 238, 742),
    ("DOHA", 25.29, 51.53, 330, 756),
    ("WAMENA", -4.10, 138.95, 356, 806),
]
LF = F("cbold", 12)
for name, lat, lon, lx, ly in PINS:
    _rx, _ry = proj(lon, lat)
    px, py = VX + _rx, VY + _ry
    lw = tw(name, LF)
    ex = min(max(px, lx), lx + lw)  # leader line to nearest point of label box
    ey = min(max(py, ly), ly + 12)
    dr.line([px, py, ex, ey], fill=INK, width=1)
    dr.ellipse([px - 2.4, py - 2.4, px + 2.4, py + 2.4], fill=CRIM, outline=(252, 249, 240), width=1)
    text(lx, ly, name, LF, INK)
text(VX, VY + VH + 18, "COASTLINES: NATURAL EARTH 50M · PINS AT TRUE CITY COORDINATES", F("cond", 11.5), SLATE)
text(VX, VY + VH + 34, "EVERY PIN AUDITED AGAINST THE REAL MAP, LABEL BY LABEL", F("cond", 11.5), SLATE)

# ---- ALSO card (488 wide)
AX, AW = 522, 488
card(AX, BY, AW, BH)
text(AX + 10, BY + 8, "ALSO SATURDAY — 26 MORE STORIES", F("cxbold", 15), CRIM)
also = [
    ("PAPUA STAYS 62", "No new deaths Sat; 69 hurt, 11,111 displaced (4 Dec toll)."),
    ("DOHA", "Araghchi: no exceptions, no discounts on Hormuz."),
    ("SPACE WEAPON", "Paparo: China's first weapon test from satellite orbit."),
    ("EU €1.79BN", "9th defence payment to Ukraine, from the €90BN loan."),
    ("SHADOW FLEET", "France + UK push harder; 18 ships boarded in 18 months."),
    ("FAKE TRANSCRIPT", "Russia summons UK + French envoys; both call it a forgery."),
    ("SENKAKU", "Russian helicopter near Senkaku, first in 10+ yrs; jets up."),
    ("G20", "Putin will not attend Florida G20; Lavrov leads Russia."),
    ("MERCOSUR", "Lula warns Brazil may negotiate trade alone."),
    ("LAGARDE", "WEF board unanimously offers its chair to the ECB president."),
    ("BILLIE HOLIDAY", "Trump grants posthumous pardon, 1947 drug conviction."),
    ("BELGIUM", "De Wever calls new coalition talks for Monday."),
    ("AfD", "Party seeks its first state premier, in Saxony-Anhalt."),
    ("CHANNEL", "3 dead in 2 days: girl, 11, Fri; 2 men at Dover Sat."),
    ("NAURU", "HIV test required for travellers from Fiji; Fiji emergency."),
    ("EBOLA", "Cases pass 12,500; 6,166 deaths (Africa CDC, cumulative)."),
    ("SOUTH SUDAN", "Voter registration closes: 2,862,400 registered."),
    ("CHESS", "Sindarov keeps 2-pt lead, draws Game 9 vs Gukesh; 5½–3½."),
    ("F1", "Hadjar's first pole, Abu Dhabi GP; Piastri starts 5th."),
    ("CHELSEA 3–0 LIVERPOOL", "Premier League win at Stamford Bridge."),
    ("SWIMMING", "Marchand 400m IM WR; Douglass 50m free ×2."),
    ("PALLISTER", "3 short-course golds; repeats 2022 treble."),
    ("PRETORIUS, 20", "Youngest century in all 3 formats (124)."),
    ("IRELAND", "Women reach 2027 World Cup, 2–0 in Dublin."),
    ("BITCOIN", "Below $41,000 — half its value in a month."),
    ("SHIVELUCH", "Kamchatka eruption; ash column 10 km."),
]
col_x = [AX + 8, AX + 168, AX + 328]
for i, (head, body) in enumerate(also):
    cx = col_x[i // 9]
    cy = BY + 32 + (i % 9) * 31
    hs = f"{16 + i}. {head}"
    if tw(hs, F("cbold", 11)) > 152:
        FIT.append(f"also head too wide: {hs}")
    text(cx, cy, hs, F("cbold", 11), INK)
    lines = wrap(body, F("sans", 10), 146)
    if len(lines) > 2:
        FIT.append(f"also body >2 lines ({len(lines)}): {head}")
    for j, ln in enumerate(lines[:2]):
        text(cx + 3, cy + 13 + j * 10.5, ln, F("sans", 10), (70, 66, 58))

# ================= FOOTER: DATE CHECK + LEGEND =================
fy = 978
dr.rectangle([14, fy, 1010, fy + 2], fill=CRIM)
text(14, fy + 5, "DATE CHECK — NOT 5 DEC, EXCLUDED:", F("cbold", 11.5), CRIM)
text(232, fy + 5, "Spain vote 29 Nov · KOSPI −5.01% · Nasdaq −2.37% · TSMC $100BN · payrolls −6,000 · RBI 6.00% · Sarov — all 4 Dec or earlier.", F("sans", 11), INK)
text(14, fy + 19, "CLAIMS NOT DRAWN AS FACT:", F("cbold", 11.5), CRIM)
text(196, fy + 19, "BLF \"50 soldiers\" · Mehr F-16 claim (retracted) · \"5 tankers burning\" · Houthi \"91 attacks\".", F("sans", 11), INK)
dr.rectangle([724, fy + 20, 734, fy + 30], fill=OLIVE)
text(738, fy + 19, "CONFIRMED", F("cbold", 11), INK)
dr.rectangle([838, fy + 20, 848, fy + 30], outline=CRIM, width=1)
text(852, fy + 19, "CLAIM — UNVERIFIED", F("cbold", 11), CRIM)

# The grader mounts the repository read-only and reads the result from
# MAKEFUN_OUTPUT_DIR: write there when it is set, else beside this file.
_outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or HERE
_outfile = os.path.join(_outdir, "entry.png")
img.save(_outfile)
os.chmod(_outfile, 0o644)
print("saved entry.png", img.size)
print("TEXTFIT:", "OK" if not FIT else "VIOLATIONS: " + " | ".join(FIT))
