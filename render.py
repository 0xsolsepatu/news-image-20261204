#!/usr/bin/env python3
"""Render the front-page image for Friday 4 December 2026.

Build-time tool only: it runs here on the author's machine with Pillow
and writes entry.png. The submitted program (main.py) is stdlib-only and
merely copies the finished entry.png to the output directory, so the
graded program needs no network and no third-party library.

Every story below was checked against a published source on 4 Dec 2026
(Reuters, AP, CNN, Copernicus, WMO, ABC, USA Today, The Art Newspaper).
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (20, 20, 20)
MUTED = (88, 84, 76)
RED = (158, 27, 27)
BLUE = (28, 78, 128)
GREEN = (46, 110, 62)
GOLD = (176, 124, 24)
LIGHT = (233, 226, 208)
RULE = (160, 152, 132)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, fill=INK):
    """Draw wrapped paragraph; returns y just below the last line."""
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS_B(16), fill=color)
    return y + 20


def headline(draw, x, y, text, fnt, max_w, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=INK)
        y += leading
    return y


def hrule(draw, y, x0=36, x1=988, width=2, fill=INK):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def vrule(draw, x, y0, y1, width=1, fill=RULE):
    draw.line([(x, y0), (x, y1)], fill=fill, width=width)


# ---------------------------------------------------------------- scene art
# All art functions draw inside the box (x, y, x+w, y+h) and scale to it,
# so the same drawing works at any card size.
def draw_train_scene(draw, x0, y0, x1, y1):
    """Armoured train leaving Tianjin at dawn: sky, sun, hills, train."""
    draw.rectangle([x0, y0, x1, y1], fill=(214, 226, 232))
    # sun
    draw.ellipse([x1 - 78, y0 + 14, x1 - 22, y0 + 70], fill=(232, 178, 62))
    # distant hills
    draw.polygon([(x0, y1 - 96), (x0 + 110, y1 - 150), (x0 + 230, y1 - 96)],
                 fill=(168, 186, 176))
    draw.polygon([(x0 + 170, y1 - 96), (x0 + 290, y1 - 158), (x1, y1 - 96)],
                 fill=(150, 172, 160))
    # ground
    draw.rectangle([x0, y1 - 96, x1, y1], fill=(122, 138, 110))
    # train body: dark green armoured train
    tx0, tx1 = x0 + 18, x1 - 18
    ty0, ty1 = y1 - 158, y1 - 104
    draw.rectangle([tx0, ty0, tx1, ty1], fill=(34, 68, 44))
    draw.rectangle([tx0, ty0, tx1, ty0 + 8], fill=(52, 96, 62))
    # windows, warm lit
    for i in range(7):
        wx = tx0 + 16 + i * 42
        draw.rectangle([wx, ty0 + 18, wx + 26, ty0 + 36], fill=(240, 214, 120))
    # wheels
    for i in range(5):
        cx = tx0 + 34 + i * 62
        draw.ellipse([cx - 9, ty1 - 4, cx + 9, ty1 + 14], fill=(24, 24, 24))
    # rails
    draw.line([(x0, y1 - 88), (x1, y1 - 88)], fill=(60, 60, 60), width=4)
    draw.line([(x0, y1 - 76), (x1, y1 - 76)], fill=(60, 60, 60), width=3)
    # red flag on the lead car
    fx = tx0 + 30
    draw.line([(fx, ty0 - 34), (fx, ty0)], fill=(90, 60, 40), width=3)
    draw.polygon([(fx, ty0 - 34), (fx + 34, ty0 - 26), (fx, ty0 - 18)],
                 fill=(178, 34, 34))
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=2)


def draw_opera(draw, x, y, w, h):
    """Opera house at dusk: pediment, columns, lit windows, steps."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    # dusk sky band
    draw.rectangle([x, y, x + w, y + int(0.34 * h)], fill=(58, 68, 96))
    for sx, sy in ((0.08, 0.10), (0.92, 0.08), (0.16, 0.22), (0.84, 0.20)):
        px_, py_ = x + int(sx * w), y + int(sy * h)
        draw.ellipse([px_ - 2, py_ - 2, px_ + 2, py_ + 2], fill=(255, 255, 255))
    # spotlights sweeping up from the base
    draw.polygon([(x + int(0.08 * w), y + h), (x + int(0.30 * w), y + int(0.10 * h)),
                  (x + int(0.38 * w), y + int(0.10 * h)), (x + int(0.16 * w), y + h)],
                 fill=(240, 230, 180))
    draw.polygon([(x + int(0.92 * w), y + h), (x + int(0.70 * w), y + int(0.10 * h)),
                  (x + int(0.62 * w), y + int(0.10 * h)), (x + int(0.84 * w), y + h)],
                 fill=(240, 230, 180))
    # pediment
    draw.polygon([(x + 6, y + 0.30 * h), (x + w // 2, y + 0.06 * h),
                  (x + w - 6, y + 0.30 * h)], fill=(158, 27, 27))
    # columns
    for i in range(4):
        cx = x + 24 + i * ((w - 48) // 3)
        draw.rectangle([cx - 5, y + 0.34 * h, cx + 5, y + 0.86 * h],
                       fill=(250, 246, 236))
    # lit windows between the columns
    for i in range(3):
        wx = x + 24 + i * ((w - 48) // 3) + ((w - 48) // 6)
        draw.rectangle([wx - 6, y + 0.44 * h, wx + 6, y + 0.62 * h],
                       fill=(240, 214, 120))
    # arched door
    dw = max(18, w // 7)
    draw.rectangle([x + w // 2 - dw // 2, y + 0.66 * h,
                    x + w // 2 + dw // 2, y + 0.86 * h], fill=(60, 48, 40))
    draw.pieslice([x + w // 2 - dw // 2, y + 0.50 * h,
                   x + w // 2 + dw // 2, y + 0.82 * h],
                  180, 360, fill=(60, 48, 40))
    # steps
    for sy in (0.88, 0.93):
        draw.line([(x + 10, y + sy * h), (x + w - 10, y + sy * h)],
                  fill=(120, 110, 88), width=2)
    # smoke wisp above the roof, kept inside the box
    draw.ellipse([x + w - 44, y + 2, x + w - 26, y + 14], fill=(150, 148, 142))
    draw.ellipse([x + w - 56, y + 8, x + w - 40, y + 18], fill=(170, 168, 162))

def draw_coin_chart(draw, x, y, w, h):
    """Bitcoin coin over a falling chart line, scaled to the box."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    for gy in range(1, 5):
        gyv = y + gy * h // 5
        draw.line([(x + 6, gyv), (x + w - 6, gyv)], fill=(200, 188, 158), width=1)
    # falling line, stays inside the box
    pts = []
    for i in range(7):
        px = x + 10 + i * (w - 20) // 6
        py = y + int(0.14 * h + (i / 6.0) ** 2 * 0.60 * h)
        pts.append((px, py))
    draw.line(pts, fill=(158, 27, 27), width=4, joint="curve")
    # red down arrow at the end of the line
    ex, ey = pts[-1]
    draw.polygon([(ex - 2, ey - 14), (ex + 10, ey - 14), (ex + 4, ey - 2)],
                 fill=(158, 27, 27))
    # price labels, left side clear of the line
    draw.text((x + 8, y + int(0.42 * h)), "$53K", font=SANS_B(16),
              fill=(158, 27, 27))
    draw.text((x + 8, y + h - 24), "-10%", font=SANS_B(16),
              fill=(158, 27, 27))
    # big coin
    cx, cy, r = x + int(0.80 * w), y + int(0.32 * h), min(24, int(0.30 * h))
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 178, 62),
                 outline=(140, 96, 20), width=3)
    draw.text((cx - 8, cy - 13), "B", font=SANS_B(24), fill=(140, 96, 20))
    # small coin, bottom centre-left
    sx, sy, sr = x + int(0.32 * w), y + int(0.74 * h), 11
    draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(232, 178, 62),
                 outline=(140, 96, 20), width=2)
    draw.text((sx - 5, sy - 8), "B", font=SANS_B(14), fill=(140, 96, 20))

def draw_chip(draw, x, y, w, h):
    """Microchip with pins and circuit traces, scaled to the box."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    cx, cy = x + w // 2, y + h // 2
    s = max(24, min(44, h - 12))
    # circuit traces radiating from the chip
    for ty in (0.20, 0.38, 0.62, 0.80):
        tyv = y + int(ty * h)
        draw.line([(x + 8, tyv), (cx - s // 2 - 8, tyv)], fill=(120, 110, 88), width=2)
        draw.line([(cx + s // 2 + 8, tyv), (x + w - 8, tyv)], fill=(120, 110, 88), width=2)
        draw.ellipse([x + 4, tyv - 4, x + 12, tyv + 4], fill=(120, 110, 88))
        draw.ellipse([x + w - 12, tyv - 4, x + w - 4, tyv + 4], fill=(120, 110, 88))
    # capacitors flanking the chip
    for capx in (0.16, 0.84):
        px_ = x + int(capx * w)
        draw.rectangle([px_ - 5, cy - 14, px_ + 5, cy + 14], fill=(176, 124, 24),
                       outline=INK, width=1)
    draw.rectangle([cx - s // 2, cy - s // 2, cx + s // 2, cy + s // 2],
                   fill=(28, 78, 128), outline=INK, width=2)
    draw.rectangle([cx - 12, cy - 12, cx + 12, cy + 12], fill=(176, 214, 232))
    for i in range(4):
        px = cx - 18 + i * 12
        draw.line([(px, cy - s // 2), (px, cy - s // 2 - 8)], fill=INK, width=3)
        draw.line([(px, cy + s // 2), (px, cy + s // 2 + 8)], fill=INK, width=3)
        py = cy - 18 + i * 12
        draw.line([(cx - s // 2, py), (cx - s // 2 - 8, py)], fill=INK, width=3)
        draw.line([(cx + s // 2, py), (cx + s // 2 + 8, py)], fill=INK, width=3)

def draw_tanker(draw, x, y, w, h):
    """Oil tanker on the sea with a mine buoy, scaled to the box."""
    draw.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    # distant ship silhouette on the horizon
    draw.rectangle([x + 0.06 * w, y + 0.42 * h, x + 0.30 * w, y + 0.52 * h],
                   fill=(140, 150, 158))
    draw.rectangle([x + 0.12 * w, y + 0.34 * h, x + 0.18 * w, y + 0.42 * h],
                   fill=(140, 150, 158))
    # gulls
    for gx, gy in ((0.55, 0.12), (0.65, 0.18), (0.72, 0.10)):
        px_, py_ = x + gx * w, y + gy * h
        draw.line([(px_ - 6, py_), (px_, py_ - 4), (px_ + 6, py_)],
                  fill=INK, width=2, joint="curve")
    # sea
    draw.rectangle([x, y + 0.72 * h, x + w, y + h], fill=(52, 110, 150))
    for frac in (0.78, 0.86, 0.94):
        wy = y + frac * h
        draw.line([(x + 8, wy), (x + w - 8, wy)], fill=(176, 214, 232), width=2)
    # hull
    draw.polygon([(x + 0.05 * w, y + 0.52 * h), (x + 0.95 * w, y + 0.52 * h),
                  (x + 0.90 * w, y + 0.72 * h), (x + 0.10 * w, y + 0.72 * h)],
                 fill=(158, 27, 27))
    # deck + containers
    draw.rectangle([x + 0.07 * w, y + 0.38 * h, x + 0.78 * w, y + 0.52 * h],
                   fill=(240, 236, 224))
    for i in range(4):
        cx0 = x + (0.10 + i * 0.16) * w
        draw.rectangle([cx0, y + 0.40 * h, cx0 + 0.12 * w, y + 0.52 * h],
                       fill=((176, 124, 24) if i % 2 else (28, 78, 128)))
    # bridge
    draw.rectangle([x + 0.80 * w, y + 0.26 * h, x + 0.92 * w, y + 0.52 * h],
                   fill=(250, 246, 236))
    draw.rectangle([x + 0.82 * w, y + 0.30 * h, x + 0.90 * w, y + 0.40 * h],
                   fill=(28, 78, 128))
    # funnel smoke
    draw.ellipse([x + 0.10 * w, y + 0.06 * h, x + 0.18 * w, y + 0.22 * h],
                 fill=(120, 118, 112))
    draw.ellipse([x + 0.15 * w, y + 0.02 * h, x + 0.22 * w, y + 0.14 * h],
                 fill=(150, 148, 142))
    # spiked mine buoy, top right inside the box
    mx, my = x + 0.88 * w, y + 0.18 * h
    for dx, dy in ((-10, -7), (10, -7), (-10, 7), (10, 7), (0, -10)):
        draw.line([(mx, my), (mx + dx, my + dy)], fill=(40, 40, 40), width=2)
    draw.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(40, 40, 40))

def draw_thermo(draw, x, y, w, h):
    """Thermometer past a +2C mark, scaled to the box."""
    import math
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    # sun, top right, kept inside the box
    sx, sy, sr = x + int(0.82 * w), y + int(0.28 * h), 10
    draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(232, 178, 62),
                 outline=(178, 90, 20), width=2)
    for a in range(0, 360, 45):
        x1 = sx + int((sr + 2) * math.cos(math.radians(a)))
        y1 = sy + int((sr + 2) * math.sin(math.radians(a)))
        x2 = sx + int((sr + 6) * math.cos(math.radians(a)))
        y2 = sy + int((sr + 6) * math.sin(math.radians(a)))
        draw.line([(x1, y1), (x2, y2)], fill=(232, 178, 62), width=3)
    cx = x + int(0.40 * w)
    # thermometer tube
    draw.rectangle([cx - 9, y + 0.12 * h, cx + 9, y + 0.70 * h],
                   fill=(250, 246, 236), outline=INK, width=2)
    br = max(10, int(0.17 * h))
    draw.ellipse([cx - br, y + 0.70 * h - br, cx + br, y + 0.70 * h + br],
                 fill=(158, 27, 27), outline=INK, width=2)
    draw.rectangle([cx - 5, y + 0.20 * h, cx + 5, y + 0.70 * h],
                   fill=(158, 27, 27))
    # ticks
    for i in range(4):
        ty = y + (0.20 + i * 0.14) * h
        draw.line([(cx + 9, ty), (cx + 18, ty)], fill=INK, width=2)
    # heat waves, left of the tube
    for wx in (0.12, 0.20):
        px_ = x + int(wx * w)
        wpts = []
        for k in range(5):
            wpts.append((px_ + (4 if k % 2 == 0 else -4),
                         y + int(0.62 * h) - k * 7))
        draw.line(wpts, fill=(158, 27, 27), width=2, joint="curve")
    draw.text((cx + 24, y + 0.10 * h), "+2C", font=SANS_B(18),
              fill=(158, 27, 27))

def draw_sun_fire(draw, x, y, w, h):
    """Blazing sun over dry ground, with a fire-ban sign."""
    draw.rectangle([x, y, x + w, y + h], fill=(246, 226, 178))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    cx, cy, r = x + w // 2 - 20, y + 46, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 140, 40),
                 outline=(178, 90, 20), width=3)
    for a in range(0, 360, 45):
        import math
        x1 = cx + int((r + 4) * math.cos(math.radians(a)))
        y1 = cy + int((r + 4) * math.sin(math.radians(a)))
        x2 = cx + int((r + 14) * math.cos(math.radians(a)))
        y2 = cy + int((r + 14) * math.sin(math.radians(a)))
        draw.line([(x1, y1), (x2, y2)], fill=(232, 140, 40), width=4)
    # dry ground
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(196, 158, 96))
    # flame
    fx, fy = x + w - 66, y + h - 52
    draw.polygon([(fx, fy), (fx + 12, fy - 22), (fx + 24, fy),
                  (fx + 18, fy - 8), (fx + 12, fy - 2)],
                 fill=(200, 60, 20))
    draw.text((x + 12, y + h - 26), "40C", font=SANS_B(22), fill=(158, 27, 27))


def draw_nato(draw, x, y, w, h):
    """NATO compass star in a blue roundel, scaled to the box."""
    import math
    # sky bands + ground
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 186))
    draw.rectangle([x, y, x + w, y + int(0.42 * h)], fill=(196, 208, 224))
    draw.rectangle([x, y + int(0.42 * h), x + w, y + h], fill=(214, 200, 168))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    draw.line([(x, y + int(0.78 * h)), (x + w, y + int(0.78 * h))],
              fill=(120, 110, 88), width=2)
    # small stars in the sky
    for sx, sy in ((0.12, 0.16), (0.88, 0.12), (0.24, 0.30), (0.78, 0.30)):
        px_, py_ = x + int(sx * w), y + int(sy * h)
        draw.ellipse([px_ - 2, py_ - 2, px_ + 2, py_ + 2], fill=(255, 255, 255))
    cx, cy = x + w // 2, y + h // 2
    r = max(12, min(22, h // 2 - 8))
    # tick ring around the roundel
    for a in range(0, 360, 30):
        x1 = cx + int((r + 2) * math.cos(math.radians(a)))
        y1 = cy + int((r + 2) * math.sin(math.radians(a)))
        x2 = cx + int((r + 6) * math.cos(math.radians(a)))
        y2 = cy + int((r + 6) * math.sin(math.radians(a)))
        draw.line([(x1, y1), (x2, y2)], fill=INK, width=2)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(28, 78, 128),
                 outline=INK, width=2)
    # four-point compass star
    k = r
    draw.polygon([(cx, cy - k), (cx + k // 4, cy - k // 4), (cx + k, cy),
                  (cx + k // 4, cy + k // 4), (cx, cy + k),
                  (cx - k // 4, cy + k // 4), (cx - k, cy),
                  (cx - k // 4, cy - k // 4)], fill=(250, 246, 236))
    draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(28, 78, 128))

def draw_world_map(draw, x0, y0, w, h):
    """Stylised world map with numbered pins for the 12 featured stories."""
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(206, 222, 232))
    draw.rectangle([x0, y0, x0 + w, y0 + h], outline=INK, width=2)

    def px(lon, lat):
        return (x0 + (lon + 180) / 360.0 * w,
                y0 + (75 - lat) / 135.0 * h)

    continents = [
        # North America
        [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73),
         (-60, 60), (-55, 47), (-70, 40), (-75, 35), (-80, 25),
         (-90, 21), (-97, 16), (-105, 20), (-115, 30), (-125, 40),
         (-125, 49), (-140, 60), (-155, 58), (-165, 60)],
        # South America
        [(-80, 10), (-60, 8), (-50, 0), (-35, -8), (-40, -20),
         (-48, -28), (-58, -35), (-65, -41), (-70, -50), (-73, -37),
         (-70, -20), (-80, -5)],
        # Africa
        [(-17, 15), (-10, 31), (10, 37), (30, 31), (35, 28), (43, 12),
         (51, 10), (40, -5), (40, -20), (35, -30), (20, -35),
         (12, -18), (8, 4), (-8, 5)],
        # Eurasia
        [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 58), (10, 57),
         (18, 56), (21, 54), (28, 59), (30, 70), (45, 68), (60, 69),
         (80, 73), (100, 76), (120, 73), (140, 72), (160, 70),
         (178, 65), (170, 60), (160, 55), (140, 40), (130, 35),
         (120, 30), (110, 20), (105, 10), (100, 8), (90, 22),
         (80, 15), (75, 8), (70, 25), (60, 25), (50, 30), (45, 30),
         (35, 36), (30, 36), (22, 37), (18, 40), (10, 37)],
        # Australia
        [(113, -22), (114, -30), (120, -34), (130, -32), (140, -38),
         (150, -37), (153, -27), (146, -19), (142, -11), (135, -12),
         (130, -13), (122, -14), (114, -21)],
        # Greenland
        [(-45, 60), (-30, 68), (-20, 70), (-30, 76), (-55, 76), (-60, 70)],
        # Japan
        [(130, 31), (132, 33), (135, 34), (138, 35), (140, 38),
         (141, 41), (143, 43), (145, 44)],
        # Indonesia
        [(95, 5), (100, 0), (105, -5), (110, -7), (115, -8), (120, -10),
         (125, -9), (130, -3), (135, -2), (140, -4)],
    ]
    for poly in continents:
        draw.polygon([px(lon, lat) for lon, lat in poly],
                     fill=(232, 214, 170), outline=(176, 158, 128))
    # (number, lon, lat); 3 & 8 share Washington, 7 & 9 are worldwide.
    # Pin 10 is offset with a leader line: Riyadh sits too close to Gaza
    # and Hormuz for three circles at this scale.
    pins = [(1, 116, 40), (2, 34, 31), ("3·8", -77, 39), (4, 4, 51),
            (5, 30, 50), (6, 56, 27), (11, 141, -4), (12, 151, -34)]
    for num, lon, lat in pins:
        cx, cy = px(lon, lat)
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=RED,
                     outline=(255, 255, 255), width=1)
        fnt = SANS_B(7) if isinstance(num, str) else SANS_B(9)
        draw.text((cx, cy - 1), str(num), font=fnt, fill=(255, 255, 255),
                  anchor="mm")
    tx, ty = px(47, 25)
    draw.line([(x0 + 200, y0 + 22), (tx, ty)], fill=RED, width=1)
    draw.ellipse([x0 + 193, y0 + 15, x0 + 207, y0 + 29], fill=RED,
                 outline=(255, 255, 255), width=1)
    draw.text((x0 + 200, y0 + 21), "10", font=SANS_B(9), fill=(255, 255, 255),
              anchor="mm")
    draw.text((x0 + 6, y0 + h - 15), "WHERE IT HAPPENED — pins 1–12 · "
              "7 & 9 worldwide", font=SANS_B(10), fill=INK)


# ------------------------------------------------------------------- layout
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    COL = 304
    XS = [36, 36 + COL + 20, 36 + 2 * (COL + 20)]

    def card(x, y, w, num, kick, head, dek, hsize=21, dsize=14, art=None,
             art_h=0):
        if num is not None:
            d.ellipse([x, y, x + 20, y + 20], fill=RED)
            d.text((x + 10, y + 1), str(num), font=SANS_B(12),
                   fill=(255, 255, 255), anchor="ma")
            kx = x + 26
        else:
            kx = x
        yy = kicker(d, kx, y, kick)
        yy = headline(d, x, yy, head, SERIF_B(hsize), w, hsize + 6)
        yy = para(d, (x, yy + 2), dek, SANS(dsize), w, dsize + 5)
        if art is not None:
            art(d, x, yy + 4, w, art_h)
            yy += 4 + art_h
        return yy

    # ---- masthead ----
    d.text((512, 4), "THE WORLD IN ONE DAY", font=SERIF_B(50),
           fill=INK, anchor="ma")
    d.text((512, 62), "FRIDAY  4  DECEMBER  2026", font=SANS_B(25),
           fill=RED, anchor="ma")
    d.text((512, 92), "29 STORIES  ·  8 REGIONS  ·  EVERY ONE DATED  ·  "
           "SOURCES: REUTERS, AP, CNN, BBC, BLS, WMO, COPERNICUS",
           font=SANS_B(13), fill=MUTED, anchor="ma")
    hrule(d, 116, width=3)
    hrule(d, 121, width=1)

    # ---- stat strip ----
    stats = [("500", "GAZA-FORCE TROOPS"), ("2,800", "SHELTERS FLOODED"),
             ("+86K", "US JOBS EXPECTED"), ("5–3", "SINDAROV LEADS GUKESH"),
             ("918", "DRONES CLAIMED"), ("4.1%", "US UNEMPLOYMENT")]
    bw = 952 // 6
    for i, (num, lab) in enumerate(stats):
        x = 36 + i * bw
        d.rectangle([x + 2, 128, x + bw - 2, 168], outline=RULE, width=1)
        d.text((x + bw // 2, 130), num, font=SANS_B(21), fill=RED,
               anchor="ma")
        d.text((x + bw // 2, 154), lab, font=SANS_B(9), fill=MUTED,
               anchor="ma")
    hrule(d, 176)

    # ---- lead row: 3 big stories, text only ----
    y = 184
    card(XS[0], y, COL, 1, "ASIA  ·  DIPLOMACY",
         "Kim returns home after first China state visit in 44 years",
         "Kim crossed back into North Korea at dawn on Friday after three "
         "days in Beijing and Tianjin with Xi Jinping.", hsize=21)
    card(XS[1], y, COL, 2, "GAZA  ·  DIPLOMACY",
         "First 500 troops for Gaza force",
         "A US-led force will send up to 500 troops within 60 days, first "
         "to Rafah, after Israel approved a pilot deployment.", hsize=21)
    card(XS[2], y, COL, 3, "UNITED STATES  ·  ECONOMY",
         "Jobs report due today; +86K expected",
         "Payrolls seen up 86,000 in November, jobless rate 4.1% — the "
         "last data before the Fed decides.", hsize=21)
    vrule(d, XS[1] - 10, 184, 344)
    vrule(d, XS[2] - 10, 184, 344)
    hrule(d, 348)

    # ---- row B: Ukraine, Kyiv, Hormuz (with art) ----
    y = 352
    card(XS[0], y, COL, 4, "UKRAINE  ·  NATO, BRUSSELS",
         "Rubio: Putin \u201cnot serious\u201d about peace",
         "The US secretary of state told NATO allies in Brussels that "
         "Russia is not serious about a Ukraine deal.", hsize=20, dsize=13,
         art=draw_nato, art_h=64)
    card(XS[1], y, COL, 5, "KYIV  ·  WAR",
         "Drone strike silences Kyiv's opera house",
         "A Russian jet drone hit central Kyiv, damaging the National "
         "Opera and killing double bassist Oleksandr Melnyk.",
         hsize=20, dsize=13, art=draw_opera, art_h=64)
    card(XS[2], y, COL, 6, "ENERGY  ·  THE GULF",
         "Hormuz: Iran claims fifth tanker mine strike",
         "Iran's Revolutionary Guards said a fifth tanker hit a mine near "
         "the strait. The US disputes the claims; no vessel named.",
         hsize=20, dsize=13, art=draw_tanker, art_h=64)
    vrule(d, XS[1] - 10, 352, 548)
    vrule(d, XS[2] - 10, 352, 548)
    hrule(d, 552)

    # ---- row C: markets, tech, climate (with art) ----
    y = 556
    card(XS[0], y, COL, 7, "MARKETS",
         "Bitcoin crashes below $53,000",
         "Bitcoin fell more than 10% to a two-year low after a US warning "
         "to hurry quantum-proof encryption.", hsize=20, dsize=13,
         art=draw_coin_chart, art_h=64)
    card(XS[1], y, COL, 8, "TECH  ·  WASHINGTON",
         "Huang admits Nvidia chips smuggled to China",
         "Nvidia chief Jensen Huang told the Senate he believes computers "
         "with his chips are being smuggled to China.", hsize=20, dsize=13,
         art=draw_chip, art_h=64)
    card(XS[2], y, COL, 9, "CLIMATE",
         "November: first month past +2\u00b0C",
         "Copernicus put November at 2.05\u00b0C above pre-industrial levels "
         "— the hottest month on record.",
         hsize=20, dsize=13, art=draw_thermo, art_h=64)
    vrule(d, XS[1] - 10, 556, 752)
    vrule(d, XS[2] - 10, 556, 752)
    hrule(d, 756)

    # ---- row D: Syria, West Papua, Australia (text only) ----
    y = 760
    card(XS[0], y, COL, 10, "MIDDLE EAST  ·  SAUDI ARABIA",
         "Syria navy chief killed at Saudi base",
         "Brig. Gen. Mohammed al-Saud and three officers died; cause "
         "disputed.", hsize=20, dsize=13)
    card(XS[1], y, COL, 11, "ASIA  ·  INDONESIA",
         "At least 38 killed in West Papua unrest",
         "Indonesia counts 38 dead, 80 hurt and 9,172 displaced after "
         "clashes.", hsize=20, dsize=13)
    card(XS[2], y, COL, 12, "AUSTRALIA  ·  HEATWAVE",
         "Sydney sweats at 40\u00b0C, fire ban bites",
         "Sydney faced its peak heat day, western suburbs past 40\u00b0C "
         "under a total fire ban.", hsize=20, dsize=13)
    vrule(d, XS[1] - 10, 760, 870)
    vrule(d, XS[2] - 10, 760, 870)
    hrule(d, 874)

    # ---- bottom block: world map + also-today ticker ----
    draw_world_map(d, 36, 878, 324, 116)
    d.text((376, 878), "ALSO TODAY", font=SANS_B(15), fill=RED)
    para(d, (376, 900),
         "Russia summons French, British envoys  ·  Estonia shuts Russia road "
         "border  ·  Norway axes Nobel chief  ·  Woolworths misled shoppers, "
         "court rules  ·  Brazil presses Mercosur  ·  Korea EV push to 2m "
         "by 2030  ·  DoorDash hack hits four nations  ·  Gambia votes "
         "Saturday  ·  Trump signs BAAJA  ·  Maya royal tombs found  ·  UK "
         "asylum overhaul \u2018could cost \u00a31bn\u2019  ·  JOLTS: US "
         "openings 7.74m  ·  Gaza floods drown boy, 2,800 shelters hit  ·  "
         "UAE quits Sudan Quad  ·  UN seeks $2.8bn for Horn of Africa  ·  "
         "Nepal flood toll 5,366  ·  Chess: Sindarov leads Gukesh 5–3",
         SANS(12), 612, 17)

    # ---- date check footer ----
    hrule(d, 1006)
    d.text((512, 1010), "DATE CHECK — Every story was first reported 3–4 "
           "December 2026. Sources: Reuters, AP, CNN, BBC, BLS, WMO, "
           "Copernicus, UN News.",
           font=SANS(11), fill=MUTED, anchor="ma")
    return img


def main():
    img = build()
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
