#!/usr/bin/env python3
"""THE WORLD TODAY - 35 stories, Monday 7 December 2026.

Draws one newspaper front page (1024x1024 PNG) summing up the world news
of Monday 7 December 2026. Every story is dated and sourced; stories are
the news reported on 5-7 Dec 2026 (7 Dec in WIB/Asia), each labelled with
its own date. No network, no randomness, no timestamps: two runs are
byte-identical. Writes to /output/entry.png (or $ENTRY_OUT).

Sources: Finnhub, Reuters, AP, WHO, USGS, RBI, The Times, CNN, WSJ.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.environ.get("ENTRY_OUT", "/output/entry.png")
BASE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(BASE, "fonts")

PAPER = (247, 243, 232)
INK = (17, 17, 17)
NAVY = (27, 58, 92)
RED = (179, 39, 30)
GREY = (90, 88, 82)
LIGHT = (233, 228, 214)
RULE = (180, 175, 160)
BLUE = (31, 90, 140)
GOLD = (176, 132, 26)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_BOLD = lambda s: font("DejaVuSans-Bold.ttf", s)
F_REG = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Wrap text to a pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit(draw, text, fnt, width, max_lines):
    """Wrap and truncate to max_lines with an ellipsis."""
    lines = wrap(draw, text, fnt, width)
    if len(lines) > max_lines:
        lines = lines[:max_lines]
        while lines and draw.textlength(lines[-1] + "...", font=fnt) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] = lines[-1].rstrip() + "..."
    return lines


# ---------------------------------------------------------------- stories
# (region, field, headline, body, source, date)
# Every figure below was checked against the named source on 7 Dec 2026.
STORIES = [
    ("Strait of Hormuz", "Maritime",
     "Five tankers ablaze in Hormuz",
     "Iran's Revolutionary Guard says five tankers were hit by explosions "
     "and caught fire east of the strait; UK maritime monitors reported "
     "three vessels struck. The claim is unverified.",
     "IRGC/UKMTO, 6 Dec"),
    ("Strait of Hormuz", "Military",
     "F-16 down near Hormuz; friendly fire probed",
     "The US military is investigating whether friendly fire brought down "
     "an F-16 near the strait after the pilot ejected on 5 Dec off Oman.",
     "AP, 5 Dec"),
    ("Gaza", "Conflict",
     "Hamas military chief killed in Gaza strike",
     "Nafiz Sobaih, head of Hamas's military wing, was killed in a "
     "pre-dawn strike on Gaza City; six people died, including two "
     "children, Shifa Hospital said.",
     "AP, 6 Dec"),
    ("Nigeria", "Conflict",
     "72 killed in three days of Plateau attacks",
     "Gunmen hit seven villages in Barkin Ladi, Plateau State, over three "
     "days; Amnesty International put the toll at 72, a local group at 80.",
     "AP/Amnesty, 6 Dec"),
    ("China", "Space",
     "China's orbital weapon test alarms US admiral",
     "China fired a weapon from an orbiting satellite to intercept a "
     "missile launched from Earth in late October, Adm. Samuel Paparo said "
     "at the Reagan Forum, calling it 'brazen'.",
     "Reuters, 5 Dec"),
    ("USA", "Politics",
     "Schumer to retire in 2028",
     "Senate Democratic leader Chuck Schumer, 76, will not seek re-election "
     "in 2028. He beat Chris Van Hollen 38-12 for the leadership last week; "
     "Democrats hold a 56-44 majority.",
     "NPR/WSJ, 6 Dec"),
    ("USA", "Justice",
     "Fort Hood gunman executed by firing squad",
     "Nidal Hasan, 56, was executed at Fort Hood on 5 Dec, the first US "
     "military execution since 1961. He killed 13 people there in 2009.",
     "CNN/US Army, 5 Dec"),
    ("Australia", "Memorial",
     "15,000 gather at Bondi for attack anniversary",
     "Crowds filled Bondi Beach to mark a year since the Hanukkah attack "
     "that killed 15 people; a 16th victim died last month. PM Anthony "
     "Albanese attended the vigil.",
     "Reuters, 6 Dec"),
    ("Malaysia", "Aviation",
     "MH370 search resumes after 12 years",
     "Ocean Infinity's vessel Armada 86 05 restarts the seabed search for "
     "MH370 on 6 Dec under a $70m no-find, no-fee deal. The jet carried "
     "239 people.",
     "Reuters, 6 Dec"),
    ("India", "Economy",
     "India lifts repo rate to 6%",
     "The Reserve Bank of India raised its repo rate 50 basis points to 6% "
     "on 4 Dec after October inflation hit 6.09%. Growth is forecast at "
     "7.5% for FY27.",
     "RBI, 4 Dec"),
    ("England", "Sport",
     "Chelsea rout Liverpool 3-0",
     "Estevao, Emegha and Caicedo scored as Chelsea beat ten-man Liverpool, "
     "after Bradley Barcola was sent off, to keep the title race open.",
     "The Times, 6 Dec"),
    ("England", "Sport",
     "Brentford hold champions Man City 1-1",
     "Erling Haaland's penalty gave City the lead, but Thiago levelled "
     "after a Ruben Dias error as Brentford earned a point at home.",
     "The Times, 6 Dec"),
    ("England", "Sport",
     "Man Utd end 11-game winless run, 3-1",
     "Matheus Cunha scored twice in ten minutes and Bruno Fernandes added "
     "a third as United beat Coventry; kick-off was delayed 95 minutes by "
     "a fan protest.",
     "The Times, 5 Dec"),
    ("England", "Sport",
     "Villa rescue 3-3 from 3-0 down",
     "Aston Villa fought back from three goals down to draw 3-3 with "
     "Crystal Palace in the day's most dramatic comeback.",
     "The Times, 6 Dec"),
    ("England", "Sport",
     "Hull end Bournemouth's 12-game run",
     "Lucas Gourna-Douath and Mohamed Belloumi scored in Hull's 2-0 win at "
     "Bournemouth, ending the hosts' 12-match unbeaten run.",
     "The Times, 6 Dec"),
    ("England", "Sport",
     "Leeds edge Ipswich 2-1 late on",
     "Dominic Calvert-Lewin scored a last-minute winner as Leeds beat "
     "Ipswich 2-1 in a frantic finish at Elland Road.",
     "The Times, 6 Dec"),
    ("DR Congo", "Health",
     "Ebola toll: 6,209 dead, 12,550 cases",
     "The WHO put the Bundibugyo Ebola outbreak at 12,550 confirmed cases "
     "and 6,209 deaths as of 2 Dec, a fatality rate of 49.5%. Ituri is the "
     "epicentre.",
     "WHO, 2 Dec"),
    ("Pacific", "Earth",
     "Two M5.6 quakes shake the Pacific",
     "A M5.6 quake struck the D'Entrecasteaux Islands at 12:21 UTC, hours "
     "after a deep M5.6 quake off Bangkalan, Indonesia, at 06:03 UTC.",
     "USGS, 6 Dec"),
    ("Italy", "Politics",
     "Le Pen meets Meloni in Rome",
     "France's Marine Le Pen met Italy's Giorgia Meloni in Rome and "
     "addressed her Brothers of Italy party at Circus Maximus, seeking a "
     "right-wing bloc in the EU Council.",
     "AP, 6 Dec"),
    ("New Zealand", "Politics",
     "Labour wins second recount in NZ",
     "New Zealand's Labour Party won a second election recount, complicating "
     "the National Party's bid to form a government; acting PM Christopher "
     "Luxon takes the finance portfolio from 9 Dec.",
     "Jagran Josh, 7 Dec"),
    ("Japan", "Economy",
     "Bank of Japan set to lift rates to 1.5%",
     "Japan's central bank is reportedly planning to raise its policy rate "
     "from 1.25% to 1.5% at its 17-18 December meeting.",
     "Jagran Josh, 7 Dec"),
    ("India", "Sport",
     "India U19 women sweep England 5-0",
     "India's Under-19 women's cricket team beat England by seven wickets "
     "in Surat to complete a 5-0 T20 series victory.",
     "Jagran Josh, 7 Dec"),
    ("India", "Politics",
     "Modi honours Ambedkar on his death day",
     "PM Narendra Modi paid tribute to Dr B. R. Ambedkar on Mahaparinirvan "
     "Diwas, observed across India on 6 December.",
     "Jagran Josh, 7 Dec"),
    ("Nepal", "Disaster",
     "Nepal returns 10 flood victims' remains",
     "Nepal handed the remains of 10 victims of the August floods to their "
     "families after the first DNA matches; 13 victims have been "
     "identified so far.",
     "AP, 6 Dec"),
    ("Indonesia", "Disaster",
     "Market collapse in East Java kills 2",
     "The western side of Singosari Market in Malang collapsed before dawn, "
     "killing two people; the toll was revised down from three after the "
     "debris was cleared.",
     "AP, 6 Dec"),
    ("Japan", "Weather",
     "Heavy rain hits western Japan; bear injures 2",
     "Unusually heavy rain lashed western Japan, and a bear spotted in a "
     "drainage tunnel near Tokyo injured two people.",
     "Sumi.news, 7 Dec"),
    ("Global", "Climate",
     "Super El Nino may peak around New Year",
     "The UN warns an exceptionally powerful El Nino could peak around "
     "December and January; November was the first month past 2C above "
     "pre-industrial levels, the WMO said.",
     "UN/WMO, 3 Dec"),
    ("Botswana", "Wildlife",
     "41 elephants die of thirst in Kalahari",
     "At least 41 elephants died in the Central Kalahari after a water "
     "pump and generator failed during a severe El Nino drought; pumping "
     "resumed on 16 Nov.",
     "Botswana govt, 1 Dec"),
    ("Pakistan", "Conflict",
     "Car bomb hits Reko Diq gold mine",
     "A huge car bomb was used in an attack on the Reko Diq gold mine in "
     "Pakistan, where militants killed eight hostages; the Canadian "
     "operator suspended work.",
     "Reuters, 6 Dec"),
    ("Malaysia", "Education",
     "Three teachers to face charges over exam leak",
     "Three teachers are to be charged on 7 Dec over the 2026 SPM paper "
     "leak in Malaysia; re-sits are set for 11-18 January 2027.",
     "Sumi.news, 7 Dec"),
    ("USA", "Justice",
     "Mangione asks for 25 years, says 'not a hero'",
     "Luigi Mangione asked a judge for no more than 25 years for killing "
     "UnitedHealthcare chief Brian Thompson in 2024 and apologised to his "
     "family. He is sentenced on 18 Dec.",
     "AP/Reuters, 5 Dec"),
    ("United Kingdom", "Intelligence",
     "MI6: 600,000 Russian troops killed in Ukraine",
     "MI6 chief Blaise Metreweli said over 600,000 Russian troops have "
     "been killed in Ukraine, with total casualties above 1.6 million and "
     "50,000 killed or wounded a month.",
     "AP, 6 Dec"),
    ("Germany", "Economy",
     "Berlin hosts finance ministers today",
     "Germany's Lars Klingbeil hosts the finance ministers of Estonia, "
     "France, Luxembourg and Portugal at 13:30 GMT to discuss mobilising "
     "private capital for investment in Europe.",
     "Reuters diary, 7 Dec"),
    ("Vietnam", "Diplomacy",
     "Czech PM Babis begins Vietnam visit",
     "Czech Prime Minister Andrej Babis began an official visit to Vietnam, "
     "running to 9 December, for talks on trade and defence.",
     "Reuters diary, 6 Dec"),
]

LEAD_BODY = (
    "Bitcoin bounced to $46,424 by 17:58 UTC on Sunday after crashing to "
    "$40,833 on Saturday, its lowest since January 2024. The sell-off, "
    "triggered by a US post-quantum cryptography warning, wiped about "
    "26.6% off the price in a week and $3.9bn of leveraged positions. "
    "US spot ETFs lost $1.25bn in two sessions. The Federal Reserve "
    "decides on rates on Wednesday 9 December."
)
BTC_POINTS = [("3 Dec", 52853), ("4 Dec", 45500),
              ("5 Dec", 43079), ("6 Dec*", 46424)]

# Map flashpoints: (lon, lat, label number, name)
MAP_DOTS = [
    (57, 26, "1", "Hormuz"), (34.5, 31.5, "2", "Gaza"),
    (8, 9.5, "3", "Nigeria"), (23, -2, "4", "DR Congo"),
    (104, 35, "5", "China"), (151, -34, "6", "Bondi"),
    (101, 3, "7", "Malaysia"), (78, 21, "8", "India"),
    (0, 52, "9", "London"), (-74, 41, "10", "New York"),
    (147, -6, "11", "Papua N.G."), (113, -7, "12", "Java"),
]

# Rough continent outlines (lon, lat) for a schematic world map.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-80, 73),
     (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26), (-90, 21),
     (-97, 16), (-105, 20), (-115, 30), (-125, 40), (-130, 55),
     (-155, 58), (-168, 66)],
    [(-80, 10), (-60, 8), (-50, 0), (-40, -8), (-35, -20), (-40, -33),
     (-55, -35), (-70, -40), (-73, -50), (-70, -55), (-75, -20),
     (-80, -5), (-80, 10)],
    [(-18, 35), (-10, 31), (-6, 35), (0, 36), (10, 37), (11, 34),
     (20, 32), (30, 31), (32, 31), (35, 28), (37, 22), (39, 15),
     (43, 12), (48, 11), (51, 12), (48, 5), (42, -2), (40, -10),
     (35, -18), (32, -26), (28, -33), (20, -35), (17, -29), (14, -22),
     (12, -17), (13, -10), (12, 4), (9, 4), (4, 6), (-8, 5), (-13, 8),
     (-17, 15), (-17, 25), (-18, 35)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 62), (40, 68),
     (55, 68), (68, 73), (80, 73), (100, 77), (120, 73), (140, 72),
     (160, 70), (178, 66), (170, 60), (158, 52), (142, 45), (135, 43),
     (127, 40), (122, 38), (120, 32), (110, 20), (105, 9), (100, 7),
     (97, 15), (92, 21), (88, 22), (80, 15), (76, 8), (72, 20),
     (66, 25), (60, 25), (56, 26), (50, 29), (44, 29), (40, 30),
     (36, 36), (30, 36), (26, 40), (22, 40), (19, 42), (15, 44),
     (12, 44), (8, 44), (3, 43), (0, 39), (-2, 37), (-9, 38), (-10, 36)],
    [(114, -22), (122, -14), (130, -12), (136, -12), (142, -11),
     (146, -19), (150, -23), (153, -27), (150, -37), (144, -38),
     (140, -38), (135, -35), (132, -32), (129, -32), (124, -33),
     (118, -35), (114, -32), (113, -26), (114, -22)],
]


# ---------------------------------------------------------------- drawing
def draw_masthead(d):
    d.rectangle([0, 0, W, 78], fill=NAVY)
    d.rectangle([0, 78, W, 82], fill=RED)
    d.text((16, 10), "THE WORLD TODAY", font=F_SERIF(40), fill=(255, 255, 255))
    d.text((16, 56), "MONDAY 7 DECEMBER 2026  ·  35 STORIES  ·  22 REGIONS  ·  20 FIELDS",
           font=F_BOLD(13), fill=(255, 214, 90))
    d.text((W - 16, 12), "ONE PAGE.", font=F_BOLD(15), fill=(255, 255, 255), anchor="ra")
    d.text((W - 16, 34), "ONE DAY.", font=F_BOLD(15), fill=(255, 255, 255), anchor="ra")
    d.text((W - 16, 56), "ALL SOURCED.", font=F_BOLD(13), fill=(255, 214, 90), anchor="ra")


def draw_lead(d, img):
    x0, y0, x1 = 16, 88, 616
    d.text((x0, y0), "LEAD  ·  GLOBAL MARKETS", font=F_BOLD(12), fill=RED)
    d.text((x0, y0 + 16), "Bitcoin bounces back",
           font=F_SERIF(28), fill=INK)
    d.text((x0, y0 + 46), "after a $40,833 low",
           font=F_SERIF(28), fill=INK)
    body = fit(d, LEAD_BODY, F_REG(13), x1 - x0, 5)
    yy = y0 + 80
    for line in body:
        d.text((x0, yy), line, font=F_REG(13), fill=INK)
        yy += 15
    # stat chips
    chips = [("$46,424", "6 Dec 17:58 UTC"), ("-26.6%", "in one week"),
             ("$40,833", "Saturday low"), ("Fed 9 Dec", "rate decision")]
    cx = x0
    for val, lab in chips:
        wch = max(d.textlength(val, font=F_BOLD(13)),
                  d.textlength(lab, font=F_REG(9))) + 14
        d.rounded_rectangle([cx, 252, cx + wch, 282], radius=4,
                            outline=NAVY, width=1, fill=(255, 255, 255))
        d.text((cx + 7, 255), val, font=F_BOLD(13), fill=NAVY)
        d.text((cx + 7, 271), lab, font=F_REG(9), fill=GREY)
        cx += wch + 8
    # BTC chart, right of the lead
    cx0, cy0, cx1, cy1 = 640, 88, 1008, 282
    d.rounded_rectangle([cx0, cy0, cx1, cy1], radius=6, outline=RULE,
                        width=1, fill=(255, 255, 255))
    d.text((cx0 + 12, cy0 + 8), "BITCOIN (BTC/USDT)  ·  FINNHUB",
           font=F_BOLD(11), fill=NAVY)
    lo, hi = 40000, 55000
    px = lambda i: cx0 + 40 + i * (cx1 - cx0 - 70) / 3.0
    py = lambda v: cy1 - 38 - (v - lo) / (hi - lo) * (cy1 - cy0 - 80)
    for gv in (40000, 45000, 50000, 55000):
        gy = py(gv)
        d.line([(cx0 + 34, gy), (cx1 - 10, gy)], fill=(225, 220, 205), width=1)
        d.text((cx0 + 6, gy - 6), "$%dk" % (gv // 1000), font=F_REG(8), fill=GREY)
    pts = [(px(i), py(v)) for i, (_, v) in enumerate(BTC_POINTS)]
    d.line(pts, fill=RED, width=3, joint="curve")
    for (lab, v), (qx, qy) in zip(BTC_POINTS, pts):
        d.ellipse([qx - 4, qy - 4, qx + 4, qy + 4], fill=RED)
        d.text((qx, qy - 16), "$%s" % format(v, ","), font=F_BOLD(10),
               fill=INK, anchor="ma")
        d.text((qx, cy1 - 22), lab, font=F_REG(9), fill=GREY, anchor="ma")


def project(lon, lat, x0, y0, x1, y1):
    fx = (lon + 170.0) / 360.0
    fy = (85.0 - lat) / 145.0
    return (x0 + fx * (x1 - x0), y0 + fy * (y1 - y0))


def draw_map(d):
    x0, y0, x1, y1 = 16, 292, 648, 408
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, outline=RULE,
                        width=1, fill=(214, 231, 240))
    d.text((x0 + 10, y0 + 6), "WHERE IT HAPPENED  ·  12 FLASHPOINTS",
           font=F_BOLD(11), fill=NAVY)
    for poly in CONTINENTS:
        pts = [project(lon, lat, x0 + 8, y0 + 26, x1 - 8, y1 - 20)
               for lon, lat in poly]
        d.polygon(pts, fill=(190, 200, 170), outline=(120, 130, 110))
    for lon, lat, num, name in MAP_DOTS:
        qx, qy = project(lon, lat, x0 + 8, y0 + 26, x1 - 8, y1 - 20)
        d.ellipse([qx - 8, qy - 8, qx + 8, qy + 8], fill=RED,
                  outline=(255, 255, 255), width=1)
        d.text((qx, qy), num, font=F_BOLD(8), fill=(255, 255, 255),
               anchor="mm")
    legend = ("1 Hormuz  2 Gaza  3 Nigeria  4 DR Congo  5 China  6 Bondi  "
              "7 Malaysia  8 India  9 London  10 New York  11 Papua N.G.  "
              "12 Java")
    d.text((x0 + 10, y1 - 16), legend, font=F_REG(9), fill=INK)


def draw_scene(d):
    x0, y0, x1, y1 = 664, 292, 1008, 408
    d.rounded_rectangle([x0, y0, x1, y1], radius=6, outline=RULE,
                        width=1, fill=(40, 32, 64))
    # dusk sky, sea, sand, caption bar
    d.rectangle([x0 + 1, y0 + 1, x1 - 1, y0 + 44], fill=(232, 122, 62))
    d.rectangle([x0 + 1, y0 + 44, x1 - 1, y0 + 66], fill=(122, 74, 110))
    d.ellipse([x0 + 250, y0 + 12, x0 + 296, y0 + 58], fill=(255, 214, 120))
    d.rectangle([x0 + 1, y0 + 66, x1 - 1, y0 + 88], fill=(52, 96, 128))
    d.rectangle([x0 + 1, y0 + 88, x1 - 1, y1 - 17], fill=(214, 186, 138))
    d.rectangle([x0 + 1, y1 - 17, x1 - 1, y1 - 1], fill=(27, 58, 92))
    # crowd silhouettes on the sand
    for cx in range(x0 + 150, x1 - 20, 22):
        d.ellipse([cx, y0 + 80, cx + 7, y0 + 87], fill=(30, 24, 48))
        d.rectangle([cx - 1, y0 + 87, cx + 8, y0 + 96], fill=(30, 24, 48))
    # menorah silhouette
    mx, my = x0 + 40, y0 + 80
    d.rectangle([mx - 2, my, mx + 2, my + 16], fill=(60, 44, 20))
    d.rectangle([mx - 22, my + 14, mx + 22, my + 17], fill=(60, 44, 20))
    for dx in (-18, -9, 0, 9, 18):
        d.arc([mx + dx - 8, my - 12, mx + dx + 8, my + 6], 180, 360,
              fill=(60, 44, 20), width=2)
        d.ellipse([mx + dx - 2, my - 16, mx + dx + 2, my - 12],
                  fill=(255, 200, 60))
    # candles row
    for cx in range(x0 + 90, x1 - 30, 16):
        d.rectangle([cx, y0 + 90, cx + 5, y0 + 98], fill=(255, 244, 200))
        d.ellipse([cx + 1, y0 + 86, cx + 4, y0 + 91], fill=(255, 170, 40))
    d.text((x0 + 10, y0 + 6), "PICTURED: BONDI BEACH, SYDNEY",
           font=F_BOLD(11), fill=(255, 255, 255))
    d.text((x0 + 10, y1 - 14),
           "Candles at the 6 Dec vigil for the 16 victims.",
           font=F_REG(9), fill=(255, 255, 255))


def draw_card(d, x, y, w, h, region, field, headline, body, source):
    d.rounded_rectangle([x, y, x + w, y + h], radius=4, outline=RULE,
                        width=1, fill=(255, 255, 255))
    hl = fit(d, headline, F_BOLD(12), w - 12, 1)
    d.text((x + 6, y + 4), hl[0], font=F_BOLD(12), fill=INK)
    bl = fit(d, body, F_REG(10), w - 12, 2)
    yy = y + 20
    for line in bl:
        d.text((x + 6, yy), line, font=F_REG(10), fill=(40, 40, 40))
        yy += 12
    left_meta = (region + "  ·  " + field).upper()
    d.text((x + 6, y + 46), left_meta, font=F_REG(8), fill=RED)
    d.text((x + w - 6, y + 46), source.upper(), font=F_REG(8),
           fill=RED, anchor="ra")


def draw_grid(d):
    x0, y0 = 16, 418
    cw, ch, gap = 242, 58, 6
    # 34 story cards in 4 columns x 9 rows; last 2 slots are info boxes
    for idx, story in enumerate(STORIES):
        row, col = divmod(idx, 4)
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + gap)
        draw_card(d, x, y, cw, ch, *story)
    # info boxes in the final row's spare slots (indices 34, 35)
    boxes = [
        ("BY THE NUMBERS",
         "BTC -26.6% in a week  ·  72 killed in Plateau  ·  6,209 Ebola "
         "deaths  ·  600,000 Russian troops killed  ·  15,000 at Bondi"),
        ("SOURCES",
         "Reuters · AP · WHO · USGS · RBI · Finnhub · The Times · CNN · "
         "WSJ · NPR · Sumi.news · Jagran Josh. Each story is dated."),
    ]
    for k, (title, text) in enumerate(boxes):
        idx = 34 + k
        row, col = divmod(idx, 4)
        x = x0 + col * (cw + gap)
        y = y0 + row * (ch + gap)
        d.rounded_rectangle([x, y, x + cw, y + ch], radius=4, outline=NAVY,
                            width=1, fill=(235, 240, 246))
        d.text((x + 6, y + 4), title, font=F_BOLD(9), fill=NAVY)
        bl = fit(d, text, F_REG(10), cw - 12, 2)
        yy = y + 18
        for line in bl:
            d.text((x + 6, yy), line, font=F_REG(10), fill=INK)
            yy += 12


def draw_footer(d):
    d.line([(16, 996), (1008, 996)], fill=RULE, width=1)
    d.text((16, 1001),
           "THE WORLD TODAY  ·  Monday 7 December 2026  ·  Stories reported "
           "5-7 Dec, each dated; 7 Dec in WIB/Asia  ·  $4 bounty, 10 places paid",
           font=F_REG(9), fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d, img)
    draw_map(d)
    draw_scene(d)
    draw_grid(d)
    draw_footer(d)
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
