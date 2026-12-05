# draw_entry.py — draws entry.png for make.fun bounty news-image-20261205.
# A flat newspaper-style front page, drawn with PIL (no copied artwork, no photos).
# Stories verified from major outlets on the morning of Sat 5 Dec 2026 (07:00 WIB).
# Run: python3 draw_entry.py  ->  writes entry.png (1024x1024) next to this file.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (245, 241, 232)      # paper
NAVY = (21, 34, 56)       # header / ticker
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
INK = (26, 26, 26)
GREY = (90, 90, 90)
RED = (178, 34, 34)
TEAL = (15, 118, 110)
SLATE = (51, 65, 145)
PLUM = (122, 63, 120)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
BOLD = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans-Bold.ttf", s)
REG = lambda s: ImageFont.truetype(FONT_DIR + "DejaVuSans.ttf", s)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def wrap(text, font, max_w):
    """Greedy word wrap by measured pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def spaced_text(x, y, text, font, fill, spacing=3, anchor="la"):
    """Draw text with extra letter spacing (for the masthead kicker)."""
    if anchor == "ma":
        total = sum(d.textlength(ch, font=font) + spacing for ch in text) - spacing
        x = x - total / 2
    cx = x
    for ch in text:
        d.text((cx, y), ch, font=font, fill=fill)
        cx += d.textlength(ch, font=font) + spacing


def rrect(box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


# ---------------------------------------------------------------- header
rrect([16, 14, 1008, 154], 14, fill=NAVY)
spaced_text(512, 30, "THE WORLD TODAY", BOLD(26), GOLD, spacing=6, anchor="ma")
d.text((512, 60), "SATURDAY, 5 DECEMBER 2026", font=BOLD(52), fill=WHITE, anchor="ma")
d.line([60, 124, 964, 124], fill=GOLD, width=2)
d.text((512, 130), "SIX STORIES FROM AROUND THE GLOBE  ·  MORNING EDITION",
       font=REG(18), fill=(200, 205, 215), anchor="ma")


def courthouse(x, y, s, color):
    """Simple courthouse glyph: pediment, columns, steps."""
    d.polygon([(x, y + 22 * s), (x + 50 * s, y), (x + 100 * s, y + 22 * s)], fill=color)
    for i in range(3):
        cx = x + (14 + i * 32) * s
        d.rectangle([cx, y + 28 * s, cx + 12 * s, y + 72 * s], fill=color)
    d.rectangle([x, y + 78 * s, x + 100 * s, y + 84 * s], fill=color)
    d.rectangle([x - 6 * s, y + 88 * s, x + 106 * s, y + 94 * s], fill=color)


def bitcoin_glyph(x, y, s, color):
    d.ellipse([x, y, x + 64 * s, y + 64 * s], outline=color, width=int(5 * s))
    d.text((x + 32 * s, y + 30 * s), "B", font=BOLD(int(40 * s)), fill=color, anchor="mm")
    d.line([x + 22 * s, y + 4 * s, x + 22 * s, y + 60 * s], fill=color, width=int(4 * s))
    d.line([x + 42 * s, y + 4 * s, x + 42 * s, y + 60 * s], fill=color, width=int(4 * s))


def scales_glyph(x, y, s, color):
    d.line([x + 32 * s, y + 4 * s, x + 32 * s, y + 56 * s], fill=color, width=int(4 * s))
    d.line([x + 4 * s, y + 12 * s, x + 60 * s, y + 12 * s], fill=color, width=int(4 * s))
    d.line([x + 32 * s, y + 56 * s, x + 14 * s, y + 62 * s], fill=color, width=int(4 * s))
    d.line([x + 32 * s, y + 56 * s, x + 50 * s, y + 62 * s], fill=color, width=int(4 * s))
    for cx in (10, 54):
        d.line([x + cx * s, y + 12 * s, x + (cx - 8) * s, y + 34 * s], fill=color, width=int(3 * s))
        d.line([x + cx * s, y + 12 * s, x + (cx + 8) * s, y + 34 * s], fill=color, width=int(3 * s))
        d.polygon([(x + (cx - 12) * s, y + 34 * s), (x + (cx + 12) * s, y + 34 * s),
                   (x + cx * s, y + 46 * s)], fill=color)


def mountain_glyph(x, y, s, color):
    d.polygon([(x, y + 60 * s), (x + 26 * s, y + 14 * s), (x + 52 * s, y + 60 * s)], fill=color)
    d.polygon([(x + 30 * s, y + 60 * s), (x + 52 * s, y + 26 * s), (x + 64 * s, y + 60 * s)], fill=color)


def chart_glyph(x, y, s, color):
    for i, h in enumerate((26, 40, 18)):
        bx = x + (6 + i * 20) * s
        d.rectangle([bx, y + (58 - h) * s, bx + 12 * s, y + 58 * s], fill=color)
    d.line([x + 2 * s, y + 12 * s, x + 62 * s, y + 2 * s], fill=RED, width=int(5 * s))
    d.polygon([(x + 62 * s, y + 2 * s), (x + 50 * s, y + 2 * s), (x + 62 * s, y + 14 * s)], fill=RED)


# ---------------------------------------------------------------- lead story
rrect([16, 166, 1008, 350], 12, fill=WHITE)
d.rectangle([16, 178, 24, 338], fill=RED)
d.text((44, 182), "LEAD STORY  ·  UNITED STATES", font=BOLD(20), fill=RED)
d.text((44, 212), "Firing squad at Fort Hood today", font=BOLD(42), fill=INK)
lead_body = ("Nidal Hasan faces a firing squad at 1 p.m. CT — the first U.S. military "
             "execution since 1961. The Supreme Court refused a final stay on Friday.")
for i, line in enumerate(wrap(lead_body, REG(22), 800)):
    d.text((44, 268 + i * 30), line, font=REG(22), fill=(60, 60, 60))
courthouse(884, 216, 1.0, RED)


# ---------------------------------------------------------------- story grid
PANELS = [
    dict(tag="MARKETS", color=GOLD, glyph=bitcoin_glyph,
         head="Bitcoin falls below $50,000",
         body="First time since August 2024. Down more than 60% from its peak near "
              "$126,000 as quantum-security fears spread."),
    dict(tag="UNITED STATES · POLITICS", color=SLATE, glyph=scales_glyph,
         head="Bolton jailed for six months",
         body="Ex-Trump adviser John Bolton was sentenced for mishandling classified "
              "material. He must report to prison by 8 February."),
    dict(tag="PAKISTAN · SECURITY", color=TEAL, glyph=mountain_glyph,
         head="Hostages seized at copper mine",
         body="Militants attacked Barrick's Reko Diq camp in Balochistan and took "
              "several hostages, including foreign nationals."),
    dict(tag="ECONOMY · UNITED STATES", color=PLUM, glyph=chart_glyph,
         head="U.S. jobs stall in November",
         body="Payrolls fell by 6,000, far below forecasts of about 90,000. "
              "Unemployment eased to 4.0% ahead of the Fed's 9 Dec decision."),
]

gx, gy = [16, 520], [362, 612]
for idx, p in enumerate(PANELS):
    x, y = gx[idx % 2], gy[idx // 2]
    rrect([x, y, x + 488, y + 238], 12, fill=WHITE)
    d.rectangle([x, y + 12, x + 8, y + 226], fill=p["color"])
    d.text((x + 26, y + 18), p["tag"], font=BOLD(19), fill=p["color"])
    # icon chip, top right
    rrect([x + 388, y + 16, x + 468, y + 96], 10, fill=p["color"])
    p["glyph"](x + 404, y + 32, 1.0, WHITE)
    head_lines = wrap(p["head"], BOLD(29), 340)
    for i, line in enumerate(head_lines):
        d.text((x + 26, y + 52 + i * 36), line, font=BOLD(29), fill=INK)
    body_top = y + 52 + len(head_lines) * 36 + 8
    for i, line in enumerate(wrap(p["body"], REG(21), 436)):
        d.text((x + 26, body_top + i * 28), line, font=REG(21), fill=(60, 60, 60))

# ---------------------------------------------------------------- ticker
rrect([16, 862, 1008, 946], 12, fill=NAVY)
d.text((40, 878), "ALSO", font=BOLD(24), fill=GOLD)
d.text((40, 906), "TODAY", font=BOLD(24), fill=GOLD)
d.line([150, 876, 150, 932], fill=(90, 100, 120), width=2)
ticker = [
    "CHESS — Sindarov leads Gukesh 5½–3½ after Game 9 ends in a 41-move draw",
    "CRICKET — Andhra & Baroda reach the Syed Mushtaq Ali Trophy final",
]
for i, line in enumerate(ticker):
    f = REG(21)
    while d.textlength(line, font=f) > 800 and f.size > 17:
        f = REG(f.size - 1)
    d.text((170, 874 + i * 34), line, font=f, fill=WHITE)

# ---------------------------------------------------------------- footer
d.text((512, 962),
       "Sources: Reuters · BBC · Associated Press · Wall Street Journal · U.S. Bureau of Labor Statistics · Chess.com",
       font=REG(17), fill=GREY, anchor="ma")
d.text((512, 986), "Stories as reported by 07:00 WIB, Saturday 5 December 2026",
       font=REG(17), fill=GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
