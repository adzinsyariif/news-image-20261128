#!/usr/bin/env python3
"""Draw entry.png for make.fun news-image-20261128 (version 2).

A poster, not a broadsheet: nine Saturday stories in big type so the
picture still reads at ~300 px across. Build-time only (Pillow); the
submitted main.py just copies the finished entry.png. Output is
exactly 1024x1024. Stories and sources: NOTES.md.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY = (20, 33, 61)
GOLD = (255, 201, 60)
PAPER = (250, 247, 240)
INK = (24, 24, 28)
MUTED = (92, 88, 80)
CARD_EDGE = (216, 210, 196)
RED = (176, 42, 30)
FOOT = (17, 17, 19)
UP = (110, 231, 150)
DOWN = (255, 150, 130)

FD = "/usr/share/fonts/truetype/noto/"


def F(name, size):
    return ImageFont.truetype(FD + name, size)


XB = "NotoSans-ExtraBold.ttf"
B = "NotoSans-Bold.ttf"
SB = "NotoSans-SemiBold.ttf"
R = "NotoSans-Regular.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def T(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)


def wrap(s, f, maxw):
    lines, cur = [], ""
    for w in s.split():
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


def block(x, y, s, f, maxw, lh, fill=INK, max_lines=4):
    for ln in wrap(s, f, maxw)[:max_lines]:
        T(x, y, ln, f, fill)
        y += lh
    return y


# ---------------- header ----------------
d.rectangle([0, 0, W, 148], fill=NAVY)
T(36, 16, "S A T U R D A Y", F(B, 26), GOLD)
T(34, 46, "28 NOVEMBER 2026", F(XB, 66), (255, 255, 255))
T(988, 26, "THE WORLD IN ONE DAY", F(B, 21), (255, 255, 255), anchor="ra")
T(988, 56, "9 stories · every continent", F(R, 17), (190, 200, 220), anchor="ra")
T(988, 84, "one day, one picture", F(R, 17), (190, 200, 220), anchor="ra")

# ---------------- lead: Taiwan ----------------
T(36, 166, "LEAD STORY — TAIWAN VOTES", F(B, 20), RED)
T(36, 194, "KMT holds Taipei,", F(XB, 46))
T(36, 246, "DPP doubles its seats", F(XB, 46))
block(36, 312,
      "Chiang Wan-an is re-elected in the capital with 53.7% of the vote. "
      "Across all 22 cities and counties the KMT took 11 posts and the DPP 10 — "
      "and voters also backed bringing back nuclear power.",
      F(R, 19), 560, 25, max_lines=4)

# ballot-box pictogram, top right of the lead panel
bx, by = 700, 176
d.rounded_rectangle([bx, by, bx + 250, by + 150], radius=10, fill=(255, 255, 255),
                    outline=NAVY, width=4)
d.rectangle([bx + 55, by + 18, bx + 195, by + 30], fill=NAVY)          # slot
d.polygon([(bx + 95, by - 34), (bx + 155, by - 34), (bx + 155, by + 22),
           (bx + 95, by + 22)], fill=(255, 255, 255), outline=NAVY)     # ballot paper
d.line([(bx + 108, by - 8), (bx + 120, by + 6), (bx + 144, by - 22)],
       fill=RED, width=6)                                              # tick
T(bx + 125, by + 52, "BALLOT", F(XB, 30), NAVY, anchor="ma")
T(bx + 125, by + 92, "22 cities & counties", F(SB, 16), MUTED, anchor="ma")
T(bx + 125, by + 114, "turnout 72% in Taipei", F(SB, 16), MUTED, anchor="ma")

# scorebug under the pictogram (right-aligned so it cannot run off the page)
T(988, 344, "KMT 11 — 10 DPP", F(XB, 38), NAVY, anchor="ra")
T(988, 390, "of 22 posts · Taipei 53.7% to 45.7%", F(SB, 17), MUTED, anchor="ra")
T(988, 412, "DPP's best local result in a decade", F(R, 15), MUTED, anchor="ra")
d.line([(36, 440), (988, 440)], fill=INK, width=3)
d.line([(36, 440), (300, 440)], fill=RED, width=5)

# ---------------- eight story cards ----------------
CARDS = [
    ("AFGHANISTAN", (176, 42, 30), "10", "Blast beside school kills 10",
     "Mining explosives blew up by a Kunar school; ~110 wounded, mostly children"),
    ("MYANMAR", (122, 31, 31), "21", "Airstrike hits wedding party",
     "21 dead at a Moe Bye wedding; 30+ killed in Saturday strikes"),
    ("AUSTRALIA", (14, 124, 123), "12 yrs", "Labor loses Victoria",
     "Jess Wilson, 36, to lead after 12 years of Labor rule"),
    ("SPAIN", (108, 52, 131), "SUN", "Spain votes on Sunday",
     "Right leads the polls; Sánchez's 8 years in power at stake"),
    ("USA", (31, 78, 121), "5.0", "Quake shakes Los Angeles",
     "Off Manhattan Beach; LAX glass breaks, 90+ aftershocks, no injuries"),
    ("MIDDLE EAST", (198, 93, 0), "6th", "US disables ship off Iran",
     "6th blockade-runner stopped; Netanyahu offers a unity deal"),
    ("PERU", (125, 90, 30), "8", "Helicopter crash kills 8",
     "Rescue mission in the VRAEM valley; El Niño floods hit the region"),
    ("KENYA", (30, 122, 52), "123", "Cult leader guilty again",
     "Mackenzie convicted over 123 more Shakahola deaths"),
]

MX, GAP, TOP = 16, 10, 452
CW = (W - 2 * MX - 3 * GAP) // 4          # 240
CH = 206
for i, (region, color, big, head, sub) in enumerate(CARDS):
    cx = MX + (i % 4) * (CW + GAP)
    cy = TOP + (i // 4) * (CH + GAP)
    d.rectangle([cx + 4, cy + 5, cx + CW + 4, cy + CH + 5], fill=(228, 222, 206))
    d.rectangle([cx, cy, cx + CW, cy + CH], fill=(255, 255, 255), outline=CARD_EDGE, width=2)
    d.rectangle([cx, cy, cx + CW, cy + 32], fill=color)
    T(cx + 12, cy + 5, region, F(B, 16), (255, 255, 255))
    # big numeral left, headline right of it
    nf = F(XB, 40)
    T(cx + 12, cy + 44, big, nf, color)
    nw = d.textlength(big, font=nf)
    block(cx + 20 + nw, cy + 46, head, F(B, 21), CW - 32 - nw, 25, max_lines=3)
    block(cx + 12, cy + 128, sub, F(R, 16), CW - 24, 20, fill=(70, 66, 58), max_lines=3)

# ---------------- footer ----------------
d.rectangle([0, 884, W, H], fill=FOOT)
T(36, 898, "MARKETS — SATURDAY CLOSE", F(B, 17), GOLD)
parts = [("S&P 500 +1.6%", UP), ("Nasdaq +2.3%", UP), ("Nikkei +2.1%", UP),
         ("Brent $90.84", (235, 235, 235)), ("Gold +3.8%", UP), ("Bitcoin -3.5%", DOWN)]
fx = 36
for s, c in parts:
    T(fx, 922, s, F(B, 19), c)
    fx += d.textlength(s, font=F(B, 19)) + 26
T(36, 952, "SPORT: Malinin world record 114.81 · US women 8–0 El Salvador · Matildas 3–1 Colombia",
  F(SB, 17), (235, 235, 235))
T(36, 982, "Every story first reported Saturday 28 November 2026 · Wires: Reuters · AFP · AP · BBC · Guardian · Al Jazeera",
  F(R, 13), (170, 170, 170))
T(988, 982, "make.fun · news-image-20261128", F(B, 13), GOLD, anchor="ra")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
