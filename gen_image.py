#!/usr/bin/env python3
"""Draw the 28 November 2026 front page (1024x1024 PNG) with Pillow.

Layout: masthead with the date, a lead banner with a hand-drawn scene of
the Kunar valley on Saturday morning — mountains, the school, a rising
smoke column — six story cards, and a footer ticker of briefs.
Deterministic: no randomness, no timestamps, no network. Re-running this
script reproduces the identical PNG bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, max_w, text, fnt, fill, leading=None):
    """Draw wrapped text; return the y just below the last line."""
    leading = leading or int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), (247, 243, 234))  # newsprint cream
    d = ImageDraw.Draw(img)
    ink = (18, 18, 18)
    red = (178, 34, 28)
    navy = (24, 52, 96)
    grey = (90, 88, 82)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 96], fill=navy)
    d.text((512, 14), "THE WORLD TODAY", font=font(SERIF_B, 58),
           fill=(255, 255, 255), anchor="ma")
    d.text((512, 74), "SATURDAY, 28 NOVEMBER 2026  •  ONE DAY, ONE PAGE",
           font=font(SANS_B, 17), fill=(214, 222, 235), anchor="ma")
    d.line([24, 104, W - 24, 104], fill=red, width=4)

    # ---- lead story ----------------------------------------------------
    d.text((24, 118), "A BLAST BESIDE AN AFGHAN SCHOOL",
           font=font(SERIF_B, 40), fill=red)
    d.text((24, 168), "Seven students killed, up to 99 hurt as a depot blast hits a school in Kunar",
           font=font(SERIF_B, 21), fill=ink)

    # Scene: Saturday morning in the Kunar valley — pale sky, mountain
    # ridges, the low school building, and a smoke column rising where
    # the depot stood. Sombre, no graphic detail.
    sx, sy, sw, sh = 24, 204, 976, 190
    d.rectangle([sx, sy, sx + sw, sy + sh], fill=(214, 222, 228))  # morning sky
    # low sun
    d.ellipse([sx + 852, sy + 14, sx + 902, sy + 64], fill=(250, 226, 160))
    d.ellipse([sx + 860, sy + 22, sx + 894, sy + 56], fill=(252, 238, 190))
    # far mountain ridge
    d.polygon([(sx, sy + 118), (sx + 90, sy + 52), (sx + 180, sy + 96),
               (sx + 280, sy + 44), (sx + 380, sy + 100), (sx + 470, sy + 58),
               (sx + 580, sy + 104), (sx + 700, sy + 48), (sx + 800, sy + 98),
               (sx + 900, sy + 60), (sx + sw, sy + 104), (sx + sw, sy + sh),
               (sx, sy + sh)], fill=(120, 138, 158))
    # near ridge
    d.polygon([(sx, sy + 138), (sx + 120, sy + 96), (sx + 260, sy + 130),
               (sx + 420, sy + 92), (sx + 560, sy + 132), (sx + 720, sy + 98),
               (sx + 860, sy + 132), (sx + sw, sy + 108), (sx + sw, sy + sh),
               (sx, sy + sh)], fill=(84, 102, 92))
    # valley floor
    d.rectangle([sx, sy + 150, sx + sw, sy + sh], fill=(96, 110, 78))
    # the school: low white building with a flat roof, blue door, windows
    bx, by = 90, 118
    d.rectangle([sx + bx, sy + by, sx + bx + 210, sy + 168], fill=(238, 232, 220))
    d.rectangle([sx + bx - 6, sy + by - 8, sx + bx + 216, sy + by],
                fill=(150, 60, 40))
    for wx in (bx + 18, bx + 62, bx + 106, bx + 150):
        d.rectangle([sx + wx, sy + by + 16, sx + wx + 28, sy + by + 40],
                    fill=(52, 84, 110))
    d.rectangle([sx + bx + 88, sy + by + 44, sx + bx + 122, sy + 168],
                fill=(52, 84, 110))
    # flagpole beside the school
    d.line([sx + 330, sy + 84, sx + 330, sy + 168], fill=(60, 60, 60), width=3)
    d.polygon([(sx + 330, sy + 84), (sx + 366, sy + 92), (sx + 330, sy + 100)],
              fill=(178, 34, 28))
    # poplar trees along the road
    for tx in (420, 470, 780, 830, 890):
        d.polygon([(sx + tx, sy + 96), (sx + tx + 12, sy + 128),
                   (sx + tx + 24, sy + 96), (sx + tx + 12, sy + 168)],
                  fill=(56, 84, 52))
        d.rectangle([sx + tx + 10, sy + 150, sx + tx + 14, sy + 168],
                    fill=(90, 70, 50))
    # smoke column rising from the depot, right of the school
    for cx, cy, r in [(620, 108, 14), (632, 88, 19), (618, 66, 24),
                      (634, 44, 28), (620, 24, 30), (640, 8, 26)]:
        d.ellipse([sx + cx - r, sy + cy - r, sx + cx + r, sy + cy + r],
                  fill=(110, 108, 102))
    for cx, cy, r in [(628, 96, 10), (622, 72, 14), (632, 50, 16),
                      (624, 28, 18)]:
        d.ellipse([sx + cx - r, sy + cy - r, sx + cx + r, sy + cy + r],
                  fill=(140, 138, 132))
    # road at the foot of the scene
    d.rectangle([sx, sy + 168, sx + sw, sy + sh], fill=(150, 142, 128))
    d.line([sx, sy + 179, sx + sw, sy + 179], fill=(247, 243, 234), width=2)
    d.text((sx + 8, sy + sh - 26), "ASADABAD, KUNAR  •  SATURDAY MORNING",
           font=font(SANS_B, 14), fill=(255, 255, 255))

    lead_body = (
        "An explosion at a depot storing mining explosives beside a "
        "middle school in Asadabad, Kunar, killed seven students and "
        "injured up to 99 others on Saturday morning. Officials blame "
        "negligence at the depot; the toll may rise as the injured are counted."
    )
    draw_text_block(d, 24, 406, 976, lead_body, font(SERIF, 20), ink)

    # ---- story cards ---------------------------------------------------
    cards = [
        ("DRONES OVER RUSSIA",
         "Russia says it shot down 1,246 Ukrainian drones overnight — "
         "a record claim that could not be verified. Kyiv proposes a "
         "Black Sea ceasefire; Moscow has not replied."),
        ("MISSILE OVER RIYADH",
         "Saudi air defences destroy a Houthi cruise missile aimed at "
         "Riyadh — the third weapon fired at the kingdom in 72 hours."),
        ("TWO MSF STAFF KILLED IN GAZA",
         "An Israeli strike kills two Doctors Without Borders guards "
         "outside a Gaza City clinic; MSF says 17 of its staff have "
         "now been killed in Gaza."),
        ("VICTORIA TURNS BLUE",
         "Australia's conservatives win a landslide in Victoria, "
         "ending 12 years of Labor. Jess Wilson is set to become the "
         "state's first popularly elected female premier."),
        ("TAIWAN VOTES UNDER SHADOW",
         "Taiwan votes in local elections and a nuclear-power "
         "referendum as China sends 33 warplanes and eight warships "
         "around the island."),
        ("SPAIN VOTES TOMORROW",
         "Spain heads to a snap general election on Sunday, with "
         "final polls putting the conservative People's Party ahead "
         "of Sánchez's Socialists."),
    ]
    cw, chh = 476, 128
    x0, y0 = 24, 496
    for i, (title, body) in enumerate(cards):
        cx = x0 + (i % 2) * (cw + 24)
        cy = y0 + (i // 2) * (chh + 12)
        d.rectangle([cx, cy, cx + cw, cy + chh], outline=(150, 146, 138), width=2)
        d.rectangle([cx, cy, cx + 8, cy + chh], fill=red)
        d.text((cx + 20, cy + 10), title, font=font(SANS_B, 20), fill=navy)
        draw_text_block(d, cx + 20, cy + 40, cw - 36, body,
                        font(SANS, 16), ink, leading=21)

    # ---- footer ticker -------------------------------------------------
    fy = 496 + 3 * chh + 2 * 12 + 14
    d.line([24, fy, W - 24, fy], fill=red, width=3)
    d.text((24, fy + 10), "ALSO TODAY", font=font(SANS_B, 18), fill=red)
    briefs = (
        "Germany passes a record €556bn budget  •  Kenya cult leader "
        "guilty over 123 deaths  •  Peru helicopter crash kills eight  •  "
        "US disables ship in the Gulf of Oman  •  Ukraine says it sank "
        "the warship Merkury  •  Argentina bans money-printing  •  "
        "Uganda's first mRNA Ebola vaccine trial  •  South Sudan voter "
        "sign-up closes"
    )
    draw_text_block(d, 24, fy + 36, 976, briefs, font(SANS, 16), grey, leading=21)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
