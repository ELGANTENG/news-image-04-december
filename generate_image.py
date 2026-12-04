#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page as a 1024x1024 PNG.

Written fresh for the make.fun news-image-20261204 bounty. All stories were
verified against news reports published on Friday 4 December 2026.
Deterministic: same input -> byte-identical PNG (no timestamps, fixed fonts).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# --- palette ---------------------------------------------------------------
PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 38, 74)
NAVY_LT = (38, 62, 104)
RED = (163, 22, 33)
GOLD = (197, 148, 44)
GREY = (90, 88, 82)
LINE = (180, 172, 156)
PANEL = (255, 255, 255)
SKY = (214, 228, 240)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width; returns list of lines."""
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


def draw_story(draw, x, y, w, headline, fact, hf, ff, color=INK):
    """Draw one story; returns the y just below it."""
    lines = wrap(draw, headline, hf, w)
    for ln in lines:
        draw.text((x, y), ln, font=hf, fill=color)
        y += 16
    flines = wrap(draw, fact, ff, w)
    for ln in flines:
        draw.text((x, y), ln, font=ff, fill=(58, 56, 50))
        y += 13
    return y + 5


# --- stories ---------------------------------------------------------------
# (headline, one-line fact) -- every fact verified for 4 Dec 2026.
EUROPE = [
    ("Italy grinds to a halt",
     "24-hour general strike stops flights, trains and buses nationwide."),
    ("Serbia's ruling party quits race",
     "Progressives boycott the 27 Dec vote; Student List now favourite."),
    ("Denmark joins French nuclear shield",
     "Copenhagen signs on to France's deterrent, keeps its own policy."),
    ("Austria lengthens army service",
     "Compulsory service rises 6 to 9 months from Jan 2027, citing Russia."),
    ("Five die in nuclear-centre fire",
     "Blaze at Sarov federal nuclear centre; officials say radiation normal."),
    ("Kremlin airs 'fake' leaders' call",
     "Moscow reads out bogus Burnham-Macron transcript; both deny it."),
]
ASIA = [
    ("Kim returns from China",
     "First state visit in 44 years ends; ties at a 'new higher stage'."),
    ("India hikes rates by half a point",
     "RBI lifts repo rate to 6.00% as inflation tops 6%; growth seen 7.5%."),
    ("KOSPI tops 5,600, then plunges",
     "Seoul index hits 5,682 intraday, up 20% in 7 sessions, then reverses."),
    ("Volcano blasts ash 10 km high",
     "Shiveluch erupts in Kamchatka; aviation alert raised to red."),
    ("Papua toll reaches 62",
     "Police confirm 62 dead, 69 hurt, 11,000+ displaced after riots."),
    ("Ex-first lady's jail term stands",
     "South Korea's top court upholds 5-year sentence for Kim Keon Hee."),
]
MIDEAST = [
    ("Iran claims 3 tankers hit mines",
     "IRGC says tankers struck mines in Hormuz; no ships named, unverified."),
    ("Houthi strike kills Syrian navy chief",
     "Attack on a Saudi base kills Syria's navy commander and 3 officers."),
    ("Iran hosts Eurasian neighbours",
     "Tehran summit aims to show the limits of US sanctions, officials say."),
    ("150 ship attacks this year, UN says",
     "Guterres cites IMO count of attacks on commercial vessels in 2026."),
]
AMERICAS = [
    ("US sheds jobs in November",
     "Payrolls fall 6,000, missing a +90,000 forecast; jobless rate 4.0%."),
    ("Trump backs Nvidia chief",
     "'I saw nothing criminal,' Trump says of Huang after Senate grilling."),
    ("Bolton jailed for six months",
     "Ex-adviser sentenced over classified notes; $2.25m fine, pension lost."),
    ("Gonzalez returns to Venezuela",
     "Opposition leader ends 2 years' exile in Spain; crowds chant for votes."),
    ("Mexico arrests four mayors",
     "Municipal chiefs held in a nationwide anti-corruption crackdown."),
]
AFR_OCE = [
    ("TikTok pulls migrant-boat posts",
     "Senegal police asked for removals after hundreds died or vanished."),
    ("Botswana Star diamond tours world",
     "Huge gem to tour before being cut up and auctioned."),
    ("Sydney bakes at 41.7C",
     "Warmest night in almost a decade; airport hits 41.7C, city 40.3C."),
    ("Woolworths breach hits 14 million",
     "Hackers reach customer database; cards and passwords unaffected."),
]
MARKETS = [
    ("Nvidia shares tumble",
     "US markets slide on AI worries after Huang's rocky Senate hearing."),
    ("Wall Street goes all-night",
     "US exchanges to launch round-the-clock share trading."),
    ("Gaia maps the Milky Way",
     "Europe's telescope gives its most detailed map of our galaxy yet."),
    ("Billionaires hit record high",
     "Banking giant counts more billionaires than ever before."),
]

SECTIONS = [
    ("EUROPE", RED, EUROPE),
    ("ASIA & PACIFIC", NAVY, ASIA),
    ("MIDDLE EAST", (122, 74, 12), MIDEAST),
    ("THE AMERICAS", (16, 96, 64), AMERICAS),
    ("AFRICA & OCEANIA", (96, 48, 120), AFR_OCE),
    ("MARKETS & SCIENCE", (120, 60, 20), MARKETS),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    f_title = font(SERIF_B, 46)
    f_date = font(SANS_B, 17)
    f_sub = font(SANS, 13)
    f_hero_h = font(SERIF_B, 29)
    f_hero_f = font(SANS, 14)
    f_sec = font(SANS_B, 14)
    f_head = font(SANS_B, 14)
    f_fact = font(SANS, 12)

    # --- masthead ----------------------------------------------------------
    d.rectangle([0, 0, W, 108], fill=NAVY)
    d.rectangle([0, 108, W, 112], fill=RED)
    d.text((18, 12), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255))
    d.text((18, 72), "FRIDAY  4  DECEMBER  2026", font=f_date, fill=GOLD)
    d.text((18, 92), "", font=f_sub, fill=(255, 255, 255))
    d.text((700, 78), "ONE DAY  \u2022  SIX CONTINENTS", font=f_sub,
           fill=(200, 208, 224))
    d.text((700, 96), "30 STORIES  \u2022  VERIFIED 4 DEC", font=f_sub,
           fill=(200, 208, 224))

    # --- hero: Kyiv --------------------------------------------------------
    hx, hy, hw, hh = 16, 122, 992, 188
    d.rectangle([hx, hy, hx + hw, hy + hh], fill=PANEL, outline=LINE, width=1)
    d.rectangle([hx, hy, hx + hw, hy + 30], fill=RED)
    d.text((hx + 12, hy + 6), "TOP STORY  \u2014  UKRAINE", font=f_sec, fill=(255, 255, 255))
    # illustration: skyline + half-mast flag, right side
    ix = hx + hw - 300
    d.rectangle([ix, hy + 30, hx + hw, hy + hh], fill=SKY)
    # buildings
    for bx, bw, bh in [(0, 46, 96), (52, 34, 128), (92, 58, 84), (156, 40, 118),
                       (202, 52, 92), (260, 34, 108)]:
        d.rectangle([ix + bx, hy + hh - bh, ix + bx + bw, hy + hh], fill=NAVY_LT)
        d.rectangle([ix + bx, hy + hh - bh, ix + bx + bw, hy + hh - bh + 4], fill=NAVY)
    # dome
    d.pieslice([ix + 96, hy + hh - 118, ix + 150, hy + hh - 64], 180, 360, fill=GOLD)
    # flagpole + half-mast flag
    d.rectangle([ix + 226, hy + 58, ix + 229, hy + hh - 8], fill=INK)
    d.polygon([(ix + 229, hy + 78), (ix + 268, hy + 78), (ix + 268, hy + 98),
               (ix + 229, hy + 98)], fill=(0, 87, 183))
    d.polygon([(ix + 229, hy + 88), (ix + 268, hy + 88), (ix + 268, hy + 98),
               (ix + 229, hy + 98)], fill=(255, 215, 0))
    d.text((ix + 12, hy + 36), "KYIV", font=font(SANS_B, 11), fill=GREY)
    # hero text
    tx, tw = hx + 14, hw - 330
    y = hy + 40
    for ln in wrap(d, "Kyiv mourns as Russian strikes kill 14 in two days",
                   f_hero_h, tw):
        d.text((tx, y), ln, font=f_hero_h, fill=INK)
        y += 35
    y += 4
    hero_facts = [
        "Day of mourning declared in Kyiv; flags at half-mast, theatres shut.",
        "Shopping centre hit in Obolon; German embassy and opera damaged.",
        "UN: 33 killed, 217 hurt in 3 days \u2014 among Kyiv's worst attacks since 2022.",
    ]
    for f in hero_facts:
        for ln in wrap(d, f, f_hero_f, tw):
            d.text((tx, y), ln, font=f_hero_f, fill=(58, 56, 50))
            y += 18
        y += 2

    # --- section grid: 3 columns x 2 rows ----------------------------------
    gx, gy = 16, 322
    col_w = 320
    gutter = 16
    # measure each block
    def block_height(stories):
        hgt = 30  # header
        for hl, fc in stories:
            hgt += len(wrap(d, hl, f_head, col_w - 20)) * 16
            hgt += len(wrap(d, fc, f_fact, col_w - 20)) * 13 + 5
        return hgt + 8

    heights = [block_height(s) for _, _, s in SECTIONS]
    row1 = max(heights[0], heights[1], heights[2])
    row2 = max(heights[3], heights[4], heights[5])
    total = row1 + 12 + row2
    assert gy + total <= 1012, f"grid too tall: {gy + total}"
    print("block heights:", heights, "rows:", row1, row2, "bottom:", gy + total)

    def draw_block(x, y, hgt, title, color, stories):
        d.rectangle([x, y, x + col_w, y + hgt], fill=PANEL, outline=LINE, width=1)
        d.rectangle([x, y, x + col_w, y + 26], fill=color)
        d.text((x + 10, y + 5), title, font=f_sec, fill=(255, 255, 255))
        yy = y + 34
        for i, (hl, fc) in enumerate(stories):
            yy = draw_story(d, x + 10, yy, col_w - 20, hl, fc, f_head, f_fact)
            if i < len(stories) - 1:
                d.line([x + 10, yy - 3, x + col_w - 10, yy - 3], fill=(226, 220, 206))

    for i in range(3):
        title, color, stories = SECTIONS[i]
        draw_block(gx + i * (col_w + gutter), gy, row1, title, color, stories)
    for i in range(3):
        title, color, stories = SECTIONS[3 + i]
        draw_block(gx + i * (col_w + gutter), gy + row1 + 12, row2, title, color,
                   stories)

    # --- the day in numbers ------------------------------------------------
    ny = gy + total + 10
    nh = 58
    stats = [
        ("62", "dead in Papua riots"),
        ("-6,000", "US jobs in November"),
        ("41.7\u00b0C", "Sydney's peak heat"),
        ("14m", "Woolworths records hit"),
    ]
    sw = (W - 32 - 3 * 12) // 4
    f_num = font(SANS_B, 24)
    f_cap = font(SANS, 11)
    for i, (num, cap) in enumerate(stats):
        bx = 16 + i * (sw + 12)
        d.rectangle([bx, ny, bx + sw, ny + nh], fill=NAVY, outline=LINE, width=1)
        d.text((bx + 12, ny + 6), num, font=f_num, fill=GOLD)
        d.text((bx + 12, ny + 36), cap, font=f_cap, fill=(255, 255, 255))

    # --- footer ------------------------------------------------------------
    fy = ny + nh + 8
    d.line([16, fy, W - 16, fy], fill=LINE)
    d.text((16, fy + 5),
           "Sources: Reuters, AP, BBC, UN, BLS, RBI, KCNA, Bureau of Meteorology \u2014 "
           "all events of Friday 4 December 2026 \u2022 @elganteng",
           font=font(SANS, 11), fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
