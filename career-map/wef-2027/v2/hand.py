"""Hand-drawn arrow as a filled SVG path (tapered, slightly wobbly), per guide/charts.md."""
import math
import random


def _catmull(pts, n=24):
    out = []
    P = [pts[0]] + pts + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-1])
    return out


def _stroke(line, wmax, rng, wob=2.5):
    n = len(line)
    # slow wobble: low-frequency noise along the normal
    ph1, ph2 = rng.uniform(0, 6.28), rng.uniform(0, 6.28)
    left, right = [], []
    for i, (x, y) in enumerate(line):
        a = line[max(i - 1, 0)]
        b = line[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        t = i / (n - 1)
        w = wmax * (0.35 + 0.65 * math.sin(math.pi * min(max(t, 0.0), 1.0)) ** 0.7)
        off = wob * (math.sin(t * 5.1 + ph1) * 0.6 + math.sin(t * 9.3 + ph2) * 0.4)
        cx, cy = x + nx * off, y + ny * off
        left.append((cx + nx * w / 2, cy + ny * w / 2))
        right.append((cx - nx * w / 2, cy - ny * w / 2))
    pts = left + right[::-1]
    return "M" + " L".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts) + " Z"


def arrow(points, seed=7, width=5.0, head=30, color="#FFFFFF"):
    """points: hand-picked points the shaft passes through (start -> tip)."""
    rng = random.Random(seed)
    line = _catmull(points)
    d = [_stroke(line, width, rng)]
    tip = line[-1]
    prev = line[-6]
    ang = math.atan2(tip[1] - prev[1], tip[0] - prev[0])
    for side, (lf, af) in ((1, (1.0, 27)), (-1, (0.82, 34))):
        a = ang + math.pi + side * math.radians(af + rng.uniform(-3, 3))
        L = head * lf
        end = (tip[0] + math.cos(a) * L, tip[1] + math.sin(a) * L)
        mid = ((tip[0] + end[0]) / 2 + rng.uniform(-1.5, 1.5), (tip[1] + end[1]) / 2 + rng.uniform(-1.5, 1.5))
        wing = _catmull([end, mid, tip], n=10)
        d.append(_stroke(wing, width * 0.9, rng, wob=0.8))
    return "".join(f'<path d="{p}" fill="{color}"/>' for p in d)
