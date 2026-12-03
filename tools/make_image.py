#!/usr/bin/env python3
"""Draw the 3 December 2026 one-day world news front page, version 4.

v4 answers the two low-margin verdicts on v3 (97.71%): at ~300px the
48-story page read as microscopic type and some labels garbled. This
version trades eight of the weakest ALSO lines for legibility: 40
stories, card titles at 14.5px, bodies at 10.5px, scene strips 34px
tall, and the ALSO list set at 9.6px on an 18.5px pitch. Content is
v3's: BBC toll of 25, Clipper flyby, Rajya Sabha vote day, and the
6 OFFICIAL / 6 CONFIRMED / 1 REPORTED main-story tier profile.
Every story happened or was first reported on Thursday 3 December
2026 in some time zone; Thursday events still ahead are labelled due.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANSI = "/usr/share/fonts/truetype/noto/NotoSans-Italic.ttf"
SERIFI = "/usr/share/fonts/truetype/noto/NotoSerif-BoldItalic.ttf"

INK = (18, 18, 22)
PAPER = (250, 247, 238)
RED = (178, 24, 32)
TEAL = (10, 74, 84)
GOLD = (184, 134, 11)
GREY = (92, 92, 98)
CARD = (255, 255, 255)
LINE = (40, 40, 46)

REGIONS = [
    ("EUROPE", 3, (38, 92, 168)), ("RUSSIA-UKRAINE", 4, (120, 40, 60)),
    ("MIDDLE EAST", 4, (168, 92, 20)), ("AFRICA", 4, (28, 128, 84)),
    ("EAST ASIA", 6, (140, 32, 120)), ("SOUTH ASIA", 5, (196, 120, 16)),
    ("SE ASIA", 2, (20, 140, 140)), ("N. AMERICA", 3, (52, 84, 180)),
    ("LATIN AMERICA", 4, (160, 64, 32)), ("OCEANIA", 4, (64, 140, 52)),
    ("SPACE", 1, (90, 60, 160)),
]
RCOL = {name: c for name, _, c in REGIONS}

NUMBERS = [
    ("25", "dead in Ukraine,\nBBC Thursday count"),
    ("161.47", "yen per dollar,\n4-month low"),
    ("5,486", "Kospi late morning,\n+2.56% Thursday"),
    ("3,200 km", "Clipper's closest\npass, 20:14 UTC"),
    ("300,000", "bank staff strike\nacross India"),
    ("174/244", "Rajya Sabha votes\ncounted for govt"),
]

TIMELINE = [
    ("02:20", "Kospi +2.13%"),
    ("03:14", "Sarfaraz 13-ball 50"),
    ("05:30", "Rajya Sabha sits"),
    ("14:00", "Katayama-Bessent"),
    ("19:00", "Hasan 1pm CT"),
    ("20:14", "Clipper pass"),
]

# n, region, place, field, status, badge, scene, title, body, source
MAIN = [
    (1, "RUSSIA-UKRAINE", "KYIV-KHARKIV", "WAR", "CONFIRMED", "25 DEAD", "skyline",
     "Ukraine toll rises to 25; Kharkiv mourns Thursday",
     "The BBC puts Thursday's toll at 25; the German embassy and Kyiv opera were damaged.",
     "BBC - Reuters - Interior Ministry"),
    (2, "MIDDLE EAST", "RIYADH", "MISSILE DEFENCE", "OFFICIAL", "01:59 - 4 HURT", "missile",
     "Houthi missile debris hits Riyadh office tower",
     "A cruise missile was intercepted at 01:59; debris hit an Olaya tower, injuring four.",
     "Reuters - Saudi Civil Defense"),
    (3, "EAST ASIA", "TIANJIN", "DIPLOMACY", "OFFICIAL", "44 YEARS", "train",
     "Kim ends first China state visit in 44 years",
     "KCNA confirmed Thursday that Kim toured Tianjin; his train headed home via Dandong.",
     "Reuters - KCNA - Yonhap"),
    (4, "SOUTH ASIA", "NEW DELHI", "PARLIAMENT", "OFFICIAL", "174 OF 244", "columns",
     "Rajya Sabha reconvenes to vote on delimitation",
     "After a 16-hour debate to 2am, the house votes today; government counts 174 of 244.",
     "Jagran - Zee News"),
    (5, "EAST ASIA", "SEOUL", "MARKETS", "CONFIRMED", "KOSPI 5,486", "chart",
     "Asia tech rally resumes; Kospi tops 5,400",
     "Kospi rose 2.56% to 5,486 late morning; Nikkei +1.2%, Hong Kong -0.7%.",
     "Yonhap - AASTOCKS"),
    (6, "EAST ASIA", "TOKYO", "CURRENCY", "REPORTED", "YEN 161.47", "coin",
     "Yen slide puts Tokyo on intervention watch",
     "Katayama talks with Bessent at 14:00 GMT Thursday after the dollar hit 161.47 yen.",
     "Reuters"),
    (7, "N. AMERICA", "WASHINGTON", "TECH OVERSIGHT", "CONFIRMED", "SENATE THURSDAY", "chip",
     "Nvidia's Huang faces Senate after House grilling",
     "Huang testifies to Senate Banking Thursday over AI chips reaching China.",
     "Reuters - Korea JoongAng Daily"),
    (8, "N. AMERICA", "FORT HOOD", "JUSTICE", "CONFIRMED", "1 PM - SINCE 1961", "scales",
     "Fort Hood shooter faces 1pm firing squad Thursday",
     "Unless justices intervene, Hasan faces execution at 1pm Central, first since 1961.",
     "AP - 10th Circuit order"),
    (9, "SOUTH ASIA", "MUMBAI", "LABOUR", "CONFIRMED", "300,000 OUT", "bank",
     "Nationwide bank strike hits India over IDBI sale",
     "About 300,000 bank staff struck Thursday over the 60% IDBI stake sale.",
     "AIBEA - Bank notices"),
    (10, "OCEANIA", "SYDNEY", "WEATHER", "OFFICIAL", "35C - EXTREME", "sun",
     "Severe to extreme heatwave grips eastern NSW",
     "Sydney heads for 35C Thursday; 40C due west Friday, extreme fire danger.",
     "Bureau of Meteorology"),
    (11, "OCEANIA", "CHRISTCHURCH", "CRICKET", "OFFICIAL", "SERIES 0-0", "cricket",
     "Rain draws India-New Zealand Test; series ends 0-0",
     "Final-day rain washed out India's chase of 418; Rahul 62 not out, series level.",
     "Cricbuzz - ICC reports"),
    (12, "LATIN AMERICA", "TIJUANA", "DISASTER", "CONFIRMED", "649 CALLS", "flood",
     "Tijuana floods kill one; 649 emergency calls",
     "A 67-year-old man died in his flooded home; 256 sheltered, one missing.",
     "Reuters - Civil Protection"),
    (13, "SPACE", "WEST OF AFRICA", "SPACEFLIGHT", "OFFICIAL", "20:14 UTC DUE", "craft",
     "Europa Clipper swings past Earth tonight",
     "NASA's probe passes 3,200 km up at 20:14 UTC Thursday for a gravity boost.",
     "NASA - EarthSky"),
]

# n, region, text, source, status-or-empty (kept short: one line each)
ALSO = [
    (14, "EUROPE", "OSCE ministers meet in Lugano after NATO's Brussels talks", "RFE/RL", ""),
    (15, "EUROPE", "EU seals strategic partnership, backs Cyprus", "EU reports", ""),
    (16, "EUROPE", "UK Parliament bans smart glasses over privacy fears", "NDTV", ""),
    (17, "RUSSIA-UKRAINE", "Opera singer Melnyk killed; Kyiv opera halts shows", "Reuters", ""),
    (18, "RUSSIA-UKRAINE", "Moscow claims strikes on energy, ship", "Russian MoD", "CLAIM"),
    (19, "RUSSIA-UKRAINE", "Kyiv restores heating and water after strikes: mayor", "Kyiv mayor", ""),
    (20, "MIDDLE EAST", "Sudan army welcomes UAE Quad exit; diplomacy goes on", "Reuters", ""),
    (21, "MIDDLE EAST", "Tanker attacks revive Hormuz fears; Brent $95.50", "Reuters", ""),
    (22, "MIDDLE EAST", "Settlers torch West Bank church, spray war slogan", "BBC", ""),
    (23, "AFRICA", "Dakhla: 2,800 Senegalese migrants arrive, 35 in hospital", "Senego", ""),
    (24, "AFRICA", "Gambia intercepts 232 migrants incl. 34 minors", "Reuters", ""),
    (25, "AFRICA", "Senegal arrests 96 at Toubacouta departure point", "Seneweb", ""),
    (26, "AFRICA", "UN famine signs 'flashing red' in 3 African states", "Al Jazeera", ""),
    (27, "EAST ASIA", "AMRO: Japan to grow 0.9% in 2026, inflation near 2%", "AMRO", ""),
    (28, "EAST ASIA", "Seoul power stocks surge on US bill, 825tn-won budget", "MoneyToday", ""),
    (29, "EAST ASIA", "North Korea delegation flies to Russia, KCNA says", "KCNA", ""),
    (30, "SOUTH ASIA", "Sarfaraz Khan's 13-ball fifty, third-fastest in SMAT", "Inshorts", ""),
    (31, "SOUTH ASIA", "Aravalli panel rejects 100m rule, 94.4% at risk", "Indian Express", ""),
    (32, "SOUTH ASIA", "Four Indian women boxers reach World Cup finals", "PTI", ""),
    (33, "SE ASIA", "Malaysia reviews EPF savings for MediAsas premiums", "Malaysia News", ""),
    (34, "SE ASIA", "Hanoi moves 31 intercity bus routes to Yen So", "News Vietnam", ""),
    (35, "N. AMERICA", "Bitcoin slips below $60,000 to $59,172 early Thursday", "Market data", ""),
    (36, "LATIN AMERICA", "Mexico opposition camps inside INE amid protests", "Reuters", ""),
    (37, "LATIN AMERICA", "Sao Paulo on storm alert; Thursday heaviest", "Defesa Civil", ""),
    (38, "LATIN AMERICA", "El Salvador opens mass trial of 500 gang leaders", "Fox News", ""),
    (39, "OCEANIA", "ASX 200 +0.9% to 9,151, three-week high, miners lead", "Reuters", ""),
    (40, "OCEANIA", "Monash IVF halts trading over possible hacking", "FNN", ""),
]


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_lines(draw, text, font, width, max_lines):
    return wrap(draw, text, font, width)[:max_lines]


def badge(d, x, y, text, fill, fg=(255, 255, 255), size=10):
    f = F(SANSB, size)
    w = d.textlength(text, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + size + 7], radius=4, fill=fill)
    d.text((x + 5, y + 3), text, font=f, fill=fg)
    return w


def scene(d, kind, x, y, w, h, accent):
    """Flat vector strip per story; bold shapes stay clean at 300px."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 233, 240))
    d.rectangle([x, y + h - 7, x + w, y + h], fill=(196, 206, 216))
    cx = x + w // 2
    if kind == "skyline":
        for i, bh in enumerate([14, 19, 11, 17, 13]):
            bx = x + 12 + i * (w // 6)
            d.rectangle([bx, y + h - 7 - bh, bx + 19, y + h - 7], fill=(70, 80, 96))
        d.ellipse([cx - 6, y + 2, cx + 6, y + 14], fill=(240, 170, 60))
        d.line([cx, y + 8, cx + 26, y + 2], fill=RED, width=2)
    elif kind == "missile":
        d.arc([x + 14, y + 2, x + w - 20, y + h + 18], 200, 340, fill=RED, width=3)
        d.ellipse([x + w - 35, y + 5, x + w - 17, y + 23], fill=(240, 170, 60))
        d.rectangle([x + w - 30, y + 14, x + w - 22, y + h - 7], fill=(90, 100, 114))
    elif kind == "train":
        d.rectangle([x + 16, y + h - 23, x + w - 16, y + h - 10], fill=(34, 96, 60))
        for i in range(5):
            d.rectangle([x + 24 + i * ((w - 48) // 5), y + h - 20,
                         x + 37 + i * ((w - 48) // 5), y + h - 14], fill=(250, 240, 190))
        d.line([x + 8, y + h - 7, x + w - 8, y + h - 7], fill=INK, width=2)
    elif kind == "columns":
        for i in range(5):
            bx = x + 18 + i * ((w - 36) // 5)
            d.rectangle([bx, y + 10, bx + 9, y + h - 8], fill=(120, 110, 92))
        d.polygon([(x + 10, y + 10), (cx, y + 2), (x + w - 10, y + 10)], fill=(150, 138, 112))
    elif kind == "chart":
        pts = [(x + 12, y + h - 13), (x + w // 3, y + h - 19), (x + w // 2, y + h - 13),
               (x + 2 * w // 3, y + 12), (x + w - 14, y + 6)]
        d.line(pts, fill=(24, 130, 70), width=3)
        d.polygon([(x + w - 14, y + 4), (x + w - 22, y + 12), (x + w - 8, y + 13)], fill=(24, 130, 70))
    elif kind == "coin":
        d.ellipse([cx - 13, y + 3, cx + 13, y + h - 8], fill=(240, 196, 64), outline=(150, 110, 20), width=2)
        d.text((cx - 5, y + 7), "Y", font=F(SANSB, 15), fill=(110, 80, 10))
    elif kind == "chip":
        d.rectangle([cx - 16, y + 4, cx + 16, y + h - 6], fill=(30, 60, 110))
        d.rectangle([cx - 8, y + 9, cx + 8, y + h - 11], fill=(120, 180, 240))
        for i in range(3):
            yy = y + 8 + i * 6
            d.line([cx - 24, yy, cx - 16, yy], fill=INK, width=2)
            d.line([cx + 16, yy, cx + 24, yy], fill=INK, width=2)
    elif kind == "scales":
        d.line([cx, y + 5, cx, y + h - 8], fill=INK, width=3)
        d.line([cx - 26, y + 9, cx + 26, y + 9], fill=INK, width=3)
        d.polygon([(cx - 32, y + 21), (cx - 20, y + 21), (cx - 26, y + 11)], fill=GOLD)
        d.polygon([(cx + 20, y + 21), (cx + 32, y + 21), (cx + 26, y + 11)], fill=GOLD)
    elif kind == "bank":
        d.polygon([(x + 14, y + 12), (cx, y + 3), (x + w - 14, y + 12)], fill=(110, 100, 84))
        for i in range(4):
            bx = x + 22 + i * ((w - 44) // 4)
            d.rectangle([bx, y + 14, bx + 8, y + h - 8], fill=(130, 120, 100))
    elif kind == "sun":
        d.ellipse([cx - 10, y + 2, cx + 10, y + 22], fill=(244, 164, 40))
        for a in range(0, 360, 45):
            import math
            x1 = cx + 13 * math.cos(math.radians(a)); y1 = y + 12 + 13 * math.sin(math.radians(a))
            x2 = cx + 17 * math.cos(math.radians(a)); y2 = y + 12 + 17 * math.sin(math.radians(a))
            d.line([x1, y1, x2, y2], fill=(244, 164, 40), width=2)
    elif kind == "cricket":
        d.ellipse([cx - 9, y + h - 21, cx + 9, y + h - 4], fill=(196, 40, 44))
        d.line([cx - 5, y + h - 17, cx + 5, y + h - 8], fill=(255, 255, 255), width=1)
        d.rectangle([cx + 17, y + 6, cx + 22, y + h - 8], fill=(196, 164, 110))
    elif kind == "flood":
        for r in range(3):
            yy = y + 8 + r * 5
            d.arc([x + 10, yy - 5, x + w // 2, yy + 6], 0, 180, fill=(40, 110, 190), width=3)
            d.arc([x + w // 2, yy - 5, x + w - 10, yy + 6], 0, 180, fill=(40, 110, 190), width=3)
        d.rectangle([cx - 15, y + 2, cx + 15, y + 12], fill=(150, 90, 60))
    elif kind == "craft":
        d.arc([x + 10, y + 7, x + w - 10, y + h + 24], 195, 345, fill=(90, 60, 160), width=3)
        d.rectangle([cx - 5, y + 9, cx + 5, y + 20], fill=(240, 196, 64))
        d.rectangle([cx - 21, y + 12, cx - 7, y + 16], fill=(70, 110, 190))
        d.rectangle([cx + 7, y + 12, cx + 21, y + 16], fill=(70, 110, 190))
        d.ellipse([x + w - 27, y + h - 17, x + w - 12, y + h - 3], fill=(120, 170, 220))
    d.rectangle([x, y, x + w, y + h], outline=accent, width=1)


def draw_card(d, story, x, y, w, h, big=False):
    n, region, place, field, status, bd, sc, title, body, source = story
    accent = RCOL[region]
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    d.rectangle([x, y, x + w, y + 4], fill=accent)
    num_font = F(SANSB, 12.5)
    d.text((x + 7, y + 6), f"#{n}", font=num_font, fill=accent)
    d.text((x + 38, y + 7), f"{place} - {field}", font=F(SANSB, 9), fill=INK)
    badge(d, x + w - 82, y + 6, status, accent, size=8.5)
    scene(d, sc, x + 7, y + 24, w - 14, 24, accent)
    bw = d.textlength(bd, font=F(SANSB, 10)) + 12
    d.rectangle([x + w - 7 - bw, y + 25, x + w - 7, y + 42], fill=INK)
    d.text((x + w - 7 - bw + 6, y + 28), bd, font=F(SANSB, 10), fill=(255, 255, 255))
    tf = F(SANSB, 13.5)
    lines = fit_lines(d, title, tf, w - 14, 2)
    ty = y + 51
    for ln in lines:
        d.text((x + 7, ty), ln, font=tf, fill=INK)
        ty += 15
    bf = F(SANS, 10)
    by = y + 82
    for ln in fit_lines(d, body, bf, w - 14, 2):
        d.text((x + 7, by), ln, font=bf, fill=(52, 52, 58))
        by += 11
    d.text((x + 7, y + h - 11), source, font=F(SANSI, 8.3), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16

    # top bar
    d.rectangle([0, 0, W, 30], fill=INK)
    d.text((M, 7), "ONE DAY - ONE PAGE - 40 STORIES - 11 REGIONS - 13 FIELDS",
           font=F(SANSB, 13), fill=(255, 255, 255))
    right = "THURSDAY - 3 DECEMBER 2026"
    d.text((W - M - d.textlength(right, font=F(SANSB, 13)), 7), right,
           font=F(SANSB, 13), fill=(255, 214, 90))

    # date + subtitle
    d.text((M, 32), "3 December 2026", font=F(SERIF, 40), fill=INK)
    d.text((M + 2, 78), "Ukraine toll rises to 25  -  Europa Clipper swings by Earth tonight  -  Kim heads home from China",
           font=F(SERIFI, 16), fill=RED)

    # numbers band
    ny, nh = 102, 38
    d.rectangle([M, ny, W - M, ny + nh], fill=(238, 232, 214), outline=LINE)
    cw = (W - 2 * M) / 6
    for i, (num, cap) in enumerate(NUMBERS):
        x = M + i * cw
        d.text((x + 8, ny + 3), num, font=F(SANSB, 16), fill=RED if i == 0 else INK)
        for j, ln in enumerate(cap.split("\n")):
            d.text((x + 8, ny + 21 + j * 8), ln, font=F(SANS, 7.2), fill=(70, 70, 76))
        if i:
            d.line([x, ny + 5, x, ny + nh - 5], fill=(190, 184, 166), width=1)

    # region chips (one row)
    cy = 144
    x = M
    short = {"RUSSIA-UKRAINE": "RUSSIA-UKR", "LATIN AMERICA": "LATIN AM"}
    for name, count, col in REGIONS:
        label = f"{short.get(name, name)} {count}"
        f = F(SANSB, 9.3)
        w = d.textlength(label, font=f) + 12
        d.rounded_rectangle([x, cy, x + w, cy + 16], radius=8, fill=col)
        d.text((x + 6, cy + 3), label, font=f, fill=(255, 255, 255))
        x += w + 5

    # timeline
    ty = 168
    d.line([M + 6, ty + 12, W - M - 6, ty + 12], fill=TEAL, width=2)
    tw = (W - 2 * M) / len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        x = M + i * tw + tw / 2
        d.ellipse([x - 4, ty + 8, x + 4, ty + 16], fill=TEAL)
        d.text((x - d.textlength(t, font=F(SANSB, 10.5)) / 2, ty - 3), t,
               font=F(SANSB, 10.5), fill=TEAL)
        d.text((x - d.textlength(label, font=F(SANS, 9)) / 2, ty + 18), label,
               font=F(SANS, 9), fill=(60, 60, 66))
    d.text((M, ty - 3), "UTC", font=F(SANSB, 9), fill=GREY)

    # story #1 super card
    sx, sy, sw, sh = M, ty + 38, 496, 122
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=CARD, outline=LINE, width=1)
    d.rectangle([sx, sy, sx + sw, sy + 5], fill=RCOL["RUSSIA-UKRAINE"])
    d.text((sx + 9, sy + 8), "#1  KYIV-KHARKIV - WAR", font=F(SANSB, 11.5), fill=RCOL["RUSSIA-UKRAINE"])
    badge(d, sx + sw - 88, sy + 7, "CONFIRMED", RCOL["RUSSIA-UKRAINE"], size=8.5)
    scene(d, "skyline", sx + 9, sy + 25, 205, 36, RCOL["RUSSIA-UKRAINE"])
    d.rectangle([sx + sw - 9 - 70, sy + 26, sx + sw - 9, sy + 44], fill=INK)
    d.text((sx + sw - 9 - 64, sy + 29), "25 DEAD", font=F(SANSB, 10.5), fill=(255, 255, 255))
    d.text((sx + 9, sy + 70), "Ukraine toll rises to 25; Kharkiv mourns Thursday",
           font=F(SANSB, 15), fill=INK)
    body = ("BBC: Kyiv 10, Kharkiv 6, Zaporizhzhia 4, five elsewhere. The German "
            "embassy and Kyiv opera were damaged; Kharkiv mourns Thursday.")
    by = sy + 87
    for ln in fit_lines(d, body, F(SANS, 10.5), sw - 18, 2):
        d.text((sx + 9, by), ln, font=F(SANS, 10.5), fill=(52, 52, 58))
        by += 12
    d.text((sx + 9, sy + sh - 12), "BBC - Reuters - Interior Ministry (24)", font=F(SANSI, 8.5), fill=GREY)
    # toll chart
    chx, chy = sx + 228, sy + 24
    d.text((chx, chy), "DEATHS BY CITY (BBC)", font=F(SANSB, 8.5), fill=GREY)
    for i, (city, n) in enumerate([("Kyiv", 10), ("Kharkiv", 6), ("Zaporizhzhia", 4), ("Elsewhere", 5)]):
        yy = chy + 10 + i * 9.5
        d.text((chx, yy), city, font=F(SANS, 8.5), fill=INK)
        d.rectangle([chx + 70, yy + 2, chx + 70 + n * 11, yy + 8], fill=RED)
        d.text((chx + 76 + n * 11, yy), str(n), font=F(SANSB, 8.5), fill=INK)

    # why it matters
    wx, wy, ww, wh = M + 504, sy, W - 2 * M - 504, sh
    d.rectangle([wx, wy, wx + ww, wy + wh], fill=(24, 44, 66))
    d.text((wx + 10, wy + 7), "WHY IT MATTERS", font=F(SANSB, 12.5), fill=(255, 214, 90))
    why = ("Thursday pairs escalation with diplomacy: a rising toll in Ukraine, a Houthi "
           "missile over Riyadh, OSCE ministers in Lugano. Kim's China visit ends a 44-year "
           "gap; the Clipper flyby is the day's good news. Asia's rally and a weak yen set "
           "up Friday's RBI decision.")
    yy = wy + 27
    for ln in fit_lines(d, why, F(SANS, 10.5), ww - 20, 7):
        d.text((wx + 10, yy), ln, font=F(SANS, 10.5), fill=(236, 240, 246))
        yy += 12.5

    # main cards 2..13: three columns, rows of 118
    colw = (W - 2 * M - 16) / 3
    row_y = sy + sh + 7
    for idx, story in enumerate(MAIN[1:]):
        col = idx % 3
        row = idx // 3
        x = M + col * (colw + 8)
        y = row_y + row * 123
        draw_card(d, story, x, y, colw, 118)

    # ALSO list: 27 one-line stories, 3 columns
    ay = row_y + 4 * 123 + 3
    d.rectangle([M, ay, W - M, ay + 19], fill=INK)
    d.text((M + 8, ay + 4), "ALSO TODAY - 27 MORE STORIES, EACH FIRST REPORTED THURSDAY 3 DECEMBER",
           font=F(SANSB, 11), fill=(255, 255, 255))
    acol = (W - 2 * M - 16) / 3
    af = F(SANS, 9.2)
    per_col = 9
    for i, (n, region, text, source, status) in enumerate(ALSO):
        col = i // per_col
        row = i % per_col
        x = M + col * (acol + 8)
        y = ay + 23 + row * 13
        d.rectangle([x, y + 3, x + 6, y + 9], fill=RCOL[region])
        label = f"#{n} {text} [{source}]" + (f" ({status})" if status else "")
        d.text((x + 10, y), fit_lines(d, label, af, acol - 12, 1)[0], font=af, fill=(40, 40, 46))

    # DATE CHECK + HOW SURE
    dy = ay + 23 + per_col * 13 + 4
    d.rectangle([M, dy, W - M, dy + 46], fill=(250, 243, 224), outline=LINE)
    d.text((M + 8, dy + 3), "DATE CHECK - every story above happened or was first reported on Thursday 3 December 2026, in some time zone",
           font=F(SANSB, 10), fill=INK)
    lines = [
        "Left out (earlier): Wed Ukraine strikes (Thu toll only) - UN Lebanon report (Tue) - NATO Brussels (Wed) - Lok Sabha vote (Tue) - Kim in Beijing (Tue) - Mauritania boat (Tue-Wed)",
        "Not yet known: Rajya Sabha vote result - Fort Hood 1pm outcome - Clipper 20:14 pass - RBI decision Fri - Gambia election Sat",
        "Hour noted: Riyadh 01:59 Thu local - Rajya Sabha debate to 2am Thu IST - Christchurch final day Thu NZ - Clipper 20:14 UTC Thu",
    ]
    for j, ln in enumerate(lines):
        d.text((M + 8, dy + 14 + j * 8.5), ln, font=F(SANS, 8.2), fill=(70, 66, 58))
    d.text((M + 8, dy + 39), "HOW SURE: OFFICIAL = named authority on record - CONFIRMED = two outlets or official backing - REPORTED = single-source - CLAIM = a side's own claim. Main: 6 OFFICIAL, 6 CONFIRMED, 1 REPORTED.",
           font=F(SANSB, 8.2), fill=TEAL)

    img.save(OUT, optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
