#!/usr/bin/env python3
"""Build entry.png for 29 November 2026 world news. Local builder only.

Uses Pillow + DejaVu fonts available on this machine to render the
image once. The submitted program (main.py) is stdlib-only and embeds
the resulting PNG bytes, so it needs no fonts, no Pillow and no network.
"""
import base64
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 38)
F_SUB = font("DejaVuSans-Bold.ttf", 17)
F_KICK = font("DejaVuSans-Bold.ttf", 14)
F_PTITLE = font("DejaVuSans-Bold.ttf", 17)
F_BODY = font("DejaVuSans.ttf", 15)
F_FOOT = font("DejaVuSans.ttf", 14)
F_NUM = font("DejaVuSans-Bold.ttf", 18)

BG = (15, 27, 45)
CARD = (255, 255, 255)
INK = (18, 24, 33)
ACCENTS = [
    (198, 40, 40), (0, 105, 148), (183, 28, 28), (146, 64, 14),
    (27, 94, 32), (123, 31, 162), (0, 77, 64), (55, 71, 79),
]

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_panel(draw, x, y, w, h, num, kicker, title, bullets, accent):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=12, fill=CARD)
    draw.rounded_rectangle([x, y, x + w, y + 44], radius=12, fill=accent)
    draw.rectangle([x, y + 28, x + w, y + 44], fill=accent)
    draw.ellipse([x + 10, y + 9, x + 38, y + 37], fill=(255, 255, 255))
    draw.text((x + 24, y + 23), str(num), font=F_NUM, fill=accent, anchor="mm")
    draw.text((x + 48, y + 10), kicker, font=F_KICK, fill=(255, 255, 255))
    draw.text((x + 48, y + 27), title, font=F_PTITLE, fill=(255, 255, 255))
    ty = y + 52
    for b in bullets:
        lines = wrap(draw, b, F_BODY, w - 28)
        for i, line in enumerate(lines):
            prefix = "• " if i == 0 else "   "
            draw.text((x + 14, ty), prefix + line if i == 0 else line, font=F_BODY, fill=INK)
            ty += 19
        ty += 3
    return ty

def main():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    draw.text((24, 18), "SUNDAY  29  NOVEMBER  2026", font=F_TITLE, fill=(255, 255, 255))
    draw.text((24, 64), "WORLD NEWS IN ONE IMAGE  —  8 STORIES  •  REPORTED 27–29 NOV (UTC)", font=F_SUB, fill=(180, 200, 220))
    draw.rectangle([24, 94, 1000, 96], fill=(255, 193, 7))

    y = 104
    draw.rounded_rectangle([16, y, 1008, y + 148], radius=12, fill=CARD)
    draw.rounded_rectangle([16, y, 1008, y + 44], radius=12, fill=(198, 40, 40))
    draw.rectangle([16, y + 28, 1008, y + 44], fill=(198, 40, 40))
    draw.ellipse([28, y + 9, 56, y + 37], fill=(255, 255, 255))
    draw.text((42, y + 23), "1", font=F_NUM, fill=(198, 40, 40), anchor="mm")
    draw.text((66, y + 10), "HEADLINE  •  TAIWAN  •  ELECTIONS", font=F_KICK, fill=(255, 255, 255))
    draw.text((66, y + 27), "DPP GAINS; NUCLEAR VOTE PASSES", font=F_PTITLE, fill=(255, 255, 255))
    ty = y + 52
    headline = [
        "Sat: KMT wins 11, DPP 10, independent 1 of 22 mayor/magistrate races. DPP flips Taichung; KMT holds Taipei and New Taipei.",
        "Nuclear referendum passes: 7,434,677 yes vs 4,557,768 no (62%). Yes votes clear the 25% electorate threshold.",
        "KMT down from 14 seats in 2022; DPP up from 5. Yunlin won by 173 votes.",
    ]
    for b in headline:
        for line in wrap(draw, b, F_BODY, 960):
            draw.text((30, ty), line, font=F_BODY, fill=INK)
            ty += 19
        ty += 2

    panels = [
        (2, "UKRAINE  •  WAR & TALKS", "NEW MASS STRIKE FEARED", [
            "Thu: Zelenskyy says Russia is preparing a new mass strike on energy and life-support.",
            "Overnight: missiles + 113 drones hit Kyiv and 7 regions; 7 hurt in Kyiv, mall hit.",
            "Thu: Trump says he urged Putin in China to 'pull back' aggression in Europe, seeking a quick deal.",
        ]),
        (3, "GULF  •  STRAIT OF HORMUZ", "2 MORE TANKERS HIT MINES — CLAIMED", [
            "Sat: IRGC Navy says 2 tankers exploded and caught fire after hitting mines near Hormuz.",
            "One off Oman's Khasab port, one east of the strait, it says. Claim not independently verified.",
            "IRGC says they used an unauthorised route, tracking off. No names or casualties given.",
        ]),
        (4, "AFGHANISTAN  •  KUNAR", "SCHOOL BLAST: 10 DEAD, 110 HURT", [
            "Sat 10am: blast beside a school in Andar Ser, Asadabad, kills at least 10 pupils, hurts 110.",
            "Most hurt are children, officials say. Blast blamed on a nearby mining-explosives depot; negligence cited.",
        ]),
        (5, "MYANMAR  •  CIVIL WAR", "AIRSTRIKES KILL AT LEAST 30", [
            "Sat: wedding-venue strike in Moe Bye kills 21, incl. 5 children, and hurts 40+, aid group says.",
            "Market strike in Mrauk-U kills 9, funeral group says; second strike reported late Sat.",
            "NUG says 29 were killed Thu in Magway. Witnesses put the 3-day bombing toll above 60.",
        ]),
        (6, "GAZA  •  MSF CLINIC", "2 MSF WATCHMEN KILLED", [
            "Fri night: Israeli strike at a Gaza City MSF clinic kills 2 watchmen. MSF says they were unarmed.",
            "MSF total in Gaza now 17. WHO chief condemned the strike; clinic services halted.",
            "Israel says they were Hamas operatives posing as guards. Funerals held Sat.",
        ]),
        (7, "SPAIN  •  ELECTION DAY", "SPAIN VOTES IN SNAP ELECTION", [
            "Sun: 38.7m eligible; 350 Congress seats, 176 for a majority. Polls open 09:00-20:00 CET.",
            "Final polls: PP about 31%, PSOE about 29%, Vox about 18%. Most models give PP + Vox a majority.",
            "Sanchez called it after housing decrees failed; a PP-Vox deal could bring Vox into government.",
        ]),
        (8, "SOUTH AMERICA  •  EL NINO FLOODS", "FLOODS: 34 DEAD IN ECUADOR; PERU CITY SWAMPED", [
            "Fri: Ecuador's risk agency reports 34 dead and 47,000 affected by El Nino-linked rains; in Manta, rivers burst their banks.",
            "Peru: 12 hours of rain from Thu floods Piura waist-high; about 2,000 families affected, civil defence says (preliminary).",
            "Both countries are under El Nino emergency; more moderate-to-heavy rain is forecast in northern Peru.",
        ]),
    ]
    x0, y0 = 16, 262
    pw, ph, gap = 488, 172, 10
    for i, (num, kicker, title, bullets) in enumerate(panels):
        x = x0 + (i % 2) * (pw + gap)
        y = y0 + (i // 2) * (ph + gap)
        if i == 6:
            draw_panel(draw, x0, y, 992, 138, num, kicker, title, bullets, ACCENTS[num - 1])
        else:
            draw_panel(draw, x, y, pw, ph, num, kicker, title, bullets, ACCENTS[num - 1])

    fy = 958
    draw.text((24, fy), "DATE CHECK  •  Stories reported 27–29 Nov 2026 (UTC)  •  Claims labelled as claimed / said  •  Tolls are “at least” as reported Sat", font=F_FOOT, fill=(180, 200, 220))
    draw.text((24, fy + 22), "Sources: Focus Taiwan / CEC, Reuters, AP, Al Jazeera, AFP  •  Image: 1024 × 1024 PNG  •  No network  •  Same bytes on every run", font=F_FOOT, fill=(140, 160, 180))

    out = os.path.join(HERE, "entry.png")
    img.save(out, format="PNG", optimize=True)
    with open(out, "rb") as f:
        b64 = base64.b64encode(f.read()).decode("ascii")
    with open(os.path.join(HERE, "entry.png.b64"), "w") as f:
        f.write(b64 + "\n")
    main_py = '''#!/usr/bin/env python3
"""Write the 29 November 2026 world-news image.

Stdlib only, no network. Writes the same bytes on every run to
/output/entry.png (creating /output if needed).
"""
import base64
import os

DATA = (
'''
    for i in range(0, len(b64), 76):
        main_py += "    %r\n" % b64[i:i+76]
    main_py += ''')
\ndef main():
    data = base64.b64decode(DATA)
    for path in ("/output/entry.png", os.path.join("output", "entry.png")):
        try:
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "wb") as f:
                f.write(data)
        except OSError:
            pass
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"), "wb") as f:
        f.write(data)

if __name__ == "__main__":
    main()
'''
    with open(os.path.join(HERE, "main.py"), "w") as f:
        f.write(main_py)
    print(out, os.path.getsize(out))

if __name__ == "__main__":
    main()
