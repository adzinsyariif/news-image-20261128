#!/usr/bin/env python3
"""Render entry.png: a one-page broadsheet summing up Saturday 28 November 2026.

Drawn entirely with Pillow from the dated stories logged in NOTES.md.
Output: entry.png, exactly 1024x1024.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (26, 26, 26)
FAINT = (105, 100, 88)
RED = (176, 42, 30)
NAVY = (31, 58, 95)
GOLD = (146, 110, 24)
RULE = (60, 56, 48)
BOXBG = (238, 231, 214)
GREEN = (28, 110, 62)
DOWN = (176, 42, 30)

FD = "/usr/share/fonts/truetype/noto/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "NotoSerif-Bold.ttf"
SERIF_R = "NotoSerif-Regular.ttf"
SANS_B = "NotoSans-Bold.ttf"
SANS_R = "NotoSans-Regular.ttf"
SANS_SB = "NotoSans-SemiBold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def wrap(s, f, maxw):
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def block(x, y, s, f, maxw, lh, fill=INK, max_lines=9):
    for ln in wrap(s, f, maxw)[:max_lines]:
        text(x, y, ln, f, fill)
        y += lh
    return y

def rule(x0, x1, y, wdt=2, fill=RULE):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)

# ---------------- masthead ----------------
text(24, 10, "THE WORLD ON SATURDAY", font(SANS_B, 15), RED)
text(1000, 10, "ONE PAGE · EVERY CONTINENT", font(SANS_B, 13), FAINT, anchor="ra")
text(24, 26, "28 NOVEMBER 2026", font(SERIF_B, 52), INK)
text(1000, 40, "World news in one image", font(SERIF_R, 20), NAVY, anchor="ra")
text(1000, 64, "105 stories tracked · all dated Sat 28 Nov", font(SANS_R, 12), FAINT, anchor="ra")
rule(24, 1000, 92, 4, INK)
rule(24, 1000, 99, 1, INK)

# ---------------- lead (left) ----------------
LX, LW = 24, 592
text(LX, 108, "LEAD STORY · ASADABAD, AFGHANISTAN", font(SANS_B, 13), RED)
y = block(LX, 128, "Blast beside school in Kunar kills 10, wounds 110", font(SERIF_B, 33), LW, 38, max_lines=2)
y = block(LX, y + 2,
          "A depot storing mining explosives beside a middle school in Asadabad blew up on "
          "Saturday morning. Most of the dead and injured are children. The interior ministry "
          "blamed carelessness at the depot; the exact cause is not yet established.",
          font(SANS_R, 14), LW, 19, max_lines=4)
# numbers row
ny = y + 8
d.rectangle([LX, ny, LX + LW, ny + 52], fill=BOXBG, outline=RULE, width=1)
text(LX + 14, ny + 6, "10", font(SERIF_B, 26), RED)
text(LX + 14, ny + 36, "KILLED", font(SANS_B, 10), FAINT)
text(LX + 150, ny + 6, "~110", font(SERIF_B, 26), INK)
text(LX + 150, ny + 36, "WOUNDED", font(SANS_B, 10), FAINT)
text(LX + 300, ny + 6, "Sat morning", font(SERIF_B, 20), INK)
text(LX + 300, ny + 36, "LOCAL TIME", font(SANS_B, 10), FAINT)
text(LX + 450, ny + 6, "BBC · NPR · CBC", font(SANS_SB, 13), NAVY)
text(LX + 450, ny + 28, "SOURCES", font(SANS_B, 10), FAINT)
y = ny + 62
# timeline under lead
text(LX, y, "THE DAY IN ORDER", font(SANS_B, 12), NAVY)
y += 18
timeline = [
    ("Morning", "Kunar blast; Taiwan polls open; Victoria votes"),
    ("Midday", "Myanmar wedding strike; Peru helicopter crash"),
    ("Afternoon", "Taiwan & Victoria results; US disables ship off Iran"),
    ("Evening", "Spain campaign ends; markets close higher; sport finals"),
]
for t, s in timeline:
    text(LX, y, t, font(SANS_B, 12), RED)
    text(LX + 92, y, s, font(SANS_R, 12), INK)
    y += 16

# ---------------- at-a-glance + map (right) ----------------
RX, RW = 632, 368
d.rectangle([RX, 108, RX + RW, 306], fill=(31, 58, 95))
text(RX + 14, 116, "SATURDAY AT A GLANCE", font(SANS_B, 14), (255, 255, 255))
glance = [
    "Taiwan votes; KMT holds Taipei",
    "Labor loses Victoria after 12 years",
    "US disables ship off Iran; oil ~$91",
    "Spain votes Sunday, right ahead",
    "Kenya cult leader convicted again",
    "Markets rebound: S&P 500 +1.6%",
]
gy = 140
for g in glance:
    d.ellipse([RX + 14, gy + 5, RX + 20, gy + 11], fill=(255, 214, 90))
    text(RX + 28, gy, g, font(SANS_SB, 13.5), (255, 255, 255))
    gy += 24
text(RX + 14, gy + 4, "Mood of the day: uneasy", font(SERIF_R, 13), (200, 214, 232))

# dotted world map (coarse grid)
MAP = [
    "      ##   #        ## ##   #  ###  ####      ",
    "   #########      ######## #############  #   ",
    "  ##########   #  #######  ############       ",
    "   ########     ##  ####    ##########  ##    ",
    "    ######      #    ##      ########   #     ",
    "     ####             #       ######     ##   ",
    "      ###                      ####      ###  ",
    "      ##                        ##        #   ",
    "      #                                       ",
]
mx, my = RX + 6, 310
cell = 7
for r, row in enumerate(MAP):
    for c, ch in enumerate(row):
        if ch == "#":
            d.ellipse([mx + c * cell, my + r * cell, mx + c * cell + 4, my + r * cell + 4], fill=(150, 160, 175))
# story dots on map (approx positions)
dots = [(9, 2), (20, 5), (24, 1), (27, 2), (31, 3), (36, 5), (40, 6), (29, 4)]
for c, r in dots:
    cx, cy = mx + c * cell + 2, my + r * cell + 2
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=RED, outline=(255, 255, 255), width=1)
text(RX + 6, my + 9 * cell + 4, "Red dots: Kunar · Taipei · Melbourne · Riyadh ·", font(SANS_R, 10.5), FAINT)
text(RX + 6, my + 9 * cell + 18, "Gaza · Nairobi · Lima · Madrid", font(SANS_R, 10.5), FAINT)

# ---------------- region columns ----------------
TOP = 426
rule(24, 1000, TOP - 10, 2, INK)

def region(x, y, w, title, color, items):
    d.rectangle([x, y, x + w, y + 21], fill=color)
    text(x + 8, y + 2, title, font(SANS_B, 12.5), (255, 255, 255))
    y += 26
    for head, sub in items:
        y = block(x, y, head, font(SANS_B, 13.5), w, 16, max_lines=2)
        y = block(x, y, sub, font(SANS_R, 11), w, 13, fill=(70, 66, 58), max_lines=2)
        y += 5
    return y

COLW = 312
b1 = region(24, TOP, COLW, "NORTH AMERICA", NAVY, [
    ("US Air Force cloud reportedly hacked", "Reuters: Cloud One intrusion found in upgrade; Pentagon denies"),
    ("Storms cut power to ~700,000 homes", "Macy's parade held Sat after first-ever postponement"),
    ("US women rout El Salvador 8-0", "Sanchez hat-trick seals 2027 World Cup place"),
])
b2 = region(356, TOP, COLW, "EUROPE", (70, 40, 90), [
    ("Spain votes Sunday; right leads", "PP + Vox could win majority; Sanchez vs Feijoo"),
    ("EU budget talks collapse", "2028-34 deal to December; $64bn Ukraine loans disputed"),
    ("Estonia shuts Russia crossings", "All 5 close 1 Dec; NATO jets scrambled over Latvia"),
    ("8 dead on Canary migrant boat", "6 airlifted; diesel tanker capsizes off Ibiza"),
])
b3 = region(688, TOP, COLW, "AFRICA", (28, 110, 62), [
    ("Cult leader guilty of 123 more deaths", "Mackenzie convicted, Shakahola; already jailed 200 yrs"),
    ("Uganda starts mRNA Ebola trial", "Africa's first, vs Bundibugyo strain, with Moderna"),
    ("UN: hunger to deepen in 16 lands", "FAO/WFP: war, fuel costs, aid cuts; Sudan, Yemen hit"),
])
ROW2 = max(b1, b2, b3) + 8
c1 = region(24, ROW2, COLW, "LATIN AMERICA", (94, 64, 20), [
    ("Peru helicopter crash kills 8", "Rescue mission in VRAEM valley; pilot sole survivor"),
    ("El Nino floods Peru & Ecuador", "Ecuador: 47,000 affected, 34 dead; Piura families hit"),
    ("Falklands drilling cleared", "Tribunal 18-3 rejects Argentina; Milei vows arbitration"),
    ("Venezuela to let opposition run", "Ban on opposition office-holders to be repealed"),
])
c2 = region(356, ROW2, COLW, "MIDDLE EAST", RED, [
    ("US disables ship off Iran", "Pacific Archer stopped in Gulf of Oman; 2nd such action"),
    ("Houthi missile aimed at Riyadh", "Saudi defences intercept cruise + ballistic missiles"),
    ("Israel confirms MSF strike", "2 MSF guards killed in Gaza City; WHO condemns"),
    ("Netanyahu offers rotation", "Eisenkot to serve first in unity deal; not accepted"),
])
c3 = region(688, ROW2, COLW, "ASIA · OCEANIA", (150, 80, 20), [
    ("Taiwan: KMT holds Taipei", "DPP gains seats, best in decade; China flew 33 jets near"),
    ("Myanmar wedding strike kills ~20", "Airstrike on venue in conflict zone; children dead"),
    ("Victoria: Labor out after 12 yrs", "Jess Wilson to be premier; Carroll loses seat"),
    ("Denisovans found in S. China", "Remains + unknown archaic lineage reported"),
])
REGIONS_BOTTOM = max(c1, c2, c3)

# ---------------- sport & culture strip ----------------
SY = REGIONS_BOTTOM + 14
rule(24, 1000, SY - 8, 2, INK)
text(24, SY, "SPORT & CULTURE — SATURDAY", font(SANS_B, 14), NAVY)
sport = [
    ("Skating", "Malinin world record 114.81, Tokyo"),
    ("Football", "Matildas 3–1 Colombia; Wales 40–10 Japan"),
    ("Chess", "Gukesh–Sindarov draw, Game 4, Geneva"),
    ("Hockey", "India women beat China 3–1, 4th title"),
    ("F1 Qatar", "Mercedes sweep FP3: Antonelli, Russell"),
    ("Culture", "Take That UK No.1; Dan Carney dies"),
]
sx = 24
for k, v in sport:
    text(sx, SY + 22, k.upper(), font(SANS_B, 11), RED)
    block(sx, SY + 38, v, font(SANS_R, 11.5), 150, 14, max_lines=3)
    sx += 162

# ---------------- more saturday strip ----------------
MSY = SY + 80
rule(24, 1000, MSY - 8, 1, RULE)
text(24, MSY, "MORE SATURDAY:", font(SANS_B, 11.5), RED)
block(150, MSY,
      "India revives seats + women's quota bill · N. Korea hackers laundering $6.3bn crypto · "
      "UK energy bills +26% in January · S. Korea breaks ground on AI data centre · "
      "Tirana protests turn violent · Italy: Iranian drone killed 2 in Kuwait",
      font(SANS_R, 11.5), 850, 15, max_lines=2)

# ---------------- markets strip ----------------
MY = 888
d.rectangle([24, MY, 1000, MY + 74], fill=INK)
text(38, MY + 8, "MARKETS · CLOSE SAT 28 NOV", font(SANS_B, 12), (255, 214, 90))
mkt = [
    ("S&P 500", "7,297 +1.6%", True), ("Nasdaq", "24,130 +2.3%", True),
    ("FTSE 100", "10,699 +0.8%", True), ("DAX", "25,441 +0.9%", True),
    ("Nikkei", "58,711 +2.1%", True), ("Hang Seng", "22,695 +2.1%", True),
    ("Brent", "$90.84 -4.0%", False), ("Gold", "$3,669 +3.8%", True),
    ("Bitcoin", "$59,643 -3.5%", False),
]
mx2 = 38
for name, val, up in mkt:
    text(mx2, MY + 30, name, font(SANS_B, 11), (200, 200, 200))
    text(mx2, MY + 46, val, font(SANS_B, 12.5), (120, 230, 150) if up else (255, 140, 120))
    mx2 += 104
text(38, MY + 64 - 8, "", font(SANS_R, 10), (200, 200, 200))

# ---------------- footer ----------------
text(24, 976, "All stories first reported Saturday 28 November 2026. Sources: One Turn daily digest (BBC, Guardian, Reuters, Al Jazeera wires), Horizon markets close, IANS sport.",
     font(SANS_R, 10.5), FAINT)
text(24, 992, "Headlines shortened to fit; figures as reported. Full source log: NOTES.md in this repository.",
     font(SANS_R, 10.5), FAINT)
text(1000, 992, "make.fun · news-image-20261128", font(SANS_B, 10.5), NAVY, anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
