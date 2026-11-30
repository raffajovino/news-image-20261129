#!/usr/bin/env python3
"""Render THE WORLD IN ONE DAY — Sunday, 29 November 2026 (1024x1024).

Vintage/70s newspaper front page. All 33 stories from the research file.
Drawn fresh with PIL; fonts are render-time only (the PNG is the artifact).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (244, 234, 213)      # aged cream
INK = (26, 22, 18)           # near-black ink
RED = (178, 34, 28)          # 70s red
GOLD = (184, 134, 11)
DARK = (32, 28, 24)          # ticker band
CREAM = (244, 234, 213)
RULE = (120, 100, 70)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap measured with the real font."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit_font(draw, text, path, start, max_w, min_size=10):
    """Largest font size (<= start) that fits text in max_w."""
    size = start
    while size > min_size:
        f = font(path, size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 1
    return font(path, min_size)

def draw_wrapped(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
M = 28  # margin
CW = W - 2 * M  # 968

# ---------- masthead ----------
d.rectangle([0, 0, W, 8], fill=RED)
title = "THE WORLD IN ONE DAY"
tf = fit_font(d, title, SERIF, 66, CW)
tw = d.textlength(title, font=tf)
d.text(((W - tw) / 2, 18), title, font=tf, fill=INK)
d.rectangle([M, 92, W - M, 94], fill=INK)
sub = "SUNDAY, 29 NOVEMBER 2026  ·  33 STORIES  ·  ONE DAY, ONE PAGE"
sf = font(SANS_B, 15)
sw = d.textlength(sub, font=sf)
d.text(((W - sw) / 2, 100), sub, font=sf, fill=INK)
d.rectangle([M, 122, W - M, 124], fill=INK)

# ---------- ticker strip (auto-fit, never clipped) ----------
tick = "BTC $58,760  ·  S&P 7,297.49 +1.60%  ·  NASDAQ 24,129.50 +2.31%  ·  DOW 50,774.94 +1.18%  ·  GOLD $3,651.57  ·  BRENT $95.27"
ty0, ty1 = 130, 158
d.rectangle([M, ty0, W - M, ty1], fill=DARK)
tkf = fit_font(d, tick, SANS_B, 16, CW - 16)
tkw = d.textlength(tick, font=tkf)
d.text(((W - tkw) / 2, ty0 + 7), tick, font=tkf, fill=CREAM)
d.text((M, ty1 + 4), "STOCKS · GOLD · OIL = FRIDAY 27 NOV CLOSES (MARKETS SHUT SUNDAY)", font=font(SANS, 9), fill=RULE)

# ---------- 3 LEADS ----------
ly0 = 182
lead_w = (CW - 2 * 14) // 3  # 313
lead_h = 246
leads = [
    ("SPAIN  ·  LEAD 1", "SPAIN SWINGS RIGHT",
     "SÁNCHEZ CONCEDES",
     "The People's Party (133 seats) and far-right Vox (52) won 185 seats in Sunday's snap election — a majority, ending Pedro Sánchez's eight years as prime minister.",
     "ballot"),
    ("HORMUZ  ·  LEAD 2", "TANKERS HIT MINES",
     "IN THE STRAIT",
     "Iran's navy said two oil tankers struck mines in Hormuz; US forces destroyed an Iranian sea drone laying mines. A third tanker was claimed hit. The US blockade goes on.",
     "tanker"),
    ("PAKISTAN  ·  LEAD 3", "TROOPS TO SAUDI",
     "ARABIA",
     "Pakistan sent troops to Saudi Arabia after Houthi attacks on Jeddah and gas sites. A coalition official said the Yemen war could end if the Houthis came to the table.",
     "troops"),
]
for i, (kick, h1, h2, body, art) in enumerate(leads):
    x = M + i * (lead_w + 14)
    # illustration panel (simple geometric art, 70s flat style)
    d.rectangle([x, ly0, x + lead_w, ly0 + 74], outline=INK, width=2)
    if art == "ballot":
        d.rectangle([x, ly0, x + lead_w, ly0 + 74], fill=(214, 196, 160))
        d.rectangle([x + 18, ly0 + 40, x + 118, ly0 + 66], fill=RED)
        d.rectangle([x + 128, ly0 + 28, x + 228, ly0 + 66], fill=GOLD)
        d.polygon([(x + 250, ly0 + 66), (x + 292, ly0 + 66), (x + 292, ly0 + 14), (x + 271, ly0 + 14)], fill=INK)
        d.text((x + 24, ly0 + 46), "PP 133", font=font(SANS_B, 13), fill=CREAM)
        d.text((x + 134, ly0 + 34), "VOX 52", font=font(SANS_B, 13), fill=INK)
    elif art == "tanker":
        d.rectangle([x, ly0, x + lead_w, ly0 + 74], fill=(42, 68, 92))
        d.rectangle([x + 20, ly0 + 34, x + 260, ly0 + 52], fill=(178, 34, 28))
        d.rectangle([x + 250, ly0 + 18, x + 270, ly0 + 34], fill=INK)
        for mx, my in [(60, 60), (150, 62), (230, 59)]:
            d.ellipse([x + mx, ly0 + my, x + mx + 9, ly0 + my + 9], fill=GOLD)
        d.text((x + 20, ly0 + 6), "HORMUZ", font=font(SANS_B, 12), fill=CREAM)
    else:
        d.rectangle([x, ly0, x + lead_w, ly0 + 74], fill=(96, 84, 52))
        for px in range(6):
            bx = x + 18 + px * 46
            d.rectangle([bx, ly0 + 34, bx + 26, ly0 + 66], fill=INK)
            d.ellipse([bx + 5, ly0 + 22, bx + 21, ly0 + 38], fill=(214, 196, 160))
        d.text((x + 18, ly0 + 6), "RIYADH BOUND", font=font(SANS_B, 12), fill=CREAM)
    y = ly0 + 82
    d.text((x, y), kick, font=font(SANS_B, 11), fill=RED)
    y += 16
    for hl in (h1, h2):
        hf = fit_font(d, hl, SERIF, 25, lead_w)
        d.text((x, y), hl, font=hf, fill=INK)
        y += 29
    bf = font(SANS, 13)
    blines = wrap(d, body, bf, lead_w)
    y = draw_wrapped(d, x, y + 2, blines[:4], bf, INK, 16)

# ---------- section header ----------
sy = ly0 + lead_h + 6  # 434
d.rectangle([M, sy, W - M, sy + 2], fill=INK)
d.text((M, sy + 6), "AROUND THE WORLD", font=font(SERIF, 20), fill=INK)
d.rectangle([M, sy + 30, W - M, sy + 32], fill=INK)

# ---------- 12 GRID (3 cols x 4 rows, fixed cells, bodies capped) ----------
gy0 = sy + 40  # 474
grid = [
    ("UKRAINE", "1,246 drones downed; 10 killed", "Russia's claim; Ukraine hit the elite 'Rubicon' drone base, 30+ dead."),
    ("GAZA", "Stabilisation force pilot OK'd", "Israel approves a pilot ISF deployment; two MSF guards killed; clinic shut."),
    ("ISRAEL", "Eisenkot ends unity talks", "Rejects Netanyahu's rotating-premiership offer; Gantz talks stall too."),
    ("DUTERTE", "On trial at the ICC", "Ex-president faces crimes-against-humanity charges over the drug war."),
    ("MYANMAR", "Strikes kill 50 in a weekend", "Airstrikes hit a wedding and villages across the weekend."),
    ("EBOLA", "Congo toll passes 6,000", "A grim milestone in the DR Congo outbreak, WHO says."),
    ("TAIWAN", "Dialogue, no preconditions", "Taipei asks Beijing to respect its democratic system after the vote."),
    ("VICTORIA", "Coalition projected to win", "ABC calls it as counting passes 70% of enrolment."),
    ("HONDURAS", "Bus crash kills at least 9", "Bus collides, falls into a ravine in Comayagua."),
    ("IRAQ", "7 Frenchmen get life terms", "Karkh court jails nine over Islamic State membership."),
    ("SPACEX", "'Patently false' — Starlink", "SpaceX denies Iran used Starlink on US forces; wants a retraction."),
    ("KAMCHATKA", "Quake 6.7 shakes region", "Magnitude 6.7 earthquake hits Russia's Kamchatka."),
]
gw = (CW - 2 * 12) // 3  # 314
gh = 66
for i, (kick, head, body) in enumerate(grid):
    r, c = divmod(i, 3)
    x = M + c * (gw + 12)
    y = gy0 + r * gh
    d.text((x, y), kick, font=font(SANS_B, 10), fill=RED)
    d.text((x, y + 13), head, font=font(SERIF, 14), fill=INK)
    bl = wrap(d, body, font(SANS, 11), gw)
    draw_wrapped(d, x, y + 31, bl[:2], font(SANS, 11), INK, 13)
    if c < 2:
        d.line([x + gw + 6, y, x + gw + 6, y + gh - 8], fill=RULE, width=1)

# ---------- DATE CHECK box ----------
dy0 = gy0 + 4 * gh + 6  # 744
d.rectangle([M, dy0, W - M, dy0 + 30], outline=RED, width=2)
dc = "DATE CHECK — BTC $58,760.50 = SUNDAY 29 NOV DAILY CLOSE (FINNHUB / BINANCE) — NOT SAT $59,300, NOT FRI $61,700"
dcf = fit_font(d, dc, SANS_B, 12, CW - 20)
dcw = d.textlength(dc, font=dcf)
d.text(((W - dcw) / 2, dy0 + 8), dc, font=dcf, fill=RED)

# ---------- 18 BRIEFS (2 cols x 9 rows) ----------
by0 = dy0 + 40  # 784
briefs = [
    "BITCOIN — Sunday close $58,760.50; weekly $59,938.80. Worst month in 4 years (-23.5%).",
    "OPENAI — Counter-suing Apple over alleged theft of trade secrets.",
    "UK CYBER — Biggest-spending agency confirms it was hit by a cyberattack.",
    "COLLEGE BOARD — Hackers 'likely used AI' to raid student accounts.",
    "SWITZERLAND — Voters decide on fireworks and arms exports.",
    "EU — Budget talks cut short as spending rows worsen.",
    "MEXICO — Capital erupts over viral 'gringo racism' episodes.",
    "FALKLANDS — Argentine bid to block oil drilling is denied.",
    "PALESTINE — Nine states back statehood by late 2027; polls due Q1 2027.",
    "MACY'S — 100th Thanksgiving parade goes on, with LL Cool J and Gloria Gaynor.",
    "GUANTANAMO — $81M spent on an operation holding just 849 people.",
    "ZELENSKYY — Urges US to press Putin; questions 'friend' remark.",
    "KERCH — Bridge after three Ukrainian attacks; UK reports the damage.",
    "CENTCOM — Denies targeting the Lincoln; secures the Strait of Hormuz.",
    "UTAH — Nightclub shooting: 1 dead, 1 hurt; arrest after SWAT standoff.",
    "COPA LIBERTADORES — Final: Palmeiras v Estudiantes.",
    "TRADE — UN forecasts zero growth in global maritime trade.",
    "MEASLES — Deaths worldwide fall to a historic low, WHO says.",
]
bw = (CW - 16) // 2  # 476
bh = 20
bf2 = font(SANS, 11)
for i, b in enumerate(briefs):
    r, c = divmod(i, 2)
    x = M + c * (bw + 16)
    y = by0 + r * bh
    line = "•  " + b
    # shrink to fit one line
    f = bf2
    if d.textlength(line, font=f) > bw:
        while len(line) > 10 and d.textlength(line + "…", font=f) > bw:
            line = line[:-2]
        line = line + "…"
    d.text((x, y), line, font=f, fill=INK)

# ---------- footer ----------
fy = by0 + 9 * bh + 8  # 972
d.rectangle([M, fy, W - M, fy + 2], fill=INK)
foot = "THE WORLD IN ONE DAY  ·  SUNDAY, 29 NOVEMBER 2026  ·  SOURCES: REUTERS · ONETURN · HANSEN INTEL · FINNHUB · COINGECKO"
ff = fit_font(d, foot, SANS, 11, CW)
fw = d.textlength(foot, font=ff)
d.text(((W - fw) / 2, fy + 8), foot, font=ff, fill=RULE)
d.rectangle([0, H - 8, W, H], fill=RED)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
