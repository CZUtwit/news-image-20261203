#!/usr/bin/env python3
"""Draw the 3 December 2026 one-day world news front page (1024x1024 PNG).

Layout follows the eight-day champion template studied in winners-layouts.md:
masthead counts, huge serif date, three-story subtitle, numbers band, region
chips, UTC timeline, 13 main cards in 13 fields (No.1 wide card with a data
chart and WHY IT MATTERS), world map, ALSO list with a source on every line,
and a DATE CHECK box that excludes earlier, later and hour-unproven stories.
Every story below happened or was first reported on Thursday 3 December 2026
in some time zone; Wednesday events appear only where Thursday brought the
new fact (a toll, a mourning day, a KCNA confirmation), and the box says so.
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
    ("EUROPE", 4, (38, 92, 168)), ("RUSSIA-UKRAINE", 3, (120, 40, 60)),
    ("MIDDLE EAST", 4, (168, 92, 20)), ("AFRICA", 4, (28, 128, 84)),
    ("EAST ASIA", 6, (140, 32, 120)), ("SOUTH ASIA", 6, (196, 120, 16)),
    ("SE ASIA", 3, (20, 140, 140)), ("N. AMERICA", 4, (52, 84, 180)),
    ("LATIN AMERICA", 3, (160, 64, 32)), ("OCEANIA", 3, (64, 140, 52)),
]
RCOL = {name: c for name, _, c in REGIONS}

NUMBERS = [
    ("24", "dead in Ukraine;\ntoll rose Thursday"),
    ("161.47", "yen per dollar,\n4-month low"),
    ("5,463", "Kospi late morning,\n+2.13% Thursday"),
    ("$95.50", "Brent crude on\nHormuz fears"),
    ("300,000", "bank staff strike\nacross India"),
    ("2,800", "Senegalese migrants\ntaken in at Dakhla"),
]

TIMELINE = [
    ("00:00", "Nikkei opens +0.33%"),
    ("00:44", "Bitcoin $59,172"),
    ("02:20", "Kospi +2.13%"),
    ("03:14", "Sarfaraz 13-ball 50"),
    ("14:00", "Katayama-Bessent due"),
    ("19:00", "Hasan 1pm CT due"),
]

# n, region, place, field, status, badge, scene, title, body, source
MAIN = [
    (1, "RUSSIA-UKRAINE", "KYIV-KHARKIV", "WAR", "CONFIRMED", "24 DEAD", "skyline",
     "Ukraine toll rises to 24; Kharkiv mourns Thursday",
     "Thursday's count reached 24; the German embassy and Kyiv opera were damaged.",
     "Reuters - BBC - Interior Ministry"),
    (2, "MIDDLE EAST", "RIYADH", "MISSILE DEFENCE", "OFFICIAL", "01:59 - 4 HURT", "missile",
     "Houthi missile debris hits Riyadh office tower",
     "Defences intercepted a cruise missile at 01:59 Thursday; debris struck an Olaya tower, injuring four.",
     "Reuters - Saudi Civil Defense"),
    (3, "EAST ASIA", "TIANJIN", "DIPLOMACY", "OFFICIAL", "44 YEARS", "train",
     "Kim ends first China state visit in 44 years",
     "KCNA confirmed Thursday that Kim toured Tianjin; his train headed home via Dandong on Thursday.",
     "Reuters - KCNA - Yonhap"),
    (4, "SOUTH ASIA", "NEW DELHI", "PARLIAMENT", "OFFICIAL", "2 AM - VOTE DUE", "columns",
     "Rajya Sabha debates to 2am; delimitation vote due",
     "A 16-hour debate ran to 2am Thursday on bills lifting the Lok Sabha from 543 to 850 seats.",
     "ANI - Parliament reports"),
    (5, "EAST ASIA", "SEOUL", "MARKETS", "REPORTED", "KOSPI 5,463", "chart",
     "Asia tech rally resumes; Kospi tops 5,400",
     "Kospi rose 2.13% to 5,462.92 late Thursday morning; Nikkei added 0.9% and Taiex 1.1%.",
     "Yonhap - WSJ"),
    (6, "EAST ASIA", "TOKYO", "CURRENCY", "REPORTED", "YEN 161.47", "coin",
     "Yen slide puts Tokyo on intervention watch",
     "Katayama lines up online talks with Bessent at 14:00 GMT Thursday after the dollar hit 161.47 yen.",
     "Reuters"),
    (7, "N. AMERICA", "WASHINGTON", "TECH OVERSIGHT", "REPORTED", "SENATE THURSDAY", "chip",
     "Nvidia's Huang faces Senate after House grilling",
     "Huang testifies to Senate Banking on Thursday over AI chips reaching China, after House questioning.",
     "Reuters - Korea JoongAng Daily"),
    (8, "N. AMERICA", "FORT HOOD", "JUSTICE", "REPORTED", "1 PM - SINCE 1961", "scales",
     "Fort Hood shooter faces 1pm firing squad Thursday",
     "Unless justices intervene, Hasan faces execution at 1pm Central, first since 1961.",
     "AP - 10th Circuit order"),
    (9, "SOUTH ASIA", "MUMBAI", "LABOUR", "REPORTED", "300,000 OUT", "bank",
     "Nationwide bank strike hits India over IDBI sale",
     "About 300,000 bank staff struck Thursday against selling a 60% IDBI stake linked to Fairfax.",
     "Bank notices - AIBEA"),
    (10, "OCEANIA", "SYDNEY", "WEATHER", "OFFICIAL", "35C - EXTREME", "sun",
     "Severe to extreme heatwave grips eastern NSW",
     "Sydney heads for 35C Thursday; 40C due west Friday, extreme fire danger.",
     "Bureau of Meteorology"),
    (11, "OCEANIA", "CHRISTCHURCH", "CRICKET", "OFFICIAL", "SERIES 0-0", "cricket",
     "Rain draws India-New Zealand Test; series ends 0-0",
     "Final-day rain washed out India's chase of 418; Rahul 62 not out, series level.",
     "Cricbuzz - ICC reports"),
    (12, "LATIN AMERICA", "TIJUANA", "DISASTER", "REPORTED", "649 CALLS", "flood",
     "Tijuana floods kill one; 649 emergency calls",
     "A 67-year-old man died in his flooded home; 256 sheltered, one missing.",
     "Reuters - Civil Protection"),
    (13, "AFRICA", "DAKHLA", "MIGRATION", "REPORTED", "2,800 TAKEN IN", "boat",
     "Dakhla takes in 2,800 Senegalese migrants",
     "Morocco freed emergency funds; 2,800 taken in, 35 hospitalised.",
     "Senego - Seneweb"),
]

# n, region, text, source, status-or-empty
ALSO = [
    (14, "EUROPE", "OSCE ministers gather in Lugano a day after NATO's Brussels meeting", "RFE/RL", ""),
    (15, "EUROPE", "EU seals strategic partnership and backs Cyprus on energy", "EU reports", ""),
    (16, "EUROPE", "UK Parliament bans smart glasses over privacy concerns", "NDTV", ""),
    (17, "EUROPE", "EU ambassador says life in Kyiv is turning very difficult", "EU delegation", ""),
    (18, "RUSSIA-UKRAINE", "Opera singer Oleksandr Melnyk killed; Kyiv opera suspends shows", "Reuters", ""),
    (19, "RUSSIA-UKRAINE", "Moscow says it hit energy and logistics sites and a Black Sea cargo ship", "Russian MoD", "CLAIM"),
    (20, "MIDDLE EAST", "Sudan army welcomes UAE exit from Quad; Saudi says diplomacy goes on", "Reuters", ""),
    (21, "MIDDLE EAST", "Fresh tanker attacks revive Hormuz supply fears as Brent holds $95.50", "Reuters", ""),
    (22, "MIDDLE EAST", "Riyadh debris site inspected after 01:59 interception, coalition says", "SPA", ""),
    (23, "AFRICA", "Gambia intercepts 232 migrants, including 34 minors, with Spanish police", "Reuters", ""),
    (24, "AFRICA", "Senegal gendarmerie arrests 96 people at Toubacouta departure point", "Seneweb", ""),
    (25, "AFRICA", "Moroccan diaspora remittances reach 117bn dirhams through October", "Yabiladi", ""),
    (26, "EAST ASIA", "AMRO Tokyo: Japan to grow 0.9% in 2026 as inflation nears 2%", "AMRO", ""),
    (27, "EAST ASIA", "Seoul power stocks surge on US energy bill and 825tn-won budget", "MoneyToday", ""),
    (28, "EAST ASIA", "North Korea delegation led by Kim Tok Hun flies to Russia, KCNA says", "KCNA", ""),
    (29, "SOUTH ASIA", "Sarfaraz Khan hits 13-ball fifty, third-fastest in SMAT history", "Inshorts", ""),
    (30, "SOUTH ASIA", "Aravalli panel rejects 100m rule; 94.4% of mapped hills at risk", "Indian Express", ""),
    (31, "SOUTH ASIA", "Four Indian women boxers reach World Boxing Cup finals in Tashkent", "PTI", ""),
    (32, "SOUTH ASIA", "Sensex seeks recovery after two-day slide as RBI decision looms Friday", "Market reports", ""),
    (33, "SE ASIA", "Sarawak launches Bintulu water-retention pond pilot against floods", "Malaysia News", ""),
    (34, "SE ASIA", "Malaysia reviews using EPF savings to pay MediAsas premiums", "Malaysia News", ""),
    (35, "SE ASIA", "Hanoi moves 31 intercity bus routes to Yen So station", "News Vietnam", ""),
    (36, "N. AMERICA", "Bitcoin slips below $60,000 to $59,172 in early Thursday trade", "Market data", ""),
    (37, "N. AMERICA", "Weak Salesforce outlook weighs on US tech futures Thursday", "Market reports", ""),
    (38, "LATIN AMERICA", "Mexico opposition camps inside INE as nationwide protests are called", "Reuters", ""),
    (39, "LATIN AMERICA", "Sao Paulo on storm alert to Sunday; Thursday forecast heaviest", "Defesa Civil", ""),
    (40, "OCEANIA", "ASX 200 rises 0.9% to 9,151, a three-week high, led by miners", "Reuters", ""),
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
    lines = wrap(draw, text, font, width)
    return lines[:max_lines]


def badge(d, x, y, text, fill, fg=(255, 255, 255), size=10):
    f = F(SANSB, size)
    w = d.textlength(text, font=f) + 10
    d.rounded_rectangle([x, y, x + w, y + size + 7], radius=4, fill=fill)
    d.text((x + 5, y + 3), text, font=f, fill=fg)
    return w


def scene(d, kind, x, y, w, h, accent):
    """Small flat vector strip per story; simple shapes stay clean at 300px."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 233, 240))
    d.rectangle([x, y + h - 6, x + w, y + h], fill=(196, 206, 216))
    cx = x + w // 2
    if kind == "skyline":
        for i, bh in enumerate([22, 30, 18, 26, 20]):
            bx = x + 12 + i * (w // 6)
            d.rectangle([bx, y + h - 6 - bh, bx + 18, y + h - 6], fill=(70, 80, 96))
        d.ellipse([cx - 6, y + 4, cx + 6, y + 16], fill=(240, 170, 60))
        d.line([cx, y + 10, cx + 26, y + 2], fill=RED, width=2)
    elif kind == "missile":
        d.arc([x + 14, y + 2, x + w - 20, y + h + 16], 200, 340, fill=RED, width=3)
        d.ellipse([x + w - 34, y + 6, x + w - 18, y + 22], fill=(240, 170, 60))
        d.rectangle([x + w - 30, y + 14, x + w - 22, y + h - 6], fill=(90, 100, 114))
    elif kind == "train":
        d.rectangle([x + 16, y + h - 22, x + w - 16, y + h - 10], fill=(34, 96, 60))
        for i in range(5):
            d.rectangle([x + 24 + i * ((w - 48) // 5), y + h - 19,
                         x + 36 + i * ((w - 48) // 5), y + h - 13], fill=(250, 240, 190))
        d.line([x + 8, y + h - 7, x + w - 8, y + h - 7], fill=INK, width=2)
    elif kind == "columns":
        for i in range(5):
            bx = x + 18 + i * ((w - 36) // 5)
            d.rectangle([bx, y + 10, bx + 8, y + h - 8], fill=(120, 110, 92))
        d.polygon([(x + 10, y + 10), (cx, y + 2), (x + w - 10, y + 10)], fill=(150, 138, 112))
    elif kind == "chart":
        pts = [(x + 12, y + h - 12), (x + w // 3, y + h - 18), (x + w // 2, y + h - 12),
               (x + 2 * w // 3, y + 12), (x + w - 14, y + 6)]
        d.line(pts, fill=(24, 130, 70), width=3)
        d.polygon([(x + w - 14, y + 4), (x + w - 22, y + 12), (x + w - 8, y + 13)], fill=(24, 130, 70))
    elif kind == "coin":
        d.ellipse([cx - 13, y + 3, cx + 13, y + h - 7], fill=(240, 196, 64), outline=(150, 110, 20), width=2)
        d.text((cx - 6, y + 7), "Y", font=F(SANSB, 15), fill=(110, 80, 10))
    elif kind == "chip":
        d.rectangle([cx - 16, y + 6, cx + 16, y + h - 8], fill=(30, 60, 110))
        d.rectangle([cx - 8, y + 12, cx + 8, y + h - 14], fill=(120, 180, 240))
        for i in range(4):
            yy = y + 9 + i * 6
            d.line([cx - 24, yy, cx - 16, yy], fill=INK, width=2)
            d.line([cx + 16, yy, cx + 24, yy], fill=INK, width=2)
    elif kind == "scales":
        d.line([cx, y + 5, cx, y + h - 8], fill=INK, width=3)
        d.line([cx - 26, y + 9, cx + 26, y + 9], fill=INK, width=3)
        d.polygon([(cx - 32, y + 20), (cx - 20, y + 20), (cx - 26, y + 11)], fill=GOLD)
        d.polygon([(cx + 20, y + 20), (cx + 32, y + 20), (cx + 26, y + 11)], fill=GOLD)
    elif kind == "bank":
        d.polygon([(x + 14, y + 12), (cx, y + 3), (x + w - 14, y + 12)], fill=(110, 100, 84))
        for i in range(4):
            bx = x + 22 + i * ((w - 44) // 4)
            d.rectangle([bx, y + 14, bx + 7, y + h - 8], fill=(130, 120, 100))
    elif kind == "sun":
        d.ellipse([cx - 12, y + 3, cx + 12, y + 27], fill=(244, 164, 40))
        for a in range(0, 360, 45):
            import math
            x1 = cx + 15 * math.cos(math.radians(a)); y1 = y + 15 + 15 * math.sin(math.radians(a))
            x2 = cx + 21 * math.cos(math.radians(a)); y2 = y + 15 + 21 * math.sin(math.radians(a))
            d.line([x1, y1, x2, y2], fill=(244, 164, 40), width=2)
    elif kind == "cricket":
        d.ellipse([cx - 8, y + h - 20, cx + 8, y + h - 4], fill=(196, 40, 44))
        d.line([cx - 4, y + h - 16, cx + 4, y + h - 8], fill=(255, 255, 255), width=1)
        d.rectangle([cx + 16, y + 6, cx + 21, y + h - 8], fill=(196, 164, 110))
    elif kind == "flood":
        for r in range(3):
            yy = y + 12 + r * 7
            d.arc([x + 10, yy - 6, x + w // 2, yy + 8], 0, 180, fill=(40, 110, 190), width=3)
            d.arc([x + w // 2, yy - 6, x + w - 10, yy + 8], 0, 180, fill=(40, 110, 190), width=3)
        d.rectangle([cx - 14, y + 4, cx + 14, y + 16], fill=(150, 90, 60))
    elif kind == "boat":
        d.polygon([(x + 18, y + h - 14), (x + w - 18, y + h - 14), (x + w - 30, y + h - 6), (x + 30, y + h - 6)], fill=(120, 80, 44))
        d.line([cx, y + 4, cx, y + h - 14], fill=INK, width=2)
        d.polygon([(cx, y + 4), (cx, y + h - 16), (cx + 18, y + h - 16)], fill=(250, 250, 250))
    d.rectangle([x, y, x + w, y + h], outline=accent, width=1)


# Rough continent polygons in a 100x52 map space, pins keyed to MAIN numbers.
LAND = [
    [(4, 12), (14, 6), (26, 8), (30, 16), (26, 26), (20, 30), (12, 26), (6, 20)],          # N America
    [(20, 32), (28, 32), (30, 40), (26, 49), (21, 44), (19, 37)],                          # S America
    [(44, 10), (56, 7), (60, 13), (55, 18), (47, 17), (43, 14)],                           # Europe
    [(46, 20), (56, 19), (60, 27), (55, 39), (49, 40), (45, 30)],                          # Africa
    [(58, 8), (84, 6), (92, 13), (88, 22), (74, 24), (62, 19), (57, 13)],                  # Asia north
    [(66, 24), (74, 24), (72, 33), (67, 30)],                                               # S Asia
    [(76, 26), (84, 27), (82, 35), (77, 33)],                                               # SE Asia
    [(82, 38), (92, 37), (93, 44), (84, 45)],                                               # Oceania
]
PINS = {1: (57, 13), 2: (59, 21), 3: (80, 15), 4: (68, 26), 5: (81, 13), 6: (87, 17),
        7: (16, 15), 8: (17, 18), 9: (67, 27), 10: (88, 42), 11: (91, 45), 12: (10, 19), 13: (45, 24)}
PIN_LABELS = ["1 Kyiv", "2 Riyadh", "3 Tianjin", "4 Delhi", "5 Seoul", "6 Tokyo", "7 Washington",
              "8 Fort Hood", "9 Mumbai", "10 Sydney", "11 Christchurch", "12 Tijuana", "13 Dakhla"]


def world_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214), outline=LINE, width=1)
    d.text((x + 8, y + 5), "WHERE IT HAPPENED", font=F(SANSB, 11), fill=INK)
    mx, my, mw, mh = x + 8, y + 22, w - 16, h - 70
    for poly in LAND:
        pts = [(mx + px * mw / 100, my + py * mh / 52) for px, py in poly]
        d.polygon(pts, fill=(203, 192, 158), outline=(140, 128, 100))
    for n, (px, py) in PINS.items():
        cx, cy = mx + px * mw / 100, my + py * mh / 52
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        f = F(SANSB, 8)
        d.text((cx - d.textlength(t, font=f) / 2, cy - 5), t, font=f, fill=(255, 255, 255))
    f = F(SANS, 8)
    lx = x + 8
    for i, lab in enumerate(PIN_LABELS):
        col, row = divmod(i, 5)
        d.text((lx + col * (w // 3), y + h - 46 + row * 9), lab, font=f, fill=INK)


def status_color(s):
    return {"OFFICIAL": (24, 110, 60), "CONFIRMED": (30, 90, 160),
            "REPORTED": (120, 90, 20), "CLAIM": (170, 40, 40)}.get(s, GREY)


def card(d, item, x, y, w, h, wide=False):
    n, region, place, field, status, bd, sc, title, body, source = item
    accent = RCOL[region]
    d.rectangle([x, y, x + w, y + h], fill=CARD, outline=LINE, width=1)
    d.rectangle([x, y, x + w, y + 4], fill=accent)
    # number disc
    d.ellipse([x + 6, y + 8, x + 26, y + 28], fill=INK)
    fnum = F(SANSB, 12)
    t = str(n)
    d.text((x + 16 - d.textlength(t, font=fnum) / 2, y + 11), t, font=fnum, fill=(255, 255, 255))
    head = f"{place} - {field}"
    bw = d.textlength(status, font=F(SANSB, 8)) + 10
    maxw = w - 36 - bw - 8
    hf = F(SANSB, 9)
    while d.textlength(head, font=hf) > maxw and " - " in head:
        head = head.rsplit(" - ", 1)[0]
    d.text((x + 30, y + 11), head, font=hf, fill=accent)
    badge(d, x + w - bw - 6, y + 8, status, status_color(status), size=8)
    if wide:
        scene(d, sc, x + 8, y + 30, w // 2 - 14, 36, accent)
        badge(d, x + 14, y + 34, bd, INK, size=10)
        # toll chart for story 1
        cx0 = x + w // 2 + 6
        d.text((cx0, y + 29), "THURSDAY TOLL BY CITY", font=F(SANSB, 9), fill=INK)
        rows = [("Kyiv", 10), ("Kharkiv", 6), ("Zaporizhzhia", 4), ("Elsewhere", 4)]
        for i, (lab, v) in enumerate(rows):
            yy = y + 40 + i * 8
            d.text((cx0, yy), lab, font=F(SANS, 8.5), fill=INK)
            d.rectangle([cx0 + 66, yy + 1, cx0 + 66 + v * 9, yy + 7], fill=RED)
            d.text((cx0 + 70 + v * 9, yy), str(v), font=F(SANSB, 8.5), fill=INK)
        ty = y + 72
        for line in fit_lines(d, title, F(SANSB, 17), w - 16, 1):
            d.text((x + 8, ty), line, font=F(SANSB, 17), fill=INK)
            ty += 20
        for line in fit_lines(d, body, F(SANS, 11), w - 16, 2):
            d.text((x + 8, ty), line, font=F(SANS, 11), fill=(40, 40, 46))
            ty += 12
        d.text((x + 8, y + h - 16), "WHY IT MATTERS: embassies hit, opera dark - the war reached Kyiv's historic centre.",
               font=F(SANSI, 9.5), fill=RED)
    else:
        scene(d, sc, x + 6, y + 29, w - 12, 26, accent)
        badge(d, x + 11, y + 32, bd, INK, size=9)
        ty = y + 58
        for line in fit_lines(d, title, F(SANSB, 12), w - 12, 2):
            d.text((x + 6, ty), line, font=F(SANSB, 12), fill=INK)
            ty += 14
        ty = y + 88
        for line in fit_lines(d, body, F(SANS, 9.5), w - 12, 2):
            d.text((x + 6, ty), line, font=F(SANS, 9.5), fill=(40, 40, 46))
            ty += 11
        d.text((x + 6, y + h - 11), source, font=F(SANS, 8.5), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 14
    # masthead
    d.rectangle([0, 0, W, 27], fill=INK)
    d.text((M, 6), "THE WORLD ON ONE PAGE", font=F(SANSB, 13), fill=(255, 255, 255))
    right = "40 DATED STORIES - 10 REGIONS - 13 FIELDS - THU 3 DEC 2026"
    d.text((W - M - d.textlength(right, font=F(SANSB, 12)), 7), right, font=F(SANSB, 12), fill=(255, 214, 90))
    d.text((M, 32), "Thursday 3 December 2026", font=F(SERIF, 43), fill=INK)
    sub = "Ukraine toll rises to 24  -  Houthi debris hits Riyadh tower  -  Kim heads home from China"
    d.text((M, 82), sub, font=F(SERIFI, 16), fill=RED)
    # numbers band
    y = 106
    cw = (W - 2 * M) / 6
    d.rectangle([M, y, W - M, y + 38], fill=(255, 255, 255), outline=LINE, width=1)
    for i, (num, lab) in enumerate(NUMBERS):
        x = M + i * cw
        if i:
            d.line([x, y + 4, x, y + 34], fill=(200, 200, 205), width=1)
        d.text((x + 8, y + 3), num, font=F(SANSB, 17), fill=RED)
        for j, ln in enumerate(lab.split("\n")):
            d.text((x + 8, y + 22 + j * 8), ln, font=F(SANS, 7.8), fill=INK)
    # region chips
    y = 149
    x = M
    for name, cnt, col in REGIONS:
        label = f"{name} {cnt}"
        wch = d.textlength(label, font=F(SANSB, 8)) + 10
        d.rounded_rectangle([x, y, x + wch, y + 17], radius=8, fill=col)
        d.text((x + 5, y + 4), label, font=F(SANSB, 8), fill=(255, 255, 255))
        x += wch + 4
    # timeline
    y = 172
    d.rectangle([M, y, W - M, y + 30], fill=INK)
    d.text((M + 6, y + 3), "THURSDAY IN UTC", font=F(SANSB, 9), fill=(255, 214, 90))
    tw = (W - 2 * M - 12) / 6
    for i, (tm, lab) in enumerate(TIMELINE):
        x = M + 6 + i * tw
        d.text((x, y + 13), tm, font=F(SANSB, 10), fill=(255, 255, 255))
        d.text((x + 34, y + 14), lab, font=F(SANS, 8.2), fill=(230, 230, 235))
    # main cards
    card(d, MAIN[0], M, 208, 576, 124, wide=True)
    world_map(d, 598, 208, 412, 124)
    rows = [(336, MAIN[1:5]), (460, MAIN[5:9]), (584, MAIN[9:13])]
    cw4 = (W - 2 * M - 18) / 4
    for ry, items in rows:
        for i, item in enumerate(items):
            card(d, item, M + i * (cw4 + 6), ry, cw4, 120)
    # ALSO list
    y = 708
    d.rectangle([M, y, W - M, y + 19], fill=TEAL)
    d.text((M + 6, y + 3), "ALSO ON THURSDAY - 27 MORE DATED STORIES, EACH WITH ITS OUTLET",
           font=F(SANSB, 11), fill=(255, 255, 255))
    colw = (W - 2 * M - 16) / 3
    fa = F(SANS, 9)
    for i, (n, region, text, source, st) in enumerate(ALSO):
        col, row = divmod(i, 9)
        x = M + col * (colw + 8)
        yy = y + 22 + row * 17
        tag = f" [{st}]" if st else ""
        line = f"{n}. {text} ({source}){tag}"
        lines = fit_lines(d, line, fa, colw - 8, 2)
        d.rectangle([x, yy + 2, x + 4, yy + 12], fill=RCOL[region])
        for j, ln in enumerate(lines):
            d.text((x + 8, yy + j * 9), ln, font=fa, fill=INK)
    # DATE CHECK
    y = 888
    d.rectangle([M, y, W - M, y + 80], fill=(255, 246, 244), outline=RED, width=2)
    d.text((M + 8, y + 5), "DATE CHECK - every story above happened or was first reported on Thursday 3 December 2026 (some time zone).",
           font=F(SANSB, 10.5), fill=RED)
    checks = [
        "LEFT OUT, EARLIER: Wed Ukraine strikes themselves (only Thu toll 24 + mourning counted) - NATO Brussels & Rubio on Poland - UK Rassvet sanctions - Trump $1.5tn post - Epstein bill Senate vote - Lebanon extradition - Lok Sabha 363-166 (Tue) - Kim's Beijing arrival (Tue) - Buffett & Caine deaths (Tue) - Mauritania boat (Tue-Wed).",
        "NOT YET: RBI rate decision Fri - SpaceX 15th booster flight Fri - France-UK shadow-fleet meeting Paris Fri - Gambia election Sat - chess Game 8 result Thu night - Fort Hood 1pm outcome.",
        "HOUR NOTED: Riyadh 01:59 Thu local = 22:59 UTC Wed - Rajya Sabha 2am Thu IST - Christchurch final day Thu NZ time. All counted as Thursday where they happened.",
    ]
    yy = y + 21
    for c in checks:
        for ln in fit_lines(d, c, F(SANS, 8.8), W - 2 * M - 16, 2):
            d.text((M + 8, yy), ln, font=F(SANS, 8.8), fill=INK)
            yy += 10
        yy += 2
    # HOW SURE + sources
    y = 972
    d.rectangle([M, y, W - M, y + 42], fill=INK)
    d.text((M + 8, y + 4), "HOW SURE:  OFFICIAL = authority's own record  -  CONFIRMED = 2+ outlets  -  REPORTED = named outlet  -  CLAIM = one side, unverified",
           font=F(SANSB, 9.5), fill=(255, 255, 255))
    d.text((M + 8, y + 18), "Sources: Reuters - AP - BBC - Yonhap - KCNA - ANI - WSJ - BOM - Inshorts - Seneweb - SPA.  Scenes are drawn illustrations, not photographs.  Times UTC unless stated.",
           font=F(SANS, 8.8), fill=(225, 225, 230))
    d.text((M + 8, y + 30), "Compiled Thursday as the day unfolded; scheduled Thursday events are labelled 'due'. No speculation shown as fact.",
           font=F(SANSI, 8.8), fill=(255, 214, 90))
    img.save(OUT, optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
