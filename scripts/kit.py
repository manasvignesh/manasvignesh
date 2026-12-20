"""Comic drawing kit: palette, brush lettering, halftones, limbs."""
import math, pathlib, random

INK, DEEP, BLUE, GLACIER, ICE = "#0A0E2A", "#12245F", "#2166C4", "#49A9F2", "#CBEBFF"
MINT, ORANGE, CREAM = "#74EBCB", "#FF7A1A", "#FFF1D6"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
f = lambda v: f"{v:.1f}".rstrip("0").rstrip(".").replace("-0", "0") if abs(v) < .05 else f"{v:.1f}".rstrip("0").rstrip(".")

ROOT = pathlib.Path(__file__).resolve().parent.parent

def save(name, w, h, body, label, style=""):
    path = ROOT / "assets" / name; path.parent.mkdir(parents=True, exist_ok=True)
    s = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{esc(label)}">'
         f'<title>{esc(label)}</title>' + (f"<style>{style}</style>" if style else "") + body + "</svg>\n")
    path.write_text(s, encoding="utf-8", newline="\n"); print(f"{name:34}{len(s)/1024:7.0f} KB")

def text(x, y, s, size=16, fill=CREAM, weight=500, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'

def stamp(d, fill, shadow, dx=5, dy=5, ink=0):
    """Lettering with a solid offset shadow, like a two-plate print."""
    s = f' stroke="{INK}" stroke-width="{ink}" stroke-linejoin="round"' if ink else ""
    return f'<path d="{d}" fill="{shadow}" transform="translate({dx} {dy})"/>' + (f'<path d="{d}" fill="{INK}"{s}/>' if ink else "") + f'<path d="{d}" fill="{fill}"/>'

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
def poly(pts): return "M" + "L".join(f"{f(x)} {f(y)}" for x, y in pts) + "Z"

def spline(pts, n=10):
    if len(pts) < 3: n = max(n, 8)
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i-1:i+3]
        for k in range(n):
            t = k / n
            out.append(tuple(.5 * (2*b[j] + (c[j]-a[j])*t + (2*a[j]-5*b[j]+4*c[j]-d[j])*t*t
                                   + (3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0, 1)))
    return out + [pts[-1]]

def resample(pts, step):
    out, carry = [pts[0]], 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        d = math.hypot(x1-x0, y1-y0)
        s = step - carry
        while s <= d:
            out.append((x0+(x1-x0)*s/d, y0+(y1-y0)*s/d)); s += step
        carry = d - (s - step)
    if math.dist(out[-1], pts[-1]) > step * .3: out.append(pts[-1])
    return out

def normals(p):
    out = []
    for i in range(len(p)):
        a, b = p[max(0, i-1)], p[min(len(p)-1, i+1)]
        d = math.dist(a, b) or 1
        out.append((-(b[1]-a[1])/d, (b[0]-a[0])/d))
    return out

# ---------- brush lettering: every glyph is a set of strokes painted with a rough chisel brush ----------
G = {  # width, strokes; "~" marks a curved stroke
 "A": (.72, [[(0,1.03),(.4,-.03)], [(.36,.0),(.7,1.05)], [(.08,.68),(.74,.6)]]),
 "B": (.62, [[(.1,-.02),(.06,1.03)], ["~",(.0,.02),(.5,.08),(.5,.36),(.1,.48)], ["~",(.1,.48),(.62,.58),(.56,.92),(.0,1.0)]]),
 "C": (.62, [["~",(.64,.14),(.36,-.02),(.06,.3),(.06,.76),(.32,1.02),(.66,.86)]]),
 "D": (.66, [[(.1,-.02),(.06,1.03)], ["~",(-.02,.02),(.46,.08),(.64,.48),(.44,.9),(-.02,1.0)]]),
 "E": (.56, [[(.1,.0),(.06,1.0)], [(.02,.04),(.6,-.02)], [(.08,.5),(.5,.45)], [(.0,.98),(.6,.93)]]),
 "G": (.66, [["~",(.62,.12),(.34,-.02),(.06,.3),(.06,.76),(.34,1.02),(.6,.84)], [(.62,.5),(.6,1.04)], [(.34,.56),(.72,.5)]]),
 "H": (.66, [[(.08,-.03),(.05,1.04)], [(.6,-.04),(.57,1.02)], [(.04,.54),(.62,.46)]]),
 "I": (.2, [[(.11,-.03),(.07,1.03)]]),
 "J": (.5, [["~",(.46,-.02),(.45,.6),(.3,1.0),(.0,.84)], [(.18,.02),(.66,-.04)]]),
 "K": (.62, [[(.09,-.03),(.05,1.04)], [(.6,-.02),(.08,.58)], [(.2,.46),(.66,1.04)]]),
 "L": (.52, [[(.1,-.04),(.05,1.0)], [(.0,.98),(.58,.92)]]),
 "N": (.66, [[(.05,1.04),(.09,-.03)], [(.06,.0),(.58,1.0)], [(.57,1.02),(.62,-.06)]]),
 "O": (.68, [["~",(.4,.0),(.1,.2),(.03,.6),(.22,.98),(.5,.9),(.66,.5),(.56,.1),(.3,.0)]]),
 "P": (.6, [[(.1,-.02),(.05,1.05)], ["~",(.0,.02),(.52,.06),(.56,.4),(.08,.58)]]),
 "R": (.64, [[(.1,-.02),(.05,1.04)], ["~",(.0,.02),(.5,.05),(.54,.36),(.08,.52)], [(.2,.5),(.66,1.05)]]),
 "S": (.58, [["~",(.58,.1),(.28,-.02),(.06,.22),(.26,.46),(.52,.64),(.46,.94),(.2,1.02),(-.02,.88)]]),
 "T": (.6, [[(-.02,.05),(.66,-.04)], [(.33,.0),(.28,1.05)]]),
 "U": (.66, [["~",(.07,-.04),(.05,.55),(.16,.94),(.4,.98),(.57,.6),(.61,-.04)]]),
 "V": (.66, [[(.0,-.04),(.32,1.04)], [(.3,1.02),(.7,-.06)]]),
 "W": (.92, [[(.0,-.03),(.2,1.03)], [(.2,1.0),(.46,.2)], [(.45,.22),(.66,1.02)], [(.65,1.0),(.94,-.06)]]),
 "Y": (.62, [[(.0,-.03),(.32,.5)], [(.66,-.06),(.2,1.06)]]),
 "F": (.54, [[(.1,.0),(.05,1.05)], [(.02,.04),(.6,-.02)], [(.08,.5),(.48,.45)]]),
 "M": (.86, [[(.02,1.04),(.12,-.03)], [(.11,.0),(.42,.72)], [(.41,.72),(.78,-.04)], [(.76,-.02),(.8,1.04)]]),
 "0": (.6, [["~",(.36,.0),(.08,.2),(.03,.6),(.2,.98),(.44,.9),(.58,.5),(.5,.1),(.26,.0)]]),
 "1": (.34, [[(.02,.2),(.26,-.02)], [(.25,-.03),(.21,1.04)]]),
 "2": (.58, [["~",(.04,.2),(.28,-.02),(.52,.2),(.36,.56),(.02,.98)], [(.0,.98),(.6,.94)]]),
 "3": (.56, [["~",(.04,.08),(.34,-.02),(.5,.22),(.2,.46)], ["~",(.2,.46),(.56,.62),(.44,.96),(.0,.94)]]),
 "4": (.6, [[(.36,-.03),(.02,.66)], [(.0,.66),(.62,.6)], [(.44,.3),(.4,1.05)]]),
 "5": (.56, [[(.54,.0),(.1,.04)], [(.12,.02),(.07,.46)], ["~",(.06,.46),(.48,.46),(.5,.84),(.24,1.02),(-.02,.9)]]),
 "6": (.58, [["~",(.46,-.02),(.14,.3),(.04,.74),(.26,1.02),(.52,.8),(.42,.5),(.1,.62)]]),
 "7": (.54, [[(.0,.04),(.56,-.01)], [(.55,.0),(.16,1.05)]]),
 "8": (.58, [["~",(.5,.12),(.24,-.02),(.1,.24),(.46,.6),(.4,.96),(.1,.96),(.06,.66),(.44,.36),(.5,.1)]]),
 "9": (.56, [["~",(.5,.4),(.18,.52),(.06,.22),(.3,-.02),(.52,.16),(.48,.6),(.2,1.04)]]),
 ".": (.2, [[(.04,.96),(.14,1.0)]]), ",": (.22, [[(.12,.88),(.02,1.12)]]), " ": (.34, []),
}

def brush(pts, w, rng, taper=.55, dry=True):
    """One brush stroke as a path: rough edges, chisel angle, split bristles toward the end."""
    p = resample(pts, max(w * .28, 1.2)); n = normals(p); L, R = [], []
    m = len(p) - 1 or 1
    for i, ((x, y), (nx, ny)) in enumerate(zip(p, n)):
        t = i / m
        ww = w * (.86 + .22*math.sin(min(t*2.4, 1)*math.pi/2) - (1-taper)*max(0, t-.6)*1.4) * (.8 + .28*abs(nx*.8+ny*.6))
        L.append((x+nx*ww*(.5+rng.uniform(-.05, .05)), y+ny*ww*(.5+rng.uniform(-.05, .05))))
        R.append((x-nx*ww*(.5+rng.uniform(-.05, .05)), y-ny*ww*(.5+rng.uniform(-.05, .05))))
    (ex, ey), (nx, ny) = p[-1], n[-1]; tx, ty = ny, -nx
    end = [(ex+nx*w*k+tx*w*rng.uniform(-.1, .42), ey+ny*w*k+ty*w*rng.uniform(-.1, .42)) for k in (.26, .12, 0, -.12, -.26)]
    d = poly(L + end + R[::-1])
    if dry and len(p) > 9:
        for _ in range(rng.choice([1, 2, 3])):  # gaps left by dry bristles (opposite winding = hole)
            a = rng.randint(int(m*.35), int(m*.7)); b = min(m, a + rng.randint(3, 7)); o = rng.uniform(-.28, .28)*w
            mid = [(p[i][0]+n[i][0]*o, p[i][1]+n[i][1]*o) for i in range(a, b+1)]; g = w*rng.uniform(.018, .045)
            d += poly([(x-n[a+i][0]*g, y-n[a+i][1]*g) for i, (x, y) in enumerate(mid)] +
                      [(x+n[a+i][0]*g, y+n[a+i][1]*g) for i, (x, y) in reversed(list(enumerate(mid)))])
    return d

def letter(text, size, weight=.17, seed=1, slant=-.16, track=.16, bounce=.035):
    """Returns (path data, width). Origin is the top left of the text."""
    rng, x, d = random.Random(seed), 0, ""
    for ch in text:
        w, strokes = G[ch]; dy = rng.uniform(-bounce, bounce)*size; k = 1 + rng.uniform(-.04, .05)
        for s in strokes:
            curve = s[0] == "~"; pts = s[1:] if curve else s
            pts = [(x + (px + slant*(py-1))*size, py*size*k + dy) for px, py in pts]
            d += brush(spline(pts) if curve else pts, weight*size, rng)
        x += (w + track) * size
    return d, x - track*size

def splat(cx, cy, r, rng, n=14):
    d = ""
    for _ in range(n):
        a, q = rng.uniform(0, 6.28), rng.uniform(.2, 1)**.6*r; s = rng.uniform(.02, .085)*r*(1.3-q/r)
        d += poly([(cx+math.cos(a)*q+math.cos(b)*s*rng.uniform(.8, 1.2), cy+math.sin(a)*q+math.sin(b)*s*rng.uniform(.8, 1.2)) for b in [i*.9 for i in range(7)]])
    return d

# ---------- halftones: round-capped zero-length strokes, grouped by size, which keeps files small ----------
def halftone(x0, y0, x1, y1, pitch, fn, color, opacity=1, angle=.4):
    levels = {}
    cx, cy, r = (x0+x1)/2, (y0+y1)/2, math.hypot(x1-x0, y1-y0)/2
    n = int(r/pitch)+1; c, s = math.cos(angle), math.sin(angle)
    for i in range(-n, n+1):
        for j in range(-n, n+1):
            x, y = cx+(i*c-j*s)*pitch, cy+(i*s+j*c)*pitch
            if x0 <= x <= x1 and y0 <= y <= y1:
                v = round(max(0, min(1, fn(x, y)))*9)
                if v: levels.setdefault(v, []).append(f"M{x:.0f} {y:.0f}h0")
    return f'<g stroke="{color}" stroke-linecap="round" opacity="{opacity}">' + "".join(
        f'<path stroke-width="{f(v/9*pitch*1.15)}" d="{"".join(d)}"/>' for v, d in sorted(levels.items())) + "</g>"

def tube(joints, widths, n=9):
    """Tapered limb. Returns (outline, shaded underside)."""
    p = spline(joints, n); N = normals(p); m = len(p)-1; k = len(widths)-1; W = []
    for i in range(m+1):
        q = i/m*k; a = min(int(q), k-1); W.append(widths[a]+(widths[a+1]-widths[a])*(q-a))
    e = lambda q: [(x+nx*w*q, y+ny*w*q) for (x, y), (nx, ny), w in zip(p, N, W)]
    (x, y), (nx, ny), w = p[-1], N[-1], W[-1]
    cap = [(x+nx*w*c+ny*w*s*.7, y+ny*w*c-nx*w*s*.7) for c, s in ((.7,.7),(0,1),(-.7,.7))]
    (x, y), (nx, ny), w = p[0], N[0], W[0]
    cap0 = [(x-nx*w*c-ny*w*s*.7, y-ny*w*c+nx*w*s*.7) for c, s in ((.7,.7),(0,1),(-.7,.7))]
    low = e(1) if N[m//2][1] > 0 else e(-1); mid = e(.2) if N[m//2][1] > 0 else e(-.2)
    return poly(e(1)+cap+e(-1)[::-1]+cap0), poly(low+mid[::-1])

