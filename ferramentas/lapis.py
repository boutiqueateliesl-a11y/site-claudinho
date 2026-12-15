"""Desenho com cara de lápis de cor em SVG (inspirado nos pincéis HB/2B e hachuras do p5.brush).

Gera SVG estático e leve: traço de grafite em duas passadas tremidas e preenchimento por hachura
de lápis de cor. Roda no build (Python), então o site não precisa carregar p5.js nem WebGL.
"""
import math, random

INK = "#2B2A33"

def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")

def _subdiv(pts, step=14):
    out = [pts[0]]
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(x2 - x1, y2 - y1) / step))
        for k in range(1, n + 1):
            out.append((x1 + (x2 - x1) * k / n, y1 + (y2 - y1) * k / n))
    return out

class Desenho:
    def __init__(self, seed):
        self.r = random.Random(seed)
        self.seed = seed
        self.partes = []
        self.defs = []
        self.n = 0

    def j(self, a):
        return self.r.uniform(-a, a)

    # ---------- traço de grafite ----------
    def linha(self, pts, fechada=False, peso=1.0, cor=INK):
        if fechada:
            pts = list(pts) + [pts[0]]
        for passada, (w, op, jit) in enumerate([(1.7 * peso, .9, .7), (1.0 * peso, .5, 1.3)]):
            p = _subdiv(pts)
            # pequeno exagero nas pontas, como quem desenha à mão
            if not fechada and len(p) > 1:
                (x0, y0), (x1, y1) = p[0], p[1]
                d = math.hypot(x1 - x0, y1 - y0) or 1
                ov = self.r.uniform(1, 4)
                p[0] = (x0 - (x1 - x0) / d * ov, y0 - (y1 - y0) / d * ov)
            d = "M" + " L".join(f"{_f(x + self.j(jit))} {_f(y + self.j(jit))}" for x, y in p)
            self.partes.append(f'<path d="{d}" fill="none" stroke="{cor}" stroke-width="{_f(w)}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>')

    # ---------- lápis de cor (hachura) ----------
    def pinta(self, pts, cor, ang=None, esp=4.2, forca=.8):
        self.n += 1
        cid = f"c{self.seed}_{self.n}"
        poly = " ".join(f"{_f(x)},{_f(y)}" for x, y in pts)
        self.defs.append(f'<clipPath id="{cid}"><polygon points="{poly}"/></clipPath>')
        ang = self.r.uniform(32, 52) if ang is None else ang
        xs = [x for x, _ in pts]; ys = [y for _, y in pts]
        cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        R = math.hypot(max(xs) - min(xs), max(ys) - min(ys)) / 2 + 6
        a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); vx, vy = -uy, ux
        segs = []
        t = -R
        while t <= R:
            o = t + self.j(esp * .25)
            px, py = cx + vx * o, cy + vy * o
            l1, l2 = R + self.j(4), R + self.j(4)
            segs.append(f"M{_f(px - ux * l1)} {_f(py - uy * l1)}L{_f(px + ux * l2 + self.j(1.5))} {_f(py + uy * l2 + self.j(1.5))}")
            t += esp
        self.partes.append(f'<g clip-path="url(#{cid})"><polygon points="{poly}" fill="{cor}" opacity=".45"/>'
                           f'<path d="{"".join(segs)}" stroke="{cor}" stroke-width="2.3" stroke-linecap="round" opacity="{forca}"/></g>')

    # ---------- formas ----------
    @staticmethod
    def ret(x, y, w, h):
        return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]

    def circ_pts(self, cx, cy, r, n=28, irr=.04):
        return [(cx + math.cos(2 * math.pi * k / n) * r * (1 + self.j(irr)), cy + math.sin(2 * math.pi * k / n) * r * (1 + self.j(irr))) for k in range(n)]

    def forma(self, pts, cor=None, linha=True, ang=None, peso=1.0):
        if cor:
            self.pinta(pts, cor, ang)
        if linha:
            self.linha(pts, fechada=True, peso=peso)

    def mancha(self, cx, cy, r, cor):
        """Mancha de fundo em lápis de cor, sem contorno."""
        self.pinta(self.circ_pts(cx, cy, r, 36, .06), cor, esp=5.5, forca=.55)

    def svg(self, cls="", label=""):
        aria = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
        return (f'<svg class="{cls}" viewBox="0 0 400 300"{aria}><defs>{"".join(self.defs)}</defs>{"".join(self.partes)}</svg>')
