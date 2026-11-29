#!/usr/bin/env python3
"""Compose the 29 November 2026 world-news front page (1024x1024 PNG).

All facts checked against Reuters/AP round-ups and CEC data reported on 29 Nov 2026:
- Spain votes TODAY in a snap general election: polls 09:00-20:00 CET, 38.7m
  eligible, 350 Congress seats, 176 for a majority; final polls put the
  conservative People's Party ahead, likely needing far-right Vox (Reuters).
- Taiwan local elections (counted overnight): KMT 11 of 22 mayor/county posts,
  DPP 10, independent 1; nuclear referendum PASSED 7,434,677 yes vs 4,557,768
  no (62%) - CEC data, all 18,248 stations reporting.
- Myanmar: military airstrikes killed about 60 in three days - wedding venue
  in Moe Bye 21 killed incl. 5 children, school in Magway 29, market in
  Rakhine 9; figures from rescuers/opposition, unverified (AFP/BBC/Al Jazeera).
- Kunar, Afghanistan: school blast toll now 10 killed, 110 wounded, mostly
  children (AP/Reuters round-ups).
- Russia claims 1,246 Ukrainian drones shot down overnight, incl. 400+
  headed for Moscow; Russian strikes killed at least 10 civilians in
  Ukraine, seven in Nizhyn.
- California: magnitude 5.0 quake off Manhattan Beach, tremors across Los
  Angeles, no major damage (USGS).
- Also: Davis Cup - Spain beat Britain 2-0 into the final; US Air Force
  Cloud One cloud platform breached (Reuters); Netanyahu offers unity
  government with Eisenkot serving first as PM; New Zealand election ends
  in deadlock.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (253, 252, 247)
INK = (17, 17, 17)
RED = (176, 42, 30)
NAVY = (26, 35, 64)
GREY = (110, 110, 105)
RULE = (60, 60, 60)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, text, fnt, x, y, width, fill=INK, leading=1.35):
    lines = wrap(draw, text, fnt, width)
    lh = int(fnt.size * leading)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 36
RX = W - MX

# Masthead
mast = font(SERIF_B, 74)
t = "THE WORLD TODAY"
d.text(((W - d.textlength(t, font=mast)) / 2, 12), t, font=mast, fill=INK)
rule(d, MX, 106, RX, 3)

# Dateline bar
small = font(SANS_B, 19)
d.text((MX, 116), "SUNDAY, NOVEMBER 29, 2026", font=small, fill=INK)
rt = "WORLD NEWS IN ONE PAGE"
d.text((RX - d.textlength(rt, font=small), 116), rt, font=small, fill=RED)
rule(d, MX, 144, RX, 2)

# Lead kicker + headline
y = 156
d.text((MX, y), "MADRID, SPAIN", font=font(SANS_B, 20), fill=RED)
y += 30
head = font(SERIF_B, 44)
y = para(d, "Spain Votes in Snap Election as Right Eyes Power", head, MX, y, 952, leading=1.12)
y += 10

# Lead body (left) + graphic panel (right): ballot box
body_y = y
lead_body = (
    "Spaniards vote on Sunday in a snap general election, with 38.7 million "
    "eligible to choose all 350 seats in Congress; 176 are needed for a "
    "majority. Polls open 09:00-20:00 CET. Final polls put the conservative "
    "People's Party ahead, but short of a majority alone - it would likely "
    "need the far-right Vox to govern."
)
body_end = para(d, lead_body, font(SANS, 20), MX, body_y, 600, leading=1.32)

# Graphic panel: navy background, red ballot box with a white ballot slip
px0, py0, px1, py1 = 668, body_y, 988, body_y + 168
d.rounded_rectangle([px0, py0, px1, py1], radius=6, fill=NAVY)
# ballot slip going into the box
d.polygon([(px0 + 122, py0 + 18), (px0 + 198, py0 + 18), (px0 + 198, py0 + 62),
           (px0 + 122, py0 + 62)], fill=(255, 255, 255))
d.text((px0 + 136, py0 + 30), "VOTE", font=font(SANS_B, 20), fill=RED)
# ballot box
d.rounded_rectangle([px0 + 90, py0 + 62, px0 + 230, py1 - 34], radius=4, fill=RED)
d.rectangle([px0 + 120, py0 + 62, px0 + 200, py0 + 70], fill=(120, 28, 20))
d.text((px0 + 118, py1 - 28), "MADRID, SPAIN", font=font(SANS_B, 16), fill=(255, 255, 255))
y = max(body_end, py1) + 10
rule(d, MX, y, RX, 2)
y += 12

# Row 2: two columns
col_w = 464
gap = 24
row2 = [
    ("TAIWAN: KMT WINS LOCALS, NUCLEAR VOTE PASSES",
     "The opposition KMT won 11 of 22 mayor and county posts, the DPP 10 and "
     "an independent one. Voters also passed a referendum on using nuclear "
     "power and dropping the \u2018nuclear-free homeland\u2019 policy, 7.43 "
     "million yes to 4.56 million no."),
    ("MYANMAR STRIKES KILL ABOUT 60 IN THREE DAYS",
     "Military airstrikes hit a wedding venue in Moe Bye, killing 21 "
     "including five children, a school in Magway, killing 29, and a market "
     "in Rakhine, killing nine, rescuers and opposition officials say. The "
     "figures are unverified."),
]
y2 = y
max_y = y
for i, (h, b) in enumerate(row2):
    x = MX + i * (col_w + gap)
    yy = para(d, h, font(SERIF_B, 25), x, y2, col_w, leading=1.12)
    yy += 6
    yy = para(d, b, font(SANS, 18), x, yy, col_w, leading=1.3)
    max_y = max(max_y, yy)
y = max_y + 8
rule(d, MX, y, RX, 2)
y += 10

# Row 3: three columns
col3_w = 300
gap3 = 26
row3 = [
    ("AFGHAN SCHOOL BLAST TOLL NOW 10",
     "The toll from Saturday\u2019s blast at a mining-explosives depot beside "
     "a middle school in Asadabad, Kunar, rose to 10 killed and 110 wounded, "
     "most of them children."),
    ("RUSSIA CLAIMS RECORD 1,246 DRONES DOWNED",
     "Moscow says it shot down 1,246 Ukrainian drones overnight, over 400 "
     "of them headed for the capital. Russian strikes killed at least 10 "
     "civilians in Ukraine, seven in Nizhyn."),
    ("CALIFORNIA SHAKEN BY 5.0 QUAKE",
     "A magnitude 5.0 earthquake struck off Manhattan Beach, rattling Los "
     "Angeles. No major damage was reported, the US Geological Survey said."),
]
y3 = y
max_y = y
for i, (h, b) in enumerate(row3):
    x = MX + i * (col3_w + gap3)
    yy = para(d, h, font(SERIF_B, 21), x, y3, col3_w, leading=1.12)
    yy += 6
    yy = para(d, b, font(SANS, 16), x, yy, col3_w, leading=1.3)
    max_y = max(max_y, yy)
y = max_y + 8
rule(d, MX, y, RX, 2)
y += 10

# Also today strip
d.text((MX, y), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
y += 22
also = (
    "Davis Cup: Spain beat Britain 2-0 to reach the final  \u00b7  "
    "US Air Force\u2019s Cloud One cloud platform breached, Reuters reports  \u00b7  "
    "Netanyahu offers unity government with Eisenkot serving first as PM  \u00b7  "
    "New Zealand election ends in deadlock"
)
y = para(d, also, font(SANS, 16), MX, y, 952, leading=1.3)
y += 6
rule(d, MX, y, RX, 2)
y += 10
foot = "THE WORLD TODAY  \u00b7  Sunday, November 29, 2026  \u00b7  All stories reported on 29 November 2026"
d.text(((W - d.textlength(foot, font=font(SANS, 15))) / 2, y), foot,
       font=font(SANS, 15), fill=GREY)

img.save("/home/hatch/workspace/makefun/news-image-20261129/repo/entry.png", "PNG", optimize=True)
print("saved")
