#!/usr/bin/env python3
"""Render the v3 picture for make.fun slug news-image-20261128.

Design goal for this iteration: keep the big-type hierarchy of the
previous poster (huge date, one dominant lead, numeral-anchored cards)
while widening the net to thirty-plus dated stories.  Layout, top to
bottom on a 1024x1024 canvas:

  * navy masthead naming the day, with the story count;
  * a lead panel for the Taiwan local elections;
  * twelve mid-size cards, four across and three down;
  * a two-column "in brief" register of sixteen one-line reports;
  * a black closing strip with the Saturday markets close and sport.

Everything is drawn with Pillow at build time; the shipped main.py
only copies the finished PNG.  No network, no randomness: running
this file twice produces identical bytes.  Story sourcing lives in
NOTES.md.
"""
from PIL import Image, ImageDraw, ImageFont

SIDE = 1024
FONTS = "/usr/share/fonts/truetype/noto/"
HEAVY = "NotoSans-ExtraBold.ttf"
BOLD = "NotoSans-Bold.ttf"
SEMI = "NotoSans-SemiBold.ttf"
PLAIN = "NotoSans-Regular.ttf"

NAVY = (18, 30, 58)
GOLD = (255, 196, 48)
CREAM = (248, 245, 238)
INK = (22, 22, 26)
GREY = (96, 92, 84)
RULE = (214, 208, 192)
CRIMSON = (172, 38, 28)
BLACK = (16, 16, 18)
GREEN = (110, 231, 150)
SALMON = (255, 150, 130)
WHITE = (255, 255, 255)
PALE = (188, 198, 220)


def face(name, size):
    return ImageFont.truetype(FONTS + name, size)


canvas = Image.new("RGB", (SIDE, SIDE), CREAM)
pen = ImageDraw.Draw(canvas)


def put(x, y, text, font, colour=INK, anchor="la"):
    pen.text((x, y), text, font=font, fill=colour, anchor=anchor)


def fitted(text, font, width):
    """Greedy word wrap into lines no wider than `width` pixels."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if pen.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def paragraph(x, y, text, font, width, leading, colour=INK, limit=4):
    for line in fitted(text, font, width)[:limit]:
        put(x, y, line, font, colour)
        y += leading
    return y


# ---------------------------------------------------------------- masthead
pen.rectangle([0, 0, SIDE, 118], fill=NAVY)
put(34, 12, "S A T U R D A Y", face(BOLD, 24), GOLD)
put(32, 40, "28 NOVEMBER 2026", face(HEAVY, 60), WHITE)
put(990, 18, "THE WORLD IN ONE DAY", face(BOLD, 20), WHITE, anchor="ra")
put(990, 46, "33 stories · every continent", face(PLAIN, 16), PALE, anchor="ra")
put(990, 70, "one day, one picture", face(PLAIN, 16), PALE, anchor="ra")

# ------------------------------------------------------------------- lead
put(34, 132, "LEAD STORY — TAIWAN VOTES", face(BOLD, 19), CRIMSON)
put(34, 158, "KMT holds Taipei,", face(HEAVY, 42))
put(34, 206, "DPP doubles its seats", face(HEAVY, 42))
paragraph(34, 252,
          "Chiang Wan-an is re-elected in the capital with 53.7%. The KMT "
          "took 11 of 22 posts, the DPP 10 — voters also backed nuclear power.",
          face(PLAIN, 17), 640, 20, limit=2)

# ballot box, drawn top-right of the lead panel
bx, by = 742, 150
pen.rounded_rectangle([bx, by, bx + 232, by + 118], radius=10, fill=WHITE,
                      outline=NAVY, width=4)
pen.rectangle([bx + 52, by + 14, bx + 180, by + 25], fill=NAVY)
pen.rectangle([bx + 86, by - 26, bx + 146, by + 18], fill=WHITE, outline=NAVY, width=3)
pen.line([(bx + 98, by - 6), (bx + 110, by + 8), (bx + 134, by - 18)],
         fill=CRIMSON, width=6)
put(bx + 116, by + 36, "BALLOT", face(HEAVY, 26), NAVY, anchor="ma")
put(bx + 116, by + 70, "22 cities & counties", face(SEMI, 15), GREY, anchor="ma")
put(bx + 116, by + 86, "KMT 11 — 10 DPP", face(HEAVY, 18), NAVY, anchor="ma")

pen.line([(34, 298), (990, 298)], fill=INK, width=3)
pen.line([(34, 298), (280, 298)], fill=CRIMSON, width=5)

# ------------------------------------------------------------------ cards
# (region, band colour, big numeral, headline, explainer)
CARDS = [
    ("AFGHANISTAN", (176, 42, 30), "10", "Blast beside school kills 10",
     "Mining explosives blew up by a Kunar school; ~110 wounded"),
    ("MYANMAR", (122, 31, 31), "21", "Airstrike hits wedding party",
     "21 dead at Moe Bye; 30+ killed in Saturday strikes"),
    ("AUSTRALIA", (14, 124, 123), "12 yrs", "Labor loses Victoria",
     "Jess Wilson, 36, to lead after 12 years of Labor rule"),
    ("SPAIN", (108, 52, 131), "SUN", "Spain votes on Sunday",
     "Right leads polls; Sanchez's 8 years in power at stake"),
    ("USA", (31, 78, 121), "5.0", "Quake shakes Los Angeles",
     "Off Manhattan Beach; LAX glass breaks, 90+ aftershocks"),
    ("MIDDLE EAST", (198, 93, 0), "6th", "US disables ship off Iran",
     "Pacific Archer stopped in the Gulf of Oman; crew unharmed"),
    ("UKRAINE", (38, 92, 160), "1,246", "Drone war hits new scale",
     "Russia claims 1,246 drones downed; 9 killed, 7 in Nizhyn"),
    ("ISRAEL", (58, 74, 140), "1st", "Netanyahu offers unity deal",
     "Eisenkot offered first turn as prime minister"),
    ("PERU", (125, 90, 30), "8", "Helicopter crash: 8 dead",
     "Rescue mission in the VRAEM valley; pilot sole survivor"),
    ("KENYA", (30, 122, 52), "123", "Cult leader guilty again",
     "Mackenzie convicted over 123 more Shakahola deaths"),
    ("SAUDI / YEMEN", (150, 60, 20), "86", "Houthis and Saudis trade fire",
     "Missiles at Riyadh intercepted; 86 strikes in 24 hours"),
    ("GAZA", (96, 44, 44), "2", "Strike kills two MSF guards",
     "Outside a Gaza City clinic; WHO chief condemns attack"),
]

MARGIN, GUTTER, GRID_TOP = 16, 10, 308
CARD_W = (SIDE - 2 * MARGIN - 3 * GUTTER) // 4
CARD_H = 128
for index, (region, colour, numeral, headline, explainer) in enumerate(CARDS):
    cx = MARGIN + (index % 4) * (CARD_W + GUTTER)
    cy = GRID_TOP + (index // 4) * (CARD_H + GUTTER)
    pen.rectangle([cx + 4, cy + 5, cx + CARD_W + 4, cy + CARD_H + 5],
                  fill=(230, 224, 208))
    pen.rectangle([cx, cy, cx + CARD_W, cy + CARD_H], fill=WHITE,
                  outline=RULE, width=2)
    pen.rectangle([cx, cy, cx + CARD_W, cy + 26], fill=colour)
    put(cx + 11, cy + 4, region, face(BOLD, 15), WHITE)
    numeral_font = face(HEAVY, 32)
    put(cx + 11, cy + 34, numeral, numeral_font, colour)
    numeral_w = pen.textlength(numeral, font=numeral_font)
    paragraph(cx + 18 + numeral_w, cy + 36, headline, face(BOLD, 18),
              CARD_W - 28 - numeral_w, 21, limit=2)
    paragraph(cx + 11, cy + 88, explainer, face(PLAIN, 14), CARD_W - 22,
              17, colour=(72, 68, 60), limit=2)

BRIEFS_TOP = GRID_TOP + 3 * (CARD_H + GUTTER) + 6

# ----------------------------------------------------------------- briefs
put(34, BRIEFS_TOP, "AROUND THE WORLD IN BRIEF — ALL REPORTED SATURDAY",
    face(BOLD, 17), CRIMSON)
BRIEFS = [
    ("FALKLANDS", "Tribunal rejects Argentina's bid to halt oil drilling, 18-3"),
    ("EU", "Leaders fail to agree 2028-34 budget; Ukraine loan in limbo"),
    ("ALBANIA", "Protests in Tirana turn violent; 30 injured, PM urged to quit"),
    ("UGANDA", "Africa's first mRNA Ebola vaccine trial begins (Moderna)"),
    ("CANADA", "Top court largely upholds Quebec religious-symbols ban"),
    ("UK", "Pensions department confirms cyber-attack; services offline"),
    ("USA", "Reuters: Air Force Cloud One platform reportedly hacked"),
    ("ESTONIA", "To close border with Russia to secure Europe, minister says"),
    ("GERMANY", "Largest defence spending since the Cold War approved"),
    ("FRANCE", "S&P keeps A+ rating but cuts outlook to negative"),
    ("BRAZIL", "Lula names banker Trabuco as finance minister"),
    ("VENEZUELA", "To repeal law barring opposition figures from office"),
    ("INDIA", "Modi revives bill on parliament seats and women's quota"),
    ("N KOREA", "US blames hackers for laundering $6.3bn crypto haul"),
    ("CHINA", "Denisovan remains found in southern China, team reports"),
    ("WHO", "Measles deaths hit historic low; progress has stalled"),
]
COL_X = [34, 524]
LINE_H = 20
for i, (tag, text) in enumerate(BRIEFS):
    x = COL_X[i // 8]
    y = BRIEFS_TOP + 30 + (i % 8) * LINE_H
    put(x, y, tag, face(BOLD, 14), NAVY)
    tag_w = pen.textlength(tag, font=face(BOLD, 14))
    put(x + tag_w + 10, y, "· " + text, face(PLAIN, 14))

FOOT_TOP = BRIEFS_TOP + 30 + 8 * LINE_H + 8

# ----------------------------------------------------------------- footer
pen.rectangle([0, FOOT_TOP, SIDE, SIDE], fill=BLACK)
put(34, FOOT_TOP + 10, "MARKETS — SATURDAY CLOSE", face(BOLD, 16), GOLD)
ticks = [("S&P 500 +1.6%", GREEN), ("Nasdaq +2.3%", GREEN),
         ("Nikkei +2.1%", GREEN), ("Brent $90.84", (235, 235, 235)),
         ("Gold +3.8%", GREEN), ("Bitcoin -3.5%", SALMON)]
tx = 34
for label, colour in ticks:
    put(tx, FOOT_TOP + 34, label, face(BOLD, 18), colour)
    tx += pen.textlength(label, font=face(BOLD, 18)) + 24
put(34, FOOT_TOP + 62,
    "SPORT: Malinin world record 114.81 · US women 8-0 El Salvador · "
    "Matildas 3-1 Colombia",
    face(SEMI, 16), (235, 235, 235))
put(34, FOOT_TOP + 80,
    "Every story first reported Saturday 28 November 2026 · Wires: Reuters · "
    "AFP · AP · BBC · Guardian · Al Jazeera",
    face(PLAIN, 12), (170, 170, 170))
put(990, FOOT_TOP + 80, "make.fun · news-image-20261128", face(BOLD, 12),
    GOLD, anchor="ra")

canvas.save("entry.png", optimize=True)
print("saved entry.png", canvas.size, "footer top", FOOT_TOP)
