"""分子軌道風の模式図を等値線の SVG として描く（標準ライブラリのみ）。

使い方: python3 -I scripts/orbital_figure.py layouts/_partials/orbital/figure.html
"""
import math, sys
W, H = 480, 360           # SVG の座標系
NX, NY = 240, 180         # 格子
# 原子の位置と係数（符号が位相）。わずかに折れ曲がった鎖にする。
atoms = [(-1.9, 0.55, 1.0), (-0.95, -0.15, 0.85), (0.0, 0.35, -0.9), (0.95, -0.3, -0.8), (1.85, 0.4, 0.95)]
def psi(x, y):
    v = 0.0
    for ax, ay, c in atoms:
        r = math.hypot(x - ax, y - ay)
        v += c * math.exp(-1.6 * r) * (1 + 0.15 * (x - ax))
    return v
xmin, xmax, ymin, ymax = -3.0, 3.0, -2.25, 2.25
xs = [xmin + (xmax - xmin) * i / (NX - 1) for i in range(NX)]
ys = [ymin + (ymax - ymin) * j / (NY - 1) for j in range(NY)]
F = [[psi(x, y) for x in xs] for y in ys]
def to_svg(i, j):
    return (i / (NX - 1) * W, j / (NY - 1) * H)
def contour(level):
    segs = []
    for j in range(NY - 1):
        for i in range(NX - 1):
            v = [F[j][i], F[j][i+1], F[j+1][i+1], F[j+1][i]]
            p = [(i, j), (i+1, j), (i+1, j+1), (i, j+1)]
            pts = []
            for k in range(4):
                a, b = v[k], v[(k+1) % 4]
                if (a - level) * (b - level) < 0:
                    t = (level - a) / (b - a)
                    pa, pb = p[k], p[(k+1) % 4]
                    pts.append(to_svg(pa[0] + t * (pb[0] - pa[0]), pa[1] + t * (pb[1] - pa[1])))
            if len(pts) == 2: segs.append(tuple(pts))
            elif len(pts) == 4: segs += [(pts[0], pts[1]), (pts[2], pts[3])]
    # 線分をつないで折れ線にする
    key = lambda q: (round(q[0], 2), round(q[1], 2))
    ends = {}
    for s in segs:
        for e in (0, 1): ends.setdefault(key(s[e]), []).append(s)
    used, lines = set(), []
    for s in segs:
        if id(s) in used: continue
        used.add(id(s)); line = [s[0], s[1]]
        for direction in (1, 0):
            while True:
                tip = line[-1] if direction else line[0]
                nxt = [t for t in ends.get(key(tip), []) if id(t) not in used]
                if not nxt: break
                t = nxt[0]; used.add(id(t))
                q = t[1] if key(t[0]) == key(tip) else t[0]
                line.append(q) if direction else line.insert(0, q)
        lines.append(line)
    d = []
    for ln in lines:
        if len(ln) < 4: continue
        d.append('M' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in ln[::2] + [ln[-1]]))
    return ' '.join(d)
levels = [0.03, 0.06, 0.1, 0.15, 0.21, 0.28, 0.36, 0.45]
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="orbital-figure" role="img" aria-labelledby="orbital-title">',
       '<title id="orbital-title">分子軌道の等値線（模式図） / Contour plot of a molecular orbital (schematic)</title>']
out.append(f'<path class="node" d="{contour(0.0)}"/>')
for k, lv in enumerate(levels):
    out.append(f'<path class="pos" pathLength="1" style="--lv:{k}" d="{contour(lv)}"/>')
    out.append(f'<path class="neg" pathLength="1" style="--lv:{k}" d="{contour(-lv)}"/>')
for ax, ay, c in atoms:
    x = (ax - xmin) / (xmax - xmin) * W; y = (ay - ymin) / (ymax - ymin) * H
    out.append(f'<circle class="nucleus" cx="{x:.1f}" cy="{y:.1f}" r="2.2"/>')
out.append('</svg>')
open(sys.argv[1], 'w').write('\n'.join(out))
