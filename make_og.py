#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Main Street Food demo host (t_b9a005c2, 2026-11-26).
Lane painter pattern (make_og v2 doctrine): hard text column — every measured text line must
end <= TEXT_RIGHT; art geometry starts >= ART_LEFT; asserts run before save."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 760
ART_LEFT = 812

BG_TOP = (26, 20, 14)
BG_BOT = (11, 9, 6)
CREAM = (243, 236, 221)
AMBER = (242, 167, 27)
RED = (217, 72, 42)
MUTED = (180, 168, 143)

def DISP(size):
    for c in ["/System/Library/Fonts/Supplemental/Impact.ttf",
              "/System/Library/Fonts/Supplemental/Haettenschweiler.ttf",
              "/System/Library/Fonts/Supplemental/Futura Bold.ttc",
              "/System/Library/Fonts/Supplemental/Arial Bold.ttf"]:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except OSError: pass
    raise SystemExit("no display font found")

def SANS(size, bold=False):
    cands = ["/System/Library/Fonts/Supplemental/Futura Bold.ttc", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"] if bold else \
            ["/System/Library/Fonts/Supplemental/Futura.ttc", "/System/Library/Fonts/Supplemental/Arial.ttf"]
    for c in cands:
        if os.path.exists(c):
            try: return ImageFont.truetype(c, size)
            except OSError: pass
    raise SystemExit("no sans font found")

img = Image.new("RGB", (W, H))
dr = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    dr.line([(0, y), (W, y)], fill=tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3)))

fails, measured = [], []
def text(x, y, s, font, fill, track=0):
    if track:
        s = (" " * 0).join(list(s)) if track == 2 else s.replace(" ", "  ")
    wpx = dr.textlength(s, font=font)
    dr.text((x, y), s, font=font, fill=fill)
    right = x + wpx
    measured.append((s[:28], round(right)))
    if right > TEXT_RIGHT: fails.append(f"text right {round(right)} > {TEXT_RIGHT}: {s[:40]!r}")
    return y + font.size

def fit_disp(s, ladder):
    """pick the largest display size whose measured width fits the text column"""
    for size in ladder:
        f = DISP(size)
        if dr.textlength(s, font=f) <= TEXT_RIGHT - X0:
            return f
    raise SystemExit(f"no size fits {s!r} in text column")

X0 = X = 64
y = text(X, 58, "N O W  O P E N  ·  D O W N T O W N", SANS(26, True), AMBER)
y = text(X, y + 30, "NEW PORT RICHEY, FL", SANS(26, True), AMBER)

f_big = fit_disp("MAIN STREET", [128, 118, 108, 98])
y = text(X, y + 38, "MAIN STREET", f_big, CREAM)
y = text(X, y + 6, "FOOD", DISP(110), (255, 255, 255))

y = text(X, y + 34, "GOOD FOOD. LATE NIGHTS. MAIN STREET.", fit_disp("GOOD FOOD. LATE NIGHTS. MAIN STREET.", [46, 42, 38, 34, 30]), RED)

dr.line([(X, y + 12), (X + 664, y + 12)], fill=(120, 96, 52), width=2)
y = text(X, y + 30, "5743 Main Street · Open Thu–Sat late", SANS(26), MUTED)
y = text(X, y + 6, "tacos · wings · hot dogs · boiled peanuts", SANS(24), MUTED)

# --- art column: neon "OPEN LATE" sign box, glow rings outside frame at >= ART_LEFT
fx, fy, fw, fh = ART_LEFT + 28, 118, 300, 396
for i, (grow, alpha) in enumerate([(26, 28), (17, 52), (9, 96)]):
    dr.rounded_rectangle([fx - grow, fy - grow, fx + fw + grow, fy + fh + grow],
                         radius=22 + grow, outline=RED + (alpha,), width=7)
dr.rounded_rectangle([fx, fy, fx + fw, fy + fh], radius=22, outline=AMBER, width=5)
dr.rounded_rectangle([fx + 16, fy + 16, fx + fw - 16, fy + fh - 16], radius=14, outline=AMBER, width=2)

f_open = DISP(96)
ow = dr.textlength("OPEN", font=f_open)
dr.text((fx + (fw - ow) / 2, fy + 88), "OPEN", font=f_open, fill=AMBER)
f_late = DISP(44)
lw = dr.textlength("LATE", font=f_late)
dr.text((fx + (fw - lw) / 2, fy + 205), "LATE", font=f_late, fill=(255, 255, 255))
dr.line([(fx + 60, fy + 290), (fx + fw - 60, fy + 290)], fill=RED, width=3)
f_est = SANS(22, True)
ew = dr.textlength("EST. 2026", font=f_est)
dr.text((fx + (fw - ew) / 2, fy + 312), "EST. 2026", font=f_est, fill=MUTED)

if measured:
    print("measured text rights:", measured)
if fails:
    print("OG FAIL:", *fails, sep="\n  "); raise SystemExit(1)
img.save(OUT, "PNG", optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes")
