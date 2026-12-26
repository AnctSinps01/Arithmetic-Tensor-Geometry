"""在本目录重绘星野度量的矢量底图。书名、篇名等文字由 XeLaTeX 排版。"""

from math import cos, exp, hypot, pi, sin, sqrt, tau
from pathlib import Path
from random import Random

from reportlab.lib.colors import Color
from reportlab.lib.units import mm
from reportlab.pdfgen.canvas import Canvas

ART = Path(__file__).resolve().parent
GOLD = "EFBE72"
LIGHT = "FFE4AC"
BRONZE = "C19558"
NAVY = "0E233E"
WARM = "F8DA91"
SHADOW = "846D52"


def rgb(s):
    if not isinstance(s, str):
        return s
    return tuple((int(s[i:i + 2], 16) / 255 for i in [0, 2, 4]))


def mix(a, b, t):
    t = max(0, min(t, 1))
    return tuple((i * (1 - t) + j * t for i, j in zip(rgb(a), rgb(b))))


def pen(c, f, s, w):
    if f:
        c.setFillColor(Color(*rgb(f)))
    if s:
        c.setStrokeColor(Color(*rgb(s)))
        c.setLineWidth(w)


def path(c, p, fill=None, line=None, w=0.16, close=True):
    pen(c, fill, line, w)
    r = c.beginPath()
    r.moveTo(*p[0])
    for a in p[1:]:
        r.lineTo(*a)
    if close:
        r.close()
    c.drawPath(r, fill=int(bool(fill)), stroke=int(bool(line)))


def stroke(c, p, s, w=0.16):
    path(c, p, None, s, w, False)


def dot(c, p, r, f=None, s=None, w=0.14):
    pen(c, f, s, w)
    c.circle(*p, r, stroke=int(bool(s)), fill=int(bool(f)))


def pol(r, a, x=0, y=0):
    return (x + r * cos(a), y + r * sin(a))


def clip(c, x, y, r):
    c.saveState()
    p = c.beginPath()
    p.circle(x, y, r)
    c.clipPath(p, stroke=0)


def lim(t):
    return min(1, max(t, 0))


def grad(c, x, y, w, h, stops):
    c.saveState()
    p = c.beginPath()
    p.rect(x, y, w, h)
    c.clipPath(p, stroke=0)
    c.linearGradient(x, y, x, y + h, [Color(*rgb(a)) for a in stops], extend=True)
    c.restoreState()


def skyline(x, knots, k):
    x = x + 1.22 * sin(0.43 * x + k) + 1.18 * sin(0.79 * x + k * 3) + 0.55 * sin(1.9 * x - k)
    for (l, b), (r, a) in zip(knots, knots[1:]):
        if x <= r:
            break
    u = lim((x - l) / (r - l))
    u = u * 0.68 + 0.32 * (3 * u * u - 2 * u ** 3)
    return b + u * (a - b) + sin(x * 0.48 - k) * 1.32 + sin(x * 1.02 + k) * 0.6 + sin(x * 2.45 + k * 2) * 0.41 + sin(x * 4.9) * 0.28


def ridge(c, knots, top, end, base, edge, idx):
    """用相同的山脊曲线裁剪渐变、等高线和金色点纹。"""
    R = Random(67 + idx)
    other = [(-194, 86), (-164, 77), (-139, 92), (-106, 69), (-74, 73), (-56, 89), (-45, 83), (-24, 94), (-11, 80)]
    tail = [(x + sin(j + idx) * 8, max(14, y - 90 + knots[0][1] + 12 * cos(j * 2 + idx))) for j, (x, y) in enumerate(other)]
    tail = [(x, y) for x, y in tail if x < knots[0][0] - 3]
    knots = sorted(tail + knots)
    X = [j * 0.38 for j in range(-480, 481)]
    H = [skyline(x, knots, idx) for x in X]
    outline = list(zip(X, H))
    shape = outline + [(184, -10), (-184, -10)]
    path(c, shape, end)
    c.saveState()
    p = c.beginPath()
    p.moveTo(*shape[0])
    for a in shape[1:]:
        p.lineTo(*a)
    p.close()
    c.clipPath(p, stroke=0)
    grad(c, -176, base, 352, max(H) - base, [end, mix(end, top, 0.62), top])
    for j in range(1, 23):
        u = j / 23
        stroke(c, [(x + u * 9 * sin(x * 0.05), base + (h - base) * (1 - u) ** 1.6) for x, h in zip(X, H)], mix(mix(top, end, sqrt(u)), WARM, 0.24 * exp(-u * 7)), 0.1 if j % 4 else 0.21)
    for x, y in outline:
        if R.random() < 0.6:
            dot(c, (x, y - R.expovariate(0.28)), 0.04 + R.random() ** 3 * 0.19, mix(top, WARM, R.random() * 0.72))
    c.restoreState()
    stroke(c, outline, edge, 0.24)


def tri(cx, cy, r, tilt):
    return [pol(r, pi / 2 + tilt + i * tau / 3, cx, cy) for i in range(3)]


def glint(c, x, y, r, col):
    path(c, [pol(r if i % 2 == 0 else 0.22 * r, i * pi / 4, x, y) for i in range(8)], col)


def draw_jacket(c):
    """以封底和封面的接缝为原点，横坐标为 −176 至 176 毫米。"""
    mid = '0A1C36'
    c.scale(mm, mm)
    c.translate(176, 0)
    c.setFillColor(Color(*rgb(mid)))
    c.rect(-176, 0, 352, 246, stroke=0, fill=1)
    c.setLineJoin(1)
    grad(c, -176, 0, 352, 246, ['007578', '133357', mid, '08172B'])
    R = Random(73)
    for i in range(1650):
        x = R.uniform(-176, 176)
        y = R.uniform(42, 246)
        if x > 0 and y > 179 and (19 < x < 157):
            continue
        if -140 < x < -36 and 134 < y < 183:
            continue
        dot(c, (x, y), 0.039 + 0.215 * R.random() ** 4, mix(mid, WARM, R.uniform(0.2, 0.88)))
    for x, y, r in [(13, 139, 1.8), (148, 162, 1.5), (160, 124, 0.9), (46, 157, 0.76), (35, 97, 0.8), (-66, 95, 1.24), (-118, 200, 1.57), (-18, 160, 0.9), (-57, 217, 1.15)]:
        glint(c, x, y, r, WARM)
    x, y = (88, 108)
    for r, w, col in [(69, 0.16, 'A38D5E'), (64, 0.3, 'D0AA65'), (62.8, 0.11, 'CEAE70'), (48, 0.17, 'D1AF69'), (24, 0.13, '987C57')]:
        dot(c, (x, y), r, None, col, w)
    for j in range(180):
        a = tau * j / 180
        stroke(c, [pol(65, a, x, y), pol(68 if j % 15 == 0 else 66.8 if j % 5 == 0 else 65.82, a, x, y)], WARM, 0.175 if j % 5 == 0 else 0.106)
    for j in range(12):
        dot(c, pol(69, tau * j / 12, x, y), 0.6, WARM)
    tilt = 0.145
    P = tri(x, y, 48, tilt)
    for k, (a, b) in enumerate(P):
        for j in range(1, 32):
            an = pi + tilt + tau * k / 3 + (j / 32 - 0.5) * tau / 3
            d = (a - x) * cos(an) + (b - y) * sin(an)
            l = sqrt(d * d + 64 ** 2 - 48 ** 2)
            stroke(c, [pol(-d - l, an, a, b), pol(-d + l, an, a, b)], 'D5B171', 0.133)
        stroke(c, [(x, y), (a, b)], '9D8A6D', 0.16)
    path(c, P, None, WARM, 0.42)
    for a, b in P:
        dot(c, (a, b), 3, mid, WARM, 0.19)
        dot(c, (a, b), 1.67, WARM)
    glint(c, x, y, 3.75, WARM)
    for r in [9, 10, 16, 23]:
        dot(c, (-88, 114), r, None, 'B99960', 0.125)
    for k in range(3):
        p = tri(-88, 114, 16, tilt + k * pi / 9)
        path(c, p, None, WARM, 0.19)
        for a in p:
            dot(c, a, 0.8, WARM)
    ridge(c, [(-2, 87), (18, 95), (35, 66), (46, 65), (79, 47), (101, 52), (119, 76), (134, 68), (162, 90), (178, 84)], '136A82', '25648A', 30, 'DFC680', 5)
    ridge(c, [(-2, 76), (19, 65), (38, 64), (59, 54), (84, 43), (115, 50), (144, 74), (160, 59), (187, 64)], '13507B', '0B435C', 24, 'EFCB87', 6)
    ridge(c, [(-2, 71), (15, 54), (27, 58), (54, 40), (81, 34), (96, 38), (133, 55), (146, 52), (182, 69)], '10355D', '072B44', 11, 'CEAF72', 1)
    ridge(c, [(0, 28), (16, 40), (47, 20), (74, 23), (92, 17), (107, 22), (127, 37), (139, 30), (167, 51), (181, 42)], '071F3A', '081A30', 0, 'CAA362', 7)


def projection(c):
    """三角形的支撑线。"""
    clip(c, 0, 0, 42)
    tri = []
    for i in range(3):
        a = pi / 2 + 0.14 + i * tau / 3
        x, y = pol(23, a)
        tri.append((x, y))
        for j in range(-22, 23):
            b = a + pi / 2 + j * pi / 68
            stroke(c, [pol(-72, b, x, y), pol(72, b, x, y)], GOLD, 0.136)
    c.restoreState()
    path(c, tri, None, LIGHT, 0.39)
    for p in tri:
        dot(c, p, 1.45, LIGHT, NAVY, 0.48)


def lattice_circle(c):
    """圆上的整数格点。"""
    for m in sorted({x * x + y * y for x in range(10) for y in range(10) if 0 < x * x + y * y <= 86}):
        dot(c, (0, 0), 4.45 * sqrt(m), None, LIGHT if m == 65 else BRONZE, 0.39 if m == 65 else 0.095)
    for x in range(-9, 10):
        for y in range(-9, 10):
            m = x * x + y * y
            if m <= 86:
                dot(c, (4.45 * x, 4.45 * y), 1.32 if m == 65 else 0.72 - 0.004 * m, LIGHT if m == 65 else GOLD, NAVY, 0.15)


def binary_tree(c):
    """按二的幂次划分剩余类。"""
    r = [0, 9, 19, 27, 34, 39, 42]
    for k in range(1, 7):
        N = 2 ** k
        for i in range(N):
            a = pi / 2 + tau * (i + 0.5) / N
            b = pi / 2 + tau * (2 * (i // 2) + 1) / N
            for f in [0, 0.25, 0.5, 0.75, 1]:
                curve = []
                for j in range(17):
                    u = j / 16
                    angle = a if k == 1 else b + (a - b) * (f * (1 - (1 - u) ** 2.5) + (1 - f) * u ** 2.5)
                    curve.append(pol(r[k - 1] + u * (r[k] - r[k - 1]), angle))
                stroke(c, curve, GOLD, 0.132)
        dot(c, (0, 0), r[k], None, BRONZE, 0.102)
    for k in range(7):
        for i in range(2 ** k):
            dot(c, pol(r[k], pi / 2 + tau * (i + 0.5) / 2 ** k), 1.36 - k * 0.1, LIGHT, NAVY, 0.22)


def boundary(c):
    """格点网络与边界。"""

    def pos(i, j):
        return ((i + j / 2) * 7, j * sqrt(3) * 3.5)
    pts = {(i, j) for i in range(-5, 6) for j in range(-5, 6) if abs(i + j) <= 5}
    for i, j in sorted(pts):
        for u, v in [(1, 0), (0, 1), (1, -1)]:
            if (i + u, j + v) in pts:
                stroke(c, [pos(i, j), pos(i + u, j + v)], BRONZE, 0.17)
    for k in range(1, 6):
        path(c, [pol(7 * k, tau * i / 6) for i in range(6)], None, GOLD, 0.4 if k == 5 else 0.21)
    for i, j in sorted(pts):
        edge = max(abs(i + j), abs(i), abs(j)) == 5
        dot(c, pos(i, j), 1.03 if edge else 0.66, LIGHT if edge else NAVY, GOLD, 0.24)
        if edge:
            x, y = pos(i, j)
            stroke(c, [(x * 1.05, y * 1.05), (x * 1.18, y * 1.18)], GOLD, 0.28)


def conjugates(c):
    """实二次域的两种嵌入。"""
    clip(c, 0, 0, 42)
    step = 4.45
    for i in range(-8, 9):
        stroke(c, [(i * step - 50, i * step + 50), (i * step + 50, i * step - 50)], SHADOW, 0.11)
        stroke(c, [(i * step * sqrt(2) - 50, -i * step * sqrt(2) - 50), (i * step * sqrt(2) + 50, -i * step * sqrt(2) + 50)], SHADOW, 0.11)
    for h in (0, pi / 2, pi, 3 * pi / 2):
        for m in [1, 2, 4, 7, 8, 9, 14, 16, 17, 18, 23, 25, 28, 31, 32, 34, 36, 41]:
            points = []
            for j in range(-80, 81):
                x = step * sqrt(m) * exp(j / 32)
                y = m * step * step / x
                points.append((x * cos(h) - y * sin(h), x * sin(h) + y * cos(h)))
            stroke(c, points, LIGHT if m == 1 else GOLD, 0.46 if m == 1 else 0.14)
    for a in range(-7, 8):
        for b in range(-5, 6):
            pt = ((a + b * sqrt(2)) * step, (a - b * sqrt(2)) * step)
            dot(c, pt, 1.25 if abs(a * a - 2 * b * b) == 1 else 0.54, LIGHT, NAVY, 0.14)
    c.restoreState()


def roots_of_unity(c):
    """单位根与弦。"""
    roots = [pol(39, tau * i / 24) for i in range(24)]
    for i, p in enumerate(roots):
        for h in (1, 4, 7, 8, 9, 10):
            stroke(c, [p, roots[(i + h) % 24]], GOLD, 0.143)
    for p in roots:
        dot(c, p, 1.05, LIGHT, NAVY, 0.21)
    dot(c, (0, 0), 8.4, None, GOLD, 0.18)
    path(c, [pol(4.3 if i % 2 == 0 else 0.82, i * pi / 4) for i in range(8)], LIGHT)


def part_page(c, n, draw):
    """先绘制星空和刻度，再在圆心处绘制本篇图案。"""
    c.scale(mm, mm)
    c.linearGradient(0, 0, 0, 246, [Color(*rgb(a)) for a in ['08172C', '102A4B', '08182D']], extend=True)
    R = Random(n * 44)
    for _ in range(590):
        x, y = (R.uniform(0, 176), R.uniform(0, 246))
        if 17 < x < 159 and (y < 80 or y > 187) or hypot(x - 88, y - 133) < 46:
            continue
        dot(c, (x, y), 0.045 + 0.19 * R.random() ** 4, mix(NAVY, LIGHT, 0.15 + 0.8 * R.random()))
    for x, y in [(21, 144), (140, 176), (158, 106), (45, 92)]:
        path(c, [pol(1.28 if i % 2 == 0 else 0.22, i * pi / 4, x, y) for i in range(8)], LIGHT)
    c.saveState()
    c.translate(88, 133)

    for r, w, color in [(48, 0.155, BRONZE), (44.7, 0.24, GOLD), (43.6, 0.12, BRONZE)]:
        dot(c, (0, 0), r, None, color, w)
    for i in range(144):
        a = tau * i / 144
        stroke(c, [pol(45.6, a), pol(47.9 if i % 6 == 0 else 46.5, a)], GOLD, 0.13)
    for i in range(6):
        a = pi / 2 - tau * i / 6
        dot(c, pol(48, a), 1 if i == n - 1 else 0.58, LIGHT if i == n - 1 else NAVY, GOLD, 0.18)
    draw(c)
    c.restoreState()


def main():
    cover = Canvas(str(ART / "jacket.pdf"), pagesize=(352 * mm, 246 * mm),
                   pageCompression=1, invariant=1)
    draw_jacket(cover)
    cover.save()

    parts = Canvas(str(ART / "parts.pdf"), pagesize=(176 * mm, 246 * mm),
                   pageCompression=1, invariant=1)
    motifs = (projection, lattice_circle, binary_tree, boundary, conjugates, roots_of_unity)
    for number, draw in enumerate(motifs, 1):
        part_page(parts, number, draw)
        parts.showPage()
    parts.save()


if __name__ == "__main__":
    main()
