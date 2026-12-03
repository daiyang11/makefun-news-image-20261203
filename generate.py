#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news summary image (1024x1024 PNG).

Local build script only: uses Pillow, which the make.fun grader does NOT
have. The graded entrypoint is main.py, which only copies the image this
script produces (output/entry.png) with the standard library.

All six stories are real, reported on 3 December 2026; see README.md for
sources. The drawing is fully deterministic: no randomness, no timestamps.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "output", "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")

W, H = 1024, 1024
NAVY = (10, 26, 51)        # #0A1A33 header / footer
NAVY2 = (16, 38, 70)       # slightly lighter navy
GOLD = (232, 182, 76)      # #E8B64C
CARD = (247, 248, 250)     # #F7F8FA
INK = (16, 32, 56)         # headline ink
BODY = (58, 68, 84)        # body ink
MUTED = (128, 138, 152)    # source line
WHITE = (255, 255, 255)

STORIES = [
    {
        "tag": "CHINA · N. KOREA",
        "accent": (192, 57, 43),
        "headline": "Kim in Beijing",
        "body": ("Kim Jong Un makes his first state visit to China in 15 "
                 "years. Xi Jinping and Kim agree to tighten ties."),
        "source": "Reuters",
    },
    {
        "tag": "EUROPE",
        "accent": (36, 113, 163),
        "headline": "Germany's \u20ac6.7bn space shield",
        "body": ("Berlin plans a \u20ac6.7 billion space defence package to "
                 "strengthen military satellites and deter hostile acts in "
                 "orbit."),
        "source": "Reuters",
    },
    {
        "tag": "MIDDLE EAST",
        "accent": (20, 143, 119),
        "headline": "US clears military aid for Syria",
        "body": ("President Trump determines Syria is eligible for US "
                 "military assistance, the latest step in normalising "
                 "ties with Damascus."),
        "source": "Reuters",
    },
    {
        "tag": "UKRAINE",
        "accent": (125, 60, 152),
        "headline": "Kyiv pleads for air defences",
        "body": ("Zelenskiy appeals for more air defences as 60 Patriot "
                 "interceptors await Pentagon approval. A Russian drone "
                 "kills a Kyiv opera musician."),
        "source": "Reuters",
    },
    {
        "tag": "INDIA",
        "accent": (202, 111, 30),
        "headline": "India votes to expand parliament",
        "body": ("The Lok Sabha passes the Delimitation Bill: parliament "
                 "grows from 790 to 850 seats, with a 33% quota for women."),
        "source": "Times Now",
    },
    {
        "tag": "USA",
        "accent": (44, 62, 80),
        "headline": "Epstein files bill heads to Trump",
        "body": ("The US Senate unanimously passes a bill forcing the "
                 "release of more Epstein files. It now goes to the "
                 "president to sign."),
        "source": "Associated Press",
    },
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines fitting max_width."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_card(draw, x, y, w, h, story):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD)
    # left accent bar
    draw.rounded_rectangle([x, y, x + 10, y + h], radius=5, fill=story["accent"])
    pad = 26
    tx = x + pad
    content_w = w - pad - 18
    # tag pill
    tag_font = font(F_BOLD, 15)
    tag = story["tag"]
    tw = draw.textlength(tag, font=tag_font)
    pill_w = int(tw) + 20
    draw.rounded_rectangle(
        [tx, y + 14, tx + pill_w, y + 14 + 26], radius=13, fill=story["accent"]
    )
    draw.text((tx + 10, y + 18), tag, font=tag_font, fill=WHITE)
    # headline, up to 2 lines
    head_font = font(F_BOLD, 26)
    head_lines = wrap(draw, story["headline"], head_font, content_w)[:2]
    hy = y + 52
    for line in head_lines:
        draw.text((tx, hy), line, font=head_font, fill=INK)
        hy += 31
    # body, up to 4 lines
    body_font = font(F_REG, 19)
    body_lines = wrap(draw, story["body"], body_font, content_w)[:4]
    by = y + 122
    for line in body_lines:
        draw.text((tx, by), line, font=body_font, fill=BODY)
        by += 25
    # source line
    src_font = font(F_REG, 16)
    draw.text((tx, y + h - 30), "Source: " + story["source"],
              font=src_font, fill=MUTED)


def main():
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img)

    # subtle header band
    draw.rectangle([0, 0, W, 118], fill=NAVY2)
    # gold rule under header
    draw.rectangle([0, 118, W, 122], fill=GOLD)

    # header text
    draw.text((28, 16), "T H E   W O R L D   I N   O N E   I M A G E",
              font=font(F_BOLD, 19), fill=GOLD)
    draw.text((28, 44), "Thursday, 3 December 2026",
              font=font(F_BOLD, 52), fill=WHITE)

    # small globe motif, top right
    cx, cy, r = 936, 60, 38
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=3)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r],
                 outline=GOLD, width=2)
    draw.line([cx - r, cy, cx + r, cy], fill=GOLD, width=2)
    draw.line([cx, cy - r, cx, cy + r], fill=GOLD, width=2)

    # six story cards: 2 cols x 3 rows
    margin, gap_x, gap_y = 28, 24, 18
    card_w = (W - 2 * margin - gap_x) // 2   # 472
    card_h = 250
    top = 140
    for i, story in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (card_w + gap_x)
        y = top + row * (card_h + gap_y)
        draw_card(draw, x, y, card_w, card_h, story)

    # footer
    fy = 928
    draw.rectangle([0, fy, W, H], fill=NAVY2)
    draw.rectangle([0, fy, W, fy + 3], fill=GOLD)
    draw.text((28, fy + 16), "SPORT",
              font=font(F_BOLD, 20), fill=GOLD)
    draw.text((118, fy + 16),
              "Australia beat England by 33 runs in the T20 as Mitchell Marsh hit 105.",
              font=font(F_REG, 20), fill=WHITE)
    draw.text((28, fy + 52),
              "Sources: Reuters  ·  Associated Press  ·  Times Now  —  3 December 2026",
              font=font(F_REG, 16), fill=(176, 186, 200))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    print(f"Wrote {OUT} {size} bytes ({size // 1024} KiB)")


if __name__ == "__main__":
    main()
