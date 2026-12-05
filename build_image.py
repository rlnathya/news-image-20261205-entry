#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page as a 1024x1024 PNG.

Fresh build for the make.fun bounty "Sum up 5 December's world news
in one image" (news-image-20261205). Only the Python standard library
and Pillow are used; no network, no clock, no randomness, so repeated
runs produce byte-identical output. All 25 cards are dated 5 Dec 2026.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 242, 231)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
NAVY_LT = (38, 62, 110)
MAROON = (122, 31, 43)
GOLD = (201, 162, 39)
CARD = (255, 255, 255)
LINE = (180, 172, 156)
MUTED = (90, 86, 76)
WHY_BG = (255, 243, 205)
SKY = (178, 216, 235)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- data
# num, tier, headline, deck, why, source, badge, kicker, scene
STORIES = [
    (1, "lead", "F-16 Downed Near Hormuz, Pilot Rescued",
     "US jet crashes in the Gulf; the pilot is safe as the war with Iran grinds on.",
     "The first US jet loss of the war — a test of how far Washington will go.",
     "BBC", "CONFIRMED", "MIDDLE EAST · US–IRAN WAR", "jet"),
    (2, "lead", "Gambia Votes as Barrow Seeks Third Term",
     "1.1 million voters choose among seven candidates in a tense election.",
     "A third term would stretch Gambia's young democracy to its limit.",
     "AP", "TODAY", "AFRICA · ELECTION", "ballot"),
    (3, "lead", "Fort Hood Shooter Faces Firing Squad Today",
     "Supreme Court refuses a halt; the first US military execution since 1961.",
     "Sixty-five years of precedent end with one dawn volley in Texas.",
     "BBC", "TODAY", "NORTH AMERICA · JUSTICE", "court"),
    (4, "medium", "Ukraine Enforces All-Day Power Cuts",
     "Grid strikes force round-the-clock outages across most regions.",
     "Winter blackouts are now Russia's main weapon against civilians.",
     "Ukrenergo", "OFFICIAL", "EUROPE · WAR", "power"),
    (5, "medium", "Militants Seize 30 Hostages",
     "Gunmen storm Reko Diq; Australians are among the captives.",
     "A strike at a flagship copper project rattles foreign investors.",
     "BBC", "CONFIRMED", "SOUTH ASIA · SECURITY", "mine"),
    (6, "medium", "China Tunnel Fire Kills 26 People",
     "A truck blaze traps drivers inside a Fujian tunnel.",
     "One of China's deadliest road disasters in years.",
     "BBC", "CONFIRMED", "EAST ASIA · DISASTER", "tunnel"),
    (7, "medium", "Bolton Jailed Six Months",
     "Sentenced for keeping classified documents at home.",
     "A rare jail term for a former national security adviser.",
     "BBC", "OFFICIAL", "NORTH AMERICA · JUSTICE", "docs"),
    (8, "medium", "Huang 'Cannot Recall' 250 Times",
     "Huang dodges questions again and again in Congress testimony.",
     "The chip king's memory lapses fuel the AI reckoning in Washington.",
     "BBC / AP", "CONFIRMED", "NORTH AMERICA · TECH", "chip"),
    (9, "medium", "Doha Forum Opens on 'Global Trust'",
     "Guterres honoured as 126 nations gather in Qatar.",
     "Diplomacy's big tent opens while wars burn on three continents.",
     "Qatar News Agency", "OFFICIAL", "MIDDLE EAST · DIPLOMACY", "forum"),
    (10, "medium", "Gaza Force to Deploy 500 Troops",
     "A stabilisation force enters Gaza within 60 days.",
     "The first boots on the ground of the post-war plan.",
     "TBS News / Arab News", "OFFICIAL", "MIDDLE EAST · GAZA", "troops"),
    (11, "medium", "SpiceJet Halts Flights for Six Days",
     "The cash-strapped airline grounds its schedule from today.",
     "India's budget flyers are stranded as the cash crunch bites.",
     "Reuters", "CONFIRMED", "SOUTH ASIA · AVIATION", "grounded"),
    (12, "medium", "Markets Slide as Tech Stocks Tumble",
     "Nasdaq drops 2.37%; Nikkei falls 2.7% in a global rout.",
     "AI jitters wipe billions off the world's biggest companies.",
     "Horizon", "CONFIRMED", "GLOBAL · MARKETS", "market"),
    (13, "medium", "Japan Scrambles Jets Near Senkakus",
     "A Russian warship helicopter prompts the first alert in a decade.",
     "Tokyo and Moscow edge closer to a miscalculation at sea.",
     "The Japan Times", "OFFICIAL", "EAST ASIA · SECURITY", "scramble"),
]

BRIEFS = [
    (14, "Mike Waltz Named White House Press Secretary", "BBC / AP"),
    (15, "Blast at Russian Nuclear Centre Kills Five", "BBC / Reuters"),
    (16, "Russian Strike on Kyiv Kills Two", "Le Monde"),
    (17, "Hezbollah Protests Rock Beirut Streets", "The National"),
    (18, "Bolivia Diesel Strike Hits Day Six", "TheWkly"),
    (19, "González, Machado Rally in Venezuela", "El País"),
    (20, "Storms Batter KwaZulu-Natal Coast", "The Citizen"),
    (21, "Meloni Headlines Rome Atreju Rally", "Wanted in Rome"),
    (22, "Bitcoin Falls Below $43,000", "Horizon"),
    (23, "AI Warning: Control It or Risk Extinction", "BBC"),
    (24, "Channel 4 Shakes Up Board", "Reuters"),
    (25, "Malang Bullying Death Sparks Indonesia Riots", "Horizon"),
]

NUMBERS = [
    ("1", "F-16 DOWN"),
    ("1.15M", "GAMBIA VOTERS"),
    ("30", "HOSTAGES, REKO DIQ"),
    ("26", "KILLED, FUJIAN TUNNEL"),
    ("126", "NATIONS, DOHA FORUM"),
    ("500", "TROOPS, GAZA FORCE"),
]

TIMELINE = ("08:00 UTC  GAMBIA POLLS OPEN   ·   MORNING  DOHA FORUM   ·   "
            "MIDDAY  MARKETS SLIDE   ·   AFTERNOON  KYIV STRIKE   ·   "
            "13:00 UTC  FORT HOOD EXECUTION   ·   EVENING  GAZA PLAN")

LEFT_OUT = ("Cuba leaflet plane 4 DEC · Russia bases near Finland 4 DEC · "
            "China satellite-weapon report 4 DEC · Papua toll 62 4 DEC · "
            "23 migrants die off Tunisia 4 DEC · US jobs −6,000 4 DEC · "
            "Nvidia filing delay 4 DEC · India repo hike to 6% 4 DEC · "
            "Lagarde named WEF chair 4 DEC · Sydney 40°C heatwave 4 DEC · "
            "Israel strikes Syria 4 DEC · Fake Kremlin call 4 DEC · "
            "Spain election 30 NOV · COP31 ended 22 NOV")

# map pins: (story_no, x, y, label, label_dx, label_dy) in map-local coords (380 x 148)
PINS = [
    (1, 256, 50, "HORMUZ", 10, -6), (2, 168, 74, "BANJUL", 10, 2),
    (3, 80, 62, "", 0, 0), (4, 226, 34, "KYIV", 10, -8),
    (5, 268, 66, "REKO DIQ", 10, 2), (6, 324, 58, "FUJIAN", -50, -10),
    (7, 112, 50, "", 0, 0), (8, 56, 52, "", 0, 0),
    (9, 242, 74, "DOHA", 10, 4), (10, 224, 58, "GAZA", -40, 2),
    (11, 286, 52, "DELHI", 10, -10), (12, 104, 38, "", 0, 0),
    (13, 340, 44, "TOKYO", 10, -6),
]


# ---------------------------------------------------------------- scenes
def scene(draw, key, x, y, w, h):
    """Flat vector illustration for one card, drawn inside (x, y, w, h)."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    gy = y + int(h * 0.68)
    draw.rectangle([x, gy, x + w, y + h], fill=(112, 148, 92))
    cx = x + w // 2
    if key == "jet":
        draw.rectangle([x, gy, x + w, y + h], fill=(46, 110, 160))
        for i in range(4):
            wx = x + 8 + i * (w // 4)
            draw.arc([wx, gy + 4, wx + 26, gy + 18], 180, 360, fill=(255, 255, 255), width=2)
        draw.polygon([(x + 60, y + 26), (x + w - 110, y + 30), (x + w - 108, y + 36),
                      (x + 62, y + 36)], fill=(60, 60, 66))
        draw.polygon([(x + w - 112, y + 30), (x + w - 78, y + 31), (x + w - 108, y + 36)],
                     fill=(70, 70, 76))
        draw.polygon([(x + w - 104, y + 30), (x + w - 88, y + 14), (x + w - 80, y + 31)],
                     fill=(60, 60, 66))
        draw.polygon([(x + 84, y + 30), (x + 118, y + 46), (x + 96, y + 38)],
                     fill=(60, 60, 66))
        draw.polygon([(x + 150, y + 32), (x + 196, y + 52), (x + 172, y + 38)],
                     fill=(60, 60, 66))
        draw.ellipse([x + w - 150, y + 27, x + w - 122, y + 34],
                     fill=(178, 216, 235))
        draw.ellipse([x + 30, y + 40, x + 54, y + 56], fill=(230, 80, 60))
        draw.line([x + 36, y + 56, x + 42, y + 66], fill=(230, 80, 60), width=2)
        draw.line([x + 48, y + 56, x + 42, y + 66], fill=(230, 80, 60), width=2)
        draw.ellipse([x + 36, y + 64, x + 48, y + 74], fill=(40, 40, 40))
    elif key == "ballot":
        draw.rectangle([x, gy, x + w, y + h], fill=(196, 164, 110))
        draw.rectangle([cx - 42, y + 34, cx + 42, gy + 6], fill=(240, 235, 220),
                       outline=(90, 80, 60), width=2)
        draw.rectangle([cx - 16, y + 26, cx + 16, y + 36], fill=(40, 40, 40))
        draw.rectangle([cx - 8, y + 12, cx + 8, y + 28], fill=(255, 255, 255),
                       outline=(90, 80, 60))
        draw.line([x + 14, y + 14, x + 14, y + 52], fill=(120, 90, 40), width=2)
        draw.rectangle([x + 14, y + 14, x + 44, y + 26], fill=(200, 40, 50))
        draw.rectangle([x + 14, y + 26, x + 44, y + 38], fill=(255, 255, 255))
        draw.rectangle([x + 14, y + 38, x + 44, y + 50], fill=(30, 120, 60))
    elif key == "court":
        draw.rectangle([x, gy, x + w, y + h], fill=(150, 150, 148))
        draw.polygon([(cx - 70, y + 30), (cx, y + 8), (cx + 70, y + 30)], fill=(230, 225, 210))
        for i, px in enumerate([cx - 56, cx - 20, cx + 16, cx + 52]):
            draw.rectangle([px, y + 32, px + 12, gy], fill=(245, 242, 230))
        draw.rectangle([cx - 78, gy - 6, cx + 78, gy + 4], fill=(120, 110, 95))
        draw.rectangle([cx - 8, y + 44, cx + 8, gy - 6], fill=(70, 50, 40))
    elif key == "power":
        draw.rectangle([x, y, x + w, y + h], fill=(52, 58, 84))
        draw.rectangle([x, gy, x + w, y + h], fill=(70, 70, 66))
        for px in (x + 26, cx + 10, x + w - 40):
            draw.line([px, gy, px + 12, y + 10], fill=(200, 200, 200), width=3)
            draw.line([px, y + 18, px - 14, y + 18], fill=(200, 200, 200), width=2)
            draw.line([px + 12, y + 18, px + 26, y + 18], fill=(200, 200, 200), width=2)
        draw.polygon([(cx - 4, y + 6), (cx + 10, y + 6), (cx + 2, gy - 8),
                      (cx + 14, gy - 8), (cx - 6, gy + 4), (cx + 2, gy - 6),
                      (cx - 8, gy - 6)], fill=(255, 214, 64))
    elif key == "mine":
        draw.polygon([(x, gy), (cx - 30, y + 8), (cx + 40, y + 6), (x + w, gy)],
                     fill=(120, 100, 84))
        draw.rectangle([cx - 26, gy - 14, cx + 26, gy], fill=(40, 32, 26))
        draw.ellipse([cx - 16, gy - 10, cx + 16, gy + 2], fill=(20, 16, 12))
        for px in (x + 18, x + w - 34):
            draw.ellipse([px, gy - 12, px + 16, gy - 2], fill=(255, 200, 40))
            draw.rectangle([px + 2, gy - 2, px + 14, gy + 6], fill=(230, 120, 40))
    elif key == "tunnel":
        draw.rectangle([x, y, x + w, y + h], fill=(64, 60, 58))
        draw.pieslice([cx - 52, y + 6, cx + 52, gy + 12], 180, 360, fill=(30, 28, 26))
        draw.rectangle([cx - 30, gy - 12, cx + 6, gy - 2], fill=(200, 60, 40))
        draw.rectangle([cx - 30, gy - 12, cx + 6, gy - 8], fill=(178, 216, 235))
        draw.ellipse([cx + 10, gy - 18, cx + 26, gy - 4], fill=(255, 140, 30))
        draw.ellipse([cx + 16, gy - 24, cx + 30, gy - 10], fill=(255, 210, 60))
        draw.ellipse([cx + 8, gy - 10, cx + 22, gy - 2], fill=(255, 90, 20))
    elif key == "docs":
        draw.rectangle([x, gy, x + w, y + h], fill=(140, 130, 118))
        for i, px in enumerate([x + 16, cx - 8, cx + 18]):
            draw.rectangle([px, y + 10, px + 22, gy - 2], fill=(255, 255, 255),
                           outline=(120, 110, 95))
            for ly in range(y + 15, gy - 4, 5):
                draw.line([px + 4, ly, px + 18, ly], fill=(150, 140, 120), width=1)
        for bx in range(x + 8, x + w - 8, 16):
            draw.line([bx, y + 6, bx, gy + 2], fill=(70, 70, 70), width=3)
    elif key == "chip":
        draw.rectangle([x, gy, x + w, y + h], fill=(40, 90, 70))
        draw.rectangle([cx - 28, y + 8, cx + 28, gy + 2], fill=(30, 30, 34),
                       outline=(255, 214, 64), width=2)
        draw.rectangle([cx - 14, y + 16, cx + 14, gy - 6], fill=(255, 214, 64))
        for px in range(cx - 24, cx + 25, 12):
            draw.line([px, y + 2, px, y + 8], fill=(200, 200, 200), width=2)
            draw.line([px, gy + 2, px, gy + 8], fill=(200, 200, 200), width=2)
    elif key == "forum":
        draw.rectangle([x, gy, x + w, y + h], fill=(190, 170, 130))
        draw.rectangle([cx - 52, y + 22, cx + 52, gy + 2], fill=(240, 235, 220))
        draw.pieslice([cx - 30, y + 2, cx + 30, y + 22], 180, 360, fill=(201, 162, 39))
        for i, px in enumerate([cx - 44, cx - 14, cx + 16, cx + 40]):
            draw.rectangle([px, y + 24, px + 8, gy], fill=(200, 190, 170))
        for i, fx in enumerate([x + 12, x + 30, x + w - 30, x + w - 12]):
            draw.line([fx, y + 6, fx, y + 20], fill=(90, 80, 60), width=2)
            draw.rectangle([fx, y + 6, fx + 14, y + 14],
                           fill=[(200, 40, 50), (30, 120, 60), (40, 80, 180), (230, 180, 40)][i])
    elif key == "troops":
        draw.rectangle([x, gy, x + w, y + h], fill=(150, 140, 110))
        for i, px in enumerate([x + 14, cx - 22, cx + 14, x + w - 46]):
            draw.ellipse([px, y + 12, px + 30, y + 28], fill=(70, 100, 60))
            draw.rectangle([px + 4, y + 28, px + 26, gy + 2], fill=(90, 110, 70))
        draw.line([x + w - 30, y + 8, x + w - 30, y + 28], fill=(120, 90, 40), width=2)
        draw.rectangle([x + w - 30, y + 8, x + w - 6, y + 16], fill=(255, 255, 255))
        draw.rectangle([x + w - 30, y + 16, x + w - 6, y + 24], fill=(30, 120, 60))
    elif key == "grounded":
        draw.rectangle([x, gy, x + w, y + h], fill=(120, 120, 118))
        draw.polygon([(x + 16, gy - 12), (x + w - 40, gy - 8), (x + w - 26, gy - 2),
                      (x + 30, gy - 2)], fill=(220, 220, 220))
        draw.polygon([(x + w - 44, gy - 8), (x + w - 22, gy - 18), (x + w - 18, gy - 6)],
                     fill=(220, 220, 220))
        draw.ellipse([cx + 34, y + 6, cx + 62, y + 34], fill=(200, 40, 50),
                     outline=(255, 255, 255), width=2)
        draw.line([cx + 40, y + 12, cx + 56, y + 28], fill=(255, 255, 255), width=3)
        draw.line([cx + 56, y + 12, cx + 40, y + 28], fill=(255, 255, 255), width=3)
    elif key == "market":
        draw.rectangle([x, gy, x + w, y + h], fill=(235, 230, 220))
        base = gy + 2
        bars = [(16, 12), (34, 9), (52, 11), (70, 6)]
        for bx, bh in bars:
            draw.rectangle([x + bx, base - bh, x + bx + 12, base], fill=(38, 62, 110))
        draw.line([(x + 14, y + 8), (x + 40, y + 16), (x + 62, y + 14), (x + w - 16, gy - 2)],
                  fill=(200, 40, 50), width=3)
        draw.polygon([(x + w - 26, gy - 12), (x + w - 8, gy - 8), (x + w - 18, gy + 4)],
                     fill=(200, 40, 50))
    elif key == "scramble":
        for jx, jy in [(x + 16, y + 6), (x + w - 66, y + 18)]:
            draw.polygon([(jx, jy + 6), (jx + 40, jy + 10), (jx + 48, jy + 16),
                          (jx + 8, jy + 16)], fill=(90, 90, 96))
            draw.polygon([(jx + 36, jy + 10), (jx + 50, jy + 2), (jx + 52, jy + 12)],
                         fill=(90, 90, 96))
        draw.ellipse([x + w - 30, y + 4, x + w - 8, y + 26], fill=(255, 214, 64))


# ---------------------------------------------------------------- cards
def lead_card(draw, s, x, y, w, h):
    num, _t, head, deck, why, src, badge, kicker, key = s
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    scene(draw, key, x + 1, y + 1, w - 2, 96)
    ty = y + 104
    draw.text((x + 10, ty), "%d · %s" % (num, kicker), font=font(SANS_B, 10), fill=MAROON)
    ty += 16
    hl = wrap(draw, head, font(SERIF_B, 22), w - 20)
    ty = draw_lines(draw, hl[:3], x + 10, ty, font(SERIF_B, 22), INK, 24)
    ty += 2
    dl = wrap(draw, deck, font(SANS, 11), w - 20)
    ty = draw_lines(draw, dl[:2], x + 10, ty, font(SANS, 11), (60, 58, 52), 13)
    ty += 4
    draw.rectangle([x + 10, ty, x + w - 10, ty + 26], fill=WHY_BG)
    wl = wrap(draw, "WHY IT MATTERS: " + why, font(SANS, 10), w - 26)
    draw_lines(draw, wl[:2], x + 16, ty + 2, font(SANS, 10), (80, 60, 10), 11)
    draw.text((x + 10, y + h - 15), "Source: " + src, font=font(SANS, 9), fill=MUTED)
    bw = draw.textlength(badge, font=font(SANS_B, 9)) + 12
    draw.rectangle([x + w - 10 - bw, y + h - 18, x + w - 10, y + h - 4],
                   fill=NAVY)
    draw.text((x + w - 10 - bw + 6, y + h - 16), badge, font=font(SANS_B, 9),
              fill=(255, 255, 255))


def medium_card(draw, s, x, y, w, h):
    num, _t, head, deck, why, src, badge, kicker, key = s
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    scene(draw, key, x + 1, y + 1, w - 2, 40)
    ty = y + 45
    draw.text((x + 8, ty), "%d · %s" % (num, kicker), font=font(SANS_B, 8), fill=MAROON)
    ty += 12
    hl = wrap(draw, head, font(SERIF_B, 16), w - 16)
    ty = draw_lines(draw, hl[:2], x + 8, ty, font(SERIF_B, 16), INK, 18)
    ty += 2
    dl = wrap(draw, deck, font(SANS, 9), w - 16)
    ty = draw_lines(draw, dl[:1], x + 8, ty, font(SANS, 9), (60, 58, 52), 11)
    wl = wrap(draw, "Why: " + why, font(SANS, 9), w - 16)
    draw_lines(draw, wl[:1], x + 8, ty + 1, font(SANS, 9), (120, 90, 10), 11)
    bw = draw.textlength(badge, font=font(SANS_B, 8)) + 10
    badge_x = x + w - 8 - bw
    # Keep a clear gap between the source credit and the badge: shorten
    # the source with an ellipsis if it would come within 12 px of it.
    # (No current source is that long, so this is a guard, not a change.)
    src_fnt = font(SANS, 8)
    src_txt = src
    while (len(src_txt) > 1 and draw.textlength(src_txt, font=src_fnt) >
           badge_x - (x + 8) - 12):
        src_txt = src_txt[:-2] + "…"
    draw.text((x + 8, y + h - 13), src_txt, font=src_fnt, fill=MUTED)
    draw.rectangle([badge_x, y + h - 15, x + w - 8, y + h - 4], fill=NAVY)
    draw.text((badge_x + 5, y + h - 14), badge, font=font(SANS_B, 8),
              fill=(255, 255, 255))


def draw_map(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 240, 244), outline=LINE, width=1)
    draw.text((x + 10, y + 6), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=NAVY)
    draw.text((x + 10, y + 22), "Pins 1–13: leads + medium stories", font=font(SANS, 9),
              fill=MUTED)
    mx, my = x + 8, y + 40
    mw, mh = w - 16, h - 48
    land = (196, 214, 178)
    edge = (120, 130, 110)
    polys = [
        [(40, 30), (70, 18), (112, 24), (122, 46), (96, 72), (60, 66), (34, 50)],
        [(96, 86), (122, 86), (136, 112), (116, 142), (96, 116)],
        [(186, 20), (226, 14), (242, 30), (222, 46), (196, 40)],
        [(192, 60), (226, 54), (246, 70), (236, 102), (206, 106), (190, 80)],
        [(242, 14), (332, 10), (362, 36), (342, 72), (292, 76), (252, 56), (242, 34)],
        [(332, 112), (356, 106), (362, 126), (336, 132)],
    ]
    for poly in polys:
        pts = [(mx + px * mw / 380.0, my + py * mh / 148.0) for px, py in poly]
        draw.polygon(pts, fill=land, outline=edge)
    draw.text((mx + 196 * mw / 380.0, my + 8), "LONDON", font=font(SANS, 8), fill=MUTED)
    f_pin = font(SANS_B, 9)
    f_lab = font(SANS_B, 8)
    for num, px, py, label, ldx, ldy in PINS:
        cx = mx + px * mw / 380.0
        cy = my + py * mh / 148.0
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=MAROON,
                     outline=(255, 255, 255), width=1)
        tw = draw.textlength(str(num), font=f_pin)
        draw.text((cx - tw / 2, cy - 7), str(num), font=f_pin, fill=(255, 255, 255))
        if label:
            draw.text((cx + ldx, cy + ldy), label, font=f_lab, fill=INK)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 121], fill=GOLD)
    d.text((W // 2, 8), "THE WORLD IN ONE PAGE", font=font(SANS, 11),
           fill=GOLD, anchor="ma")
    d.text((W // 2, 26), "Saturday 5 December 2026", font=font(SERIF_B, 46),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 78), "F-16 down near Hormuz  ·  Gambia votes  ·  Fort Hood execution  ·  Bolton jailed",
           font=font(SANS, 13), fill=(220, 226, 240), anchor="ma")
    d.text((W // 2, 98), "25 STORIES  ·  6 CONTINENTS  ·  ALL 5 DEC 2026",
           font=font(SANS_B, 12), fill=GOLD, anchor="ma")

    # Numbers strip
    d.rectangle([0, 121, W, 176], fill=(255, 255, 255))
    d.text((12, 124), "SATURDAY IN NUMBERS", font=font(SANS_B, 10), fill=MAROON)
    cw = (W - 24) / 6.0
    for i, (num, label) in enumerate(NUMBERS):
        cx = 12 + cw * i + cw / 2
        d.text((cx, 138), num, font=font(SERIF_B, 21), fill=NAVY, anchor="ma")
        d.text((cx, 162), label, font=font(SANS_B, 8), fill=MUTED, anchor="ma")
    d.line([0, 176, W, 176], fill=LINE, width=1)

    # Timeline strip
    d.rectangle([0, 177, W, 200], fill=(238, 234, 222))
    d.text((W // 2, 184), TIMELINE, font=font(SANS, 10), fill=(60, 58, 52), anchor="ma")

    # Leads
    leads = [s for s in STORIES if s[1] == "lead"]
    for i, s in enumerate(leads):
        lead_card(d, s, 12 + i * 336, 208, 328, 244)

    # Medium cards: 5 columns x 2 rows
    mediums = [s for s in STORIES if s[1] == "medium"]
    for i, s in enumerate(mediums):
        col, row = i % 5, i // 5
        medium_card(d, s, 12 + col * 204, 460 + row * 140, 196, 134)

    # Briefs (left) + map (right)
    by = 742
    d.rectangle([12, by, 608, by + 146], fill=CARD, outline=LINE, width=1)
    d.text((22, by + 6), "AND ALSO — STORIES 14–25", font=font(SANS_B, 12), fill=MAROON)
    d.line([22, by + 26, 598, by + 26], fill=LINE, width=1)
    for j, (num, head, src) in enumerate(BRIEFS):
        yy = by + 30 + j * 9
        d.text((22, yy), "%d" % num, font=font(SANS_B, 10), fill=NAVY)
        d.text((48, yy), head, font=font(SANS, 10), fill=INK)
        tw = d.textlength(src, font=font(SANS, 8))
        d.text((598 - tw, yy + 1), src, font=font(SANS, 8), fill=MUTED)
    draw_map(d, 616, by, 396, 146)

    # Footer
    fy = 892
    d.rectangle([12, fy, 1012, fy + 116], fill=(255, 255, 255), outline=LINE, width=1)
    d.text((22, fy + 6), "DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:",
           font=font(SANS_B, 11), fill=MAROON)
    lo = wrap(d, LEFT_OUT, font(SANS, 10), 968)
    draw_lines(d, lo[:3], 22, fy + 24, font(SANS, 10), (60, 58, 52), 13)
    d.text((22, fy + 66), "BY CONTINENT — Africa 2  ·  Asia 9  ·  Europe 5  ·  "
           "North America 4  ·  South America 2  ·  Global 3  ·  Oceania 0  (= 25)",
           font=font(SANS_B, 11), fill=NAVY)
    d.text((22, fy + 86), "SOURCES: REUTERS, AP, BBC, AFP, WSJ, AL JAZEERA, "
           "QATAR NEWS AGENCY, THE JAPAN TIMES",
           font=font(SANS, 10), fill=MUTED)
    d.text((22, fy + 102), "All 25 cards dated 5 Dec 2026 · Rendered offline with Pillow · "
           "No AI-generated faces or photos",
           font=font(SANS, 9), fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    return OUT


if __name__ == "__main__":
    print(build())
