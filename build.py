#!/usr/bin/env python3
"""Deterministic Pillow build: Friday 4 December 2026, the world in one page.
13 illustrated cards + 16 briefs = 29 items, every item reported Fri 4 Dec.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (247, 243, 234)
CARD = (255, 253, 247)
INK = (22, 22, 22)
MUTED = (92, 88, 80)
RULE = (196, 188, 172)
DARK = (24, 24, 28)
RED = (178, 34, 34)
NAVY = (31, 58, 95)
TEAL = (0, 105, 105)
GREEN = (28, 110, 62)
AMBER = (166, 106, 0)
PURPLE = (96, 52, 120)
ORANGE = (190, 96, 20)
BROWN = (128, 84, 32)

FD = "/usr/share/fonts/truetype/dejavu/"
def font(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

def text_w(s, f):
    return d.textlength(s, font=f)

def fit(s, f, max_w):
    while s and text_w(s, f) > max_w:
        s = s[:-1]
    return s.rstrip(" ,;·-")

def wrap(s, f, max_w, max_lines):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(t, f) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w_
            if len(lines) == max_lines:
                break
    if len(lines) < max_lines and cur:
        lines.append(cur)
    return lines[:max_lines]

def put(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

# ---------------------------------------------------------------- scenes
def scene(kind, x, y, w, h, accent):
    d.rounded_rectangle([x, y, x + w, y + h], 4, fill=(232, 236, 238))
    cx, cy = x + w / 2, y + h / 2
    if kind == "kyiv":
        d.rectangle([x, y, x + w, y + h * 0.62], fill=(176, 196, 214))
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(84, 92, 104))
        for i, bh in enumerate([0.34, 0.48, 0.28, 0.42, 0.3, 0.5, 0.36]):
            bx = x + 8 + i * (w - 16) / 7
            d.rectangle([bx, y + h * 0.66 - h * bh, bx + (w - 16) / 7 - 5, y + h * 0.66],
                        fill=(52, 60, 74))
            for r in range(3):
                for c in range(2):
                    if (i + r + c) % 3:
                        d.rectangle([bx + 4 + c * 9, y + h * 0.66 - h * bh + 5 + r * 9,
                                     bx + 8 + c * 9, y + h * 0.66 - h * bh + 9 + r * 9],
                                    fill=(246, 205, 110))
        # flag at half-mast
        d.line([cx, y + 5, cx, y + h * 0.9], fill=(40, 40, 40), width=3)
        fw, fh = w * 0.2, h * 0.3
        d.rectangle([cx, y + h * 0.3, cx + fw, y + h * 0.3 + fh / 2], fill=(0, 91, 187))
        d.rectangle([cx, y + h * 0.3 + fh / 2, cx + fw, y + h * 0.3 + fh], fill=(255, 213, 0))
        for i in range(7):  # candles
            px = x + 16 + i * (w - 32) / 6
            d.ellipse([px - 3, y + h - 13, px + 3, y + h - 5], fill=(255, 176, 66))
            d.rectangle([px - 2, y + h - 6, px + 2, y + h - 2], fill=(240, 238, 230))
    elif kind == "hormuz":
        d.rectangle([x, y, x + w, y + h], fill=(222, 205, 168))
        d.polygon([(x, y + h * 0.42), (x + w * 0.55, y + h * 0.3), (x + w, y + h * 0.52),
                   (x + w, y + h * 0.78), (x + w * 0.45, y + h * 0.66), (x, y + h * 0.8)],
                  fill=(64, 116, 150))
        put(x + 8, y + 4, "IRAN", font(SANS_B, 10), (90, 70, 40))
        put(x + w - 44, y + h - 15, "OMAN", font(SANS_B, 10), (90, 70, 40), "ra")
        for i, (tx, ty) in enumerate([(0.2, 0.52), (0.52, 0.46), (0.8, 0.6)]):
            px, py = x + w * tx, y + h * ty
            d.polygon([(px - 22, py), (px + 22, py), (px + 15, py + 8), (px - 15, py + 8)],
                      fill=(36, 40, 48))
            d.rectangle([px - 4, py - 8, px + 8, py], fill=(200, 60, 50))
            mx, my = px + 30, py + 12
            for a in range(0, 360, 45):
                d.line([mx, my, mx + 7 * math.cos(math.radians(a)),
                        my + 7 * math.sin(math.radians(a))], fill=RED, width=2)
            d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=RED)
    elif kind == "kim":
        d.rectangle([x, y, x + w, y + h], fill=(244, 205, 160))
        d.ellipse([x + w * 0.72, y + 6, x + w * 0.72 + 34, y + 40], fill=(248, 168, 60))
        d.polygon([(x, y + h * 0.62), (x + w * 0.3, y + h * 0.3), (x + w * 0.55, y + h * 0.62)],
                  fill=(110, 116, 128))
        d.polygon([(x + w * 0.45, y + h * 0.62), (x + w * 0.72, y + h * 0.36),
                   (x + w, y + h * 0.62)], fill=(88, 96, 112))
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(70, 74, 80))
        ty = y + h * 0.66
        d.rounded_rectangle([x + 14, ty, x + w - 14, ty + h * 0.2], 5, fill=(44, 66, 52))
        d.rectangle([x + 14, ty + h * 0.07, x + w - 14, ty + h * 0.11], fill=(214, 178, 84))
        for i in range(11):
            wx = x + 24 + i * (w - 52) / 10
            d.rectangle([wx, ty + 4, wx + 12, ty + 12], fill=(250, 226, 150))
        for i in range(9):
            wx = x + 26 + i * (w - 52) / 8
            d.ellipse([wx - 5, ty + h * 0.2, wx + 5, ty + h * 0.2 + 10], fill=(20, 20, 20))
        put(x + 10, y + 5, "BEIJING  →  PYONGYANG · DAWN", font(SANS_B, 10), (96, 58, 30))
    elif kind == "payrolls":
        d.rectangle([x, y, x + w, y + h], fill=(238, 240, 244))
        zero = y + h * 0.55
        d.line([x + 10, zero, x + w - 8, zero], fill=INK, width=2)
        heights = [0.3, 0.36, 0.26, 0.18, -0.3]
        for i, bh in enumerate(heights):
            bx = x + 18 + i * (w - 36) / 5
            top = zero - bh * h
            d.rectangle([bx, min(top, zero), bx + 20, max(top, zero)],
                        fill=RED if bh < 0 else NAVY)
        d.line([x + 16, y + h * 0.22, x + w - 24, y + h * 0.8], fill=RED, width=3)
        d.rectangle([x + w - 52, y + 2, x + w - 6, y + 19], fill=(238, 240, 244))
        put(x + w - 10, y + 4, "−6,000", font(SANS_B, 12), RED, "ra")
    elif kind == "rbi":
        d.rectangle([x, y, x + w, y + h], fill=(240, 234, 220))
        d.polygon([(x + 18, y + h * 0.34), (cx, y + 8), (x + w - 18, y + h * 0.34)],
                  fill=(120, 92, 52))
        for i in range(5):
            bx = x + 26 + i * (w - 52) / 4
            d.rectangle([bx - 5, y + h * 0.4, bx + 5, y + h * 0.82], fill=(150, 122, 78))
        d.rectangle([x + 16, y + h * 0.82, x + w - 16, y + h * 0.9], fill=(120, 92, 52))
        d.line([x + w * 0.62, y + h * 0.72, x + w * 0.88, y + h * 0.2], fill=RED, width=4)
        d.polygon([(x + w * 0.88, y + h * 0.12), (x + w * 0.8, y + h * 0.24),
                   (x + w * 0.94, y + h * 0.28)], fill=RED)
        d.rectangle([x + 6, y + 2, x + 56, y + 19], fill=(240, 234, 220))
        put(x + 10, y + 4, "+50bp", font(SANS_B, 12), RED)
    elif kind == "btc":
        d.rectangle([x, y, x + w, y + h], fill=(238, 232, 222))
        pts = [(x + 10, y + 10), (x + w * 0.35, y + h * 0.3), (x + w * 0.55, y + h * 0.42),
               (x + w * 0.78, y + h * 0.78), (x + w - 12, y + h * 0.86)]
        d.line(pts, fill=ORANGE, width=4)
        d.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=(247, 147, 26),
                  outline=(180, 100, 10), width=3)
        put(cx, cy - 11, "B", font(SANS_B, 20), (255, 255, 255), "ma")
        put(x + 8, y + h - 16, "28-MO LOW", font(SANS_B, 9), ORANGE)
    elif kind == "hospital":
        d.rectangle([x, y, x + w, y + h], fill=(226, 238, 238))
        d.rectangle([x + 22, y + h * 0.3, x + w * 0.62, y + h * 0.88], fill=(250, 250, 248),
                    outline=(120, 140, 140), width=2)
        d.rectangle([cx - w * 0.16 - 4, y + h * 0.42, cx - w * 0.16 + 4, y + h * 0.68], fill=TEAL)
        d.rectangle([cx - w * 0.16 - 11, y + h * 0.5, cx - w * 0.16 + 11, y + h * 0.6], fill=TEAL)
        for r in range(2):
            for c in range(2):
                d.rectangle([x + 84 + c * 18, y + h * 0.36 + r * 14,
                             x + 95 + c * 18, y + h * 0.36 + r * 14 + 9],
                            fill=(186, 214, 220))
        gx = x + w * 0.72
        d.rounded_rectangle([gx, y + h * 0.28, gx + 26, y + h * 0.88], 4,
                            outline=INK, width=2)
        d.rectangle([gx + 3, y + h * 0.74, gx + 23, y + h * 0.85], fill=RED)
        put(gx + 13, y + h * 0.88 + 1, "FUEL", font(SANS_B, 8), RED, "ma")
    elif kind == "wheat":
        d.rectangle([x, y, x + w, y + h], fill=(244, 232, 204))
        d.rectangle([x, y + h * 0.78, x + w, y + h], fill=(196, 156, 92))
        for i in range(5):
            px = x + 26 + i * (w - 52) / 4
            d.line([px, y + h * 0.86, px, y + h * 0.3], fill=(150, 104, 36), width=3)
            for r in range(6):
                gy = y + h * 0.22 + r * 6
                off = -7 if r % 2 else 1
                d.ellipse([px + off, gy, px + off + 7, gy + 10], fill=(220, 172, 66))
                d.line([px, gy, px + (6 if r % 2 else -6), gy - 7], fill=(190, 146, 58), width=1)
        # drone
        dx, dy = x + w * 0.8, y + 12
        d.line([dx - 12, dy, dx + 12, dy], fill=(60, 60, 60), width=3)
        d.ellipse([dx - 16, dy - 4, dx - 8, dy + 3], outline=(60, 60, 60), width=2)
        d.ellipse([dx + 8, dy - 4, dx + 16, dy + 3], outline=(60, 60, 60), width=2)
        d.rectangle([dx - 4, dy + 2, dx + 4, dy + 9], fill=(60, 60, 60))
    elif kind == "plane":
        d.rectangle([x, y, x + w, y + h], fill=(206, 226, 238))
        d.ellipse([x + w - 42, y + 6, x + w - 12, y + 36], fill=(250, 204, 92))
        d.polygon([(x + 16, y + h * 0.5), (x + w * 0.78, y + h * 0.22),
                   (x + w * 0.86, y + h * 0.34), (x + w * 0.42, y + h * 0.62),
                   (x + 24, y + h * 0.64)],
                  fill=(250, 250, 250), outline=NAVY)
        d.polygon([(x + w * 0.44, y + h * 0.52), (x + w * 0.58, y + h * 0.72),
                   (x + w * 0.66, y + h * 0.7), (x + w * 0.56, y + h * 0.46)], fill=NAVY)
        d.polygon([(x + 24, y + h * 0.52), (x + 36, y + h * 0.3), (x + 50, y + h * 0.34),
                   (x + 46, y + h * 0.54)], fill=GREEN)
        for i in range(6):
            wx = x + w * 0.42 + i * 11
            d.ellipse([wx, y + h * 0.42 - i, wx + 5, y + h * 0.42 + 5 - i], fill=NAVY)
        d.polygon([(x, y + h), (x + w * 0.55, y + h * 0.74), (x + w, y + h * 0.74),
                   (x + w, y + h)], fill=(90, 96, 104))
        d.line([x + w * 0.3, y + h, x + w * 0.72, y + h * 0.76], fill=(255, 255, 255), width=3)
    elif kind == "finland":
        d.rectangle([x, y, x + w, y + h], fill=(220, 232, 226))
        d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(240, 244, 242))
        for i in range(6):
            px = x + 18 + i * (w - 36) / 5
            ph = h * (0.42 + 0.08 * (i % 3))
            d.polygon([(px - 13, y + h * 0.78), (px, y + h * 0.78 - ph),
                       (px + 13, y + h * 0.78)], fill=(34, 92, 62))
            d.rectangle([px - 2, y + h * 0.78, px + 2, y + h * 0.86], fill=(96, 64, 36))
        d.rectangle([cx - 38, y + h * 0.52, cx + 38, y + h * 0.82], fill=(112, 96, 78))
        d.polygon([(cx - 42, y + h * 0.52), (cx, y + h * 0.34), (cx + 42, y + h * 0.52)],
                  fill=(84, 70, 56))
        for i in range(4):
            d.rectangle([cx - 24 + i * 14, y + h * 0.64, cx - 16 + i * 14, y + h * 0.74],
                        fill=(250, 226, 150))
    elif kind == "papua":
        d.rectangle([x, y, x + w, y + h], fill=(196, 216, 224))
        d.polygon([(x, y + h * 0.7), (x + w * 0.34, y + h * 0.18), (x + w * 0.62, y + h * 0.7)],
                  fill=(62, 104, 92))
        d.polygon([(x + w * 0.45, y + h * 0.7), (x + w * 0.76, y + h * 0.28),
                   (x + w, y + h * 0.7)], fill=(48, 88, 80))
        d.rectangle([x, y + h * 0.7, x + w, y + h], fill=(112, 140, 92))
        for i in range(4):
            hx = x + 16 + i * (w - 40) / 3
            d.rectangle([hx, y + h * 0.74, hx + 24, y + h * 0.92], fill=(248, 244, 232))
            d.polygon([(hx - 3, y + h * 0.74), (hx + 12, y + h * 0.62), (hx + 27, y + h * 0.74)],
                      fill=(168, 84, 52))
        for sx in (x + w * 0.3, x + w * 0.68):
            for r in range(4):
                d.ellipse([sx - 5 - r * 2, y + h * 0.34 - r * 9, sx + 5 + r * 2,
                           y + h * 0.34 - r * 9 + 10], fill=(110, 110, 114))
    elif kind == "clock":
        d.rectangle([x, y, x + w, y + h], fill=(238, 234, 224))
        for i in range(5):
            bx = x + 18 + i * (w * 0.42) / 4
            d.rectangle([bx - 4, y + h * 0.42, bx + 4, y + h * 0.84], fill=(150, 136, 112))
        d.polygon([(x + 8, y + h * 0.42), (x + w * 0.3, y + h * 0.2),
                   (x + w * 0.52, y + h * 0.42)], fill=(120, 106, 84))
        d.ellipse([x + w * 0.62, y + h * 0.14, x + w * 0.62 + h * 0.66, y + h * 0.8],
                  fill=(255, 255, 255), outline=RED, width=4)
        ccx, ccy = x + w * 0.62 + h * 0.33, y + h * 0.47
        d.line([ccx, ccy, ccx, ccy - h * 0.24], fill=INK, width=3)
        d.line([ccx, ccy, ccx + h * 0.2, ccy + h * 0.1], fill=RED, width=3)
        put(x + 8, y + h - 15, "SUNDAY DEADLINE", font(SANS_B, 9), RED)
    elif kind == "lab":
        d.rectangle([x, y, x + w, y + h], fill=(230, 238, 240))
        for i, (vx, vy, vr) in enumerate([(0.24, 0.36, 15), (0.5, 0.62, 19), (0.78, 0.3, 12)]):
            px, py = x + w * vx, y + h * vy
            for a in range(0, 360, 40):
                d.line([px, py, px + (vr + 7) * math.cos(math.radians(a)),
                        py + (vr + 7) * math.sin(math.radians(a))], fill=PURPLE, width=2)
                d.ellipse([px + (vr + 7) * math.cos(math.radians(a)) - 3,
                           py + (vr + 7) * math.sin(math.radians(a)) - 3,
                           px + (vr + 7) * math.cos(math.radians(a)) + 3,
                           py + (vr + 7) * math.sin(math.radians(a)) + 3], fill=PURPLE)
            d.ellipse([px - vr, py - vr, px + vr, py + vr], fill=(196, 168, 220),
                      outline=PURPLE, width=2)
        d.rectangle([x + w - 30, y + h - 26, x + w - 22, y + h - 6], fill=TEAL)
        d.rectangle([x + w - 36, y + h - 20, x + w - 16, y + h - 12], fill=TEAL)

STATUS_COLOR = {"CONFIRMED": GREEN, "OFFICIAL": NAVY, "REPORTED": AMBER, "CLAIM": RED}

def card(x, y, w, h, n, region, headline, big, why, source, status, kind, accent, hero=False):
    d.rounded_rectangle([x, y, x + w, y + h], 6, fill=CARD, outline=RULE, width=1)
    d.rectangle([x, y, x + w, y + 5], fill=accent)
    pad = 11 if hero else 9
    # number badge + region + date chip
    d.ellipse([x + pad, y + 10, x + pad + 19, y + 29], fill=accent)
    put(x + pad + 9.5, y + 12.5, str(n), font(SANS_B, 11), (255, 255, 255), "ma")
    rf = font(SANS_B, 10.5 if hero else 8.1)
    put(x + pad + 24, y + 13, fit(region, rf, w - pad * 2 - 72), rf, accent)
    chip = "4 DEC"
    cw = text_w(chip, font(SANS_B, 9)) + 12
    d.rounded_rectangle([x + w - pad - cw, y + 11, x + w - pad, y + 28], 4, fill=DARK)
    put(x + w - pad - cw / 2, y + 13.5, chip, font(SANS_B, 9), (255, 255, 255), "ma")
    scene_h = 68 if hero else 40
    scene(kind, x + pad, y + 34, w - pad * 2, scene_h, accent)
    yy = y + 34 + scene_h + 7
    hf = font(SERIF_B, 20 if hero else 13.8)
    for ln in wrap(headline, hf, w - pad * 2, 2):
        put(x + pad, yy, ln, hf)
        yy += 23 if hero else 16
    yy += 1
    bf = font(SANS_B, 21 if hero else 16.5)
    put(x + pad, yy, big, bf, accent)
    yy += 26 if hero else 20
    wf = font(SANS, 10 if hero else 8.8)
    for ln in wrap(why, wf, w - pad * 2, 3 if hero else 2):
        put(x + pad, yy, ln, wf, (48, 48, 48))
        yy += 13 if hero else 11.5
    # footer: source + status pill
    fy = y + h - 21
    d.line([x + pad, fy - 4, x + w - pad, fy - 4], fill=RULE, width=1)
    sf = font(SANS, 8.6 if hero else 7.8)
    sw = text_w(status, font(SANS_B, 8)) + 12
    put(x + pad, fy, fit(source, sf, w - pad * 2 - sw - 6), sf, MUTED)
    d.rounded_rectangle([x + w - pad - sw, fy - 1, x + w - pad, fy + 14], 4,
                        fill=STATUS_COLOR[status])
    put(x + w - pad - sw / 2, fy + 1.5, status, font(SANS_B, 8), (255, 255, 255), "ma")

# ---------------------------------------------------------------- masthead
d.rectangle([20, 12, 1004, 16], fill=INK)
put(20, 20, "THE WORLD IN ONE PAGE", font(SANS_B, 11), RED)
put(1004, 20, "13 CARDS + 16 BRIEFS · SOURCE ON EVERY ITEM", font(SANS_B, 10), MUTED, "ra")
put(20, 36, "Friday 4 December 2026", font(SERIF_B, 37))
put(1004, 42, "Kyiv mourns · Hormuz mine claim ·", font(SERIF, 13.5), INK, "ra")
put(1004, 60, "Kim home at dawn", font(SERIF, 13.5), INK, "ra")
d.rectangle([20, 82, 1004, 85], fill=INK)

# numbers strip
d.rounded_rectangle([20, 90, 1004, 116], 4, fill=DARK)
stats = [("14", "KYIV DEAD"), ("3", "TANKERS CLAIMED"), ("−6,000", "U.S. JOBS"),
         ("+50bp", "RBI HIKE"), ("$50,001", "BITCOIN LOW"), ("19m", "SUDAN HUNGRY"),
         ("62", "PAPUA DEAD")]
sx = 32
for i, (num, lab) in enumerate(stats):
    put(sx, 95, num, font(SANS_B, 14), (255, 213, 110))
    put(sx + text_w(num, font(SANS_B, 14)) + 5, 99, lab, font(SANS_B, 8.5), (240, 238, 230))
    sx += [118, 168, 122, 112, 142, 132, 110][i]

# ---------------------------------------------------------------- hero trio
heroes = [
    (1, "KYIV, UKRAINE · DAY OF MOURNING", "Kyiv lowers flags, mourns 14",
     "14 dead · 88+ hurt",
     "Mourning held Friday for the 2–3 Dec strikes; toll is from those attacks. "
     "Odesa hit again Friday: 5 injured.",
     "Kyiv officials / UN · Fri 4 Dec", "OFFICIAL", "kyiv", NAVY),
    (2, "STRAIT OF HORMUZ · IRAN CLAIM", "Iran: 3 tankers mined overnight",
     "3 hit · 2 turned back",
     "IRGC says mines exploded overnight; two turned back. "
     "Unverified — no UKMTO warning early Friday.",
     "IRGC via Reuters/AP · Fri 4 Dec", "CLAIM", "hormuz", RED),
    (3, "PYONGYANG · KIM JONG UN RETURNS", "Kim home at dawn from Beijing",
     "Dawn · armoured train",
     "State visit to Beijing ends as Kim Jong Un's armoured train "
     "rolls into Pyongyang at first light Friday.",
     "State media reports · Fri 4 Dec", "REPORTED", "kim", GREEN),
]
for i, c in enumerate(heroes):
    card(20 + i * 331, 122, 322, 238, *c, hero=True)

# ---------------------------------------------------------------- 10 cards
cards = [
    (4, "WASHINGTON · JOBS", "U.S. payrolls turn negative", "−6,000 jobs",
     "Vs +86,000 expected; jobless 4.0%. WHY: hiring stalls.",
     "BLS, Fri 08:30 ET", "OFFICIAL", "payrolls", NAVY),
    (5, "MUMBAI · RATES", "RBI stuns with +50bp hike", "6.00%",
     "Surprise Friday rise. WHY: borrowing costs jump.",
     "Reserve Bank of India · Fri", "OFFICIAL", "rbi", ORANGE),
    (6, "MARKETS · CRYPTO", "Bitcoin at 28-month low", "$50,001",
     "Intraday low Friday, ~60% below peak. WHY: sell-off deepens.",
     "Reuters / CoinDesk · Fri", "REPORTED", "btc", ORANGE),
    (7, "GAZA · HOSPITALS", "Fuel for days, not weeks", "26 facilities",
     "4 referral hospitals risk empty tanks in 7 days.",
     "UN / WHO briefing · Fri", "OFFICIAL", "hospital", TEAL),
    (8, "SUDAN · HUNGER", "19 million face acute hunger", "19m people",
     "Drone strike on Nyala aid guesthouse condemned Friday.",
     "UN chief Guterres · Fri", "OFFICIAL", "wheat", BROWN),
    (9, "CARACAS · RETURN", "González home from exile", "27 months",
     "Recognised 2024 winner lands to Machado, supporters.",
     "NPR / AP · Fri 4 Dec", "REPORTED", "plane", GREEN),
    (10, "FINLAND · NATO", "Russia builds up near Finland", "5 sites",
     "Satellite: military town, housing, Arctic grounds.",
     "Reuters imagery · Fri", "REPORTED", "finland", PURPLE),
    (11, "PAPUA · UPDATE", "Papua toll: 62 dead Friday", "11,000 displaced",
     "Police Friday update; 69 injured in Wamena area.",
     "Indonesian police · Fri", "OFFICIAL", "papua", TEAL),
    (12, "ISRAEL · POLITICS", "Eisenkot races Sunday deadline", "Sunday",
     "Bid to replace Netanyahu goes to the wire Friday.",
     "Israeli reports · Fri 4 Dec", "REPORTED", "clock", RED),
    (13, "GAZA · DISEASE", "570 suspected meningitis cases", "70% infants",
     "UN/WHO warn Friday. WHY: babies most at risk.",
     "UN / WHO briefing · Fri", "OFFICIAL", "lab", PURPLE),
]
for i, c in enumerate(cards):
    row, col = divmod(i, 5)
    card(20 + col * 198.25, 366 + row * 192, 191, 186, *c)

# ---------------------------------------------------------------- briefs
by = 750
d.rectangle([20, by, 1004, by + 20], fill=INK)
put(28, by + 3, "BRIEFS — 16 MORE FRIDAY ITEMS, ALL REPORTED 4 DEC", font(SANS_B, 11),
    (255, 255, 255))
put(996, by + 4, "WHY + SOURCE ON EACH", font(SANS_B, 9), (255, 213, 110), "ra")
briefs = [
    ("WASHINGTON · LABOUR", "178,000 leave labour force",
     "WHY: 4.0% jobless flatters · BLS · OFFICIAL · 4 Dec", NAVY),
    ("WASHINGTON · SECTORS", "Health +17,000; transport sheds most",
     "WHY: lone bright spot · BLS · OFFICIAL · 4 Dec", NAVY),
    ("MARKETS · SECURITY", "NSA post-quantum warning cited",
     "WHY: crypto fear grows · Reuters · REPORTED · 4 Dec", ORANGE),
    ("GAZA · CARE", "Surgery and oxygen halved",
     "WHY: fuel rationing bites · UN/WHO · OFFICIAL · 4 Dec", TEAL),
    ("SUDAN · AID", "Nyala drone strike; staff unharmed",
     "“Not a legitimate target” · UN · OFFICIAL · 4 Dec", BROWN),
    ("CARACAS · POWER", "Delcy Rodríguez stays acting president",
     "WHY: election date pressed · AP · REPORTED · 4 Dec", GREEN),
    ("CARACAS · HOMECOMING", "Machado greets González on landing",
     "WHY: opposition reunites · AP · REPORTED · 4 Dec", GREEN),
    ("FINLAND · SATELLITE", "Forest cleared at Novaya Vilga",
     "WHY: more troops possible · Reuters · 4 Dec", PURPLE),
    ("PAPUA · TOLL", "39 of 62 dead were in Wamena; 69 hurt",
     "WHY: Friday police breakdown · Police · OFFICIAL · 4 Dec", TEAL),
    ("PAPUA · RIGHTS", "Amnesty seeks independent inquiry",
     "WHY: accountability · Amnesty · REPORTED · 4 Dec", TEAL),
    ("HORMUZ · SHIPPING", "No UKMTO warning; ships unnamed",
     "WHY: mine claim unverified · UKMTO · CONFIRMED · 4 Dec", RED),
    ("ODESA · FRIDAY STRIKE", "Odesa hit again Friday: 5 injured",
     "WHY: attacks continue · Officials · OFFICIAL · 4 Dec", NAVY),
    ("KYIV · SCALE", "Among Kyiv's most intense since 2022",
     "WHY: mourning context · UN · OFFICIAL · 4 Dec", NAVY),
    ("CARACAS · EXILE", "27 months in Spain come to an end",
     "WHY: exile closes Friday · AP · REPORTED · 4 Dec", GREEN),
    ("MUMBAI · BORROWING", "RBI at 6.00%: loans reprice Friday",
     "WHY: +50bp shock lands · RBI · OFFICIAL · 4 Dec", ORANGE),
    ("PYONGYANG · TRAIN", "Armoured train arrives at first light",
     "WHY: visit closes · State media · REPORTED · 4 Dec", GREEN),
]
gy = by + 24
for i, (reg, head, sub, col) in enumerate(briefs):
    row, col_i = divmod(i, 4)
    x = 20 + col_i * 247
    y = gy + row * 39
    d.rounded_rectangle([x, y, x + 243, y + 36], 4, fill=CARD, outline=RULE, width=1)
    d.rectangle([x, y, x + 4, y + 36], fill=col)
    put(x + 9, y + 3, f"B{i + 1} · {reg}", font(SANS_B, 7.8), col)
    put(x + 9, y + 13, fit(head, font(SANS_B, 10.3), 228), font(SANS_B, 10.3))
    put(x + 9, y + 25, fit(sub, font(SANS, 7.9), 228), font(SANS, 7.9), MUTED)

# ---------------------------------------------------------------- footer
fy = 938
# timeline
d.rounded_rectangle([20, fy, 428, fy + 68], 5, fill=CARD, outline=RULE, width=1)
put(30, fy + 5, "FRIDAY TIMELINE (UTC ANCHOR: BLS 13:30 UTC)", font(SANS_B, 9), RED)
steps = [("DAWN", "Kim train\nPyongyang"), ("MORNING", "Kyiv mourning\nUKMTO silent"),
         ("13:30 UTC", "U.S. payrolls\n−6,000"), ("AFTERNOON", "RBI +50bp\nGonzález lands"),
         ("EVENING", "Hormuz claim\nstill unverified")]
d.line([44, fy + 32, 404, fy + 32], fill=RULE, width=2)
for i, (t, lab) in enumerate(steps):
    px = 52 + i * 84
    d.ellipse([px - 5, fy + 27, px + 5, fy + 37], fill=RED)
    put(px, fy + 17, t, font(SANS_B, 7.8), INK, "ma")
    for j, ln in enumerate(lab.split("\n")):
        put(px, fy + 39 + j * 10, ln, font(SANS, 7.8), MUTED, "ma")
# map pins 1-13
mx0, mw = 436, 252
d.rounded_rectangle([mx0, fy, mx0 + mw, fy + 68], 5, fill=(228, 236, 238),
                    outline=RULE, width=1)
put(mx0 + 8, fy + 4, "MAP · PINS 1–13", font(SANS_B, 9), NAVY)
# crude continents
for poly in [[(0.04, 0.34), (0.2, 0.26), (0.26, 0.48), (0.18, 0.62), (0.1, 0.56)],
             [(0.22, 0.62), (0.3, 0.62), (0.28, 0.9), (0.23, 0.82)],
             [(0.44, 0.3), (0.56, 0.26), (0.58, 0.46), (0.5, 0.52), (0.45, 0.44)],
             [(0.47, 0.52), (0.58, 0.5), (0.6, 0.78), (0.52, 0.88), (0.48, 0.68)],
             [(0.58, 0.28), (0.86, 0.24), (0.9, 0.44), (0.76, 0.56), (0.62, 0.5)],
             [(0.82, 0.66), (0.94, 0.64), (0.95, 0.8), (0.85, 0.82)]]:
    d.polygon([(mx0 + px * mw, fy + 14 + py * 42) for px, py in poly], fill=(148, 178, 150))
pins = {1: (0.525, 0.3), 2: (0.65, 0.48), 3: (0.845, 0.4), 4: (0.17, 0.4),
        5: (0.705, 0.56), 6: (0.36, 0.44), 7: (0.555, 0.48), 8: (0.5, 0.68),
        9: (0.255, 0.6), 10: (0.555, 0.18), 11: (0.9, 0.72), 12: (0.59, 0.39),
        13: (0.605, 0.6)}
for n, (px, py) in pins.items():
    X, Y = mx0 + px * mw, fy + 14 + py * 42
    d.ellipse([X - 7, Y - 7, X + 7, Y + 7], fill=RED, outline=(255, 255, 255), width=1)
    put(X, Y - 5, str(n), font(SANS_B, 8), (255, 255, 255), "ma")
# date check
dx0 = 696
d.rounded_rectangle([dx0, fy, 1004, fy + 68], 5, fill=DARK)
put(dx0 + 10, fy + 5, "✓ DATE CHECK — ALL 29 ITEMS REPORTED FRI 4 DEC",
    font(SANS_B, 9.5), (140, 230, 160))
for j, ln in enumerate([
        "Kyiv toll labelled: mourning Fri, deaths from 2–3 Dec strikes.",
        "EXCLUDED: Sarov blast (Thu eve) · Canada climate (3 Dec) ·",
        "Bitcoin ETF outflows (3 Dec). No multi-day lead, no stale footer."]):
    put(dx0 + 10, fy + 21 + j * 12, ln, font(SANS, 8.6), (242, 240, 234))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
