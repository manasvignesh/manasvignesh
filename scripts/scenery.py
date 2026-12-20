"""Winter drawing kit: mountains, pines, snow spray and the snowboarder."""
import math, random
from kit import *

SKIN, SKIN_S = "#B9744A", "#8A4D35"
MINT_S, PANT, PANT_S, HAIR = "#2A9C9C", "#2B3157", "#141836", "#17142B"

def mountain(cx, base, w, h, rng, light=ICE, mid=BLUE, dark=DEEP, ink=0):
    """One peak: lit left face, shaded right face, ink-style slivers of snow and shadow."""
    def side(x0, y0, x1, y1, n, j):
        out = []
        for i in range(1, n):
            t = i/n; out.append((x0+(x1-x0)*t+rng.uniform(-j, j), y0+(y1-y0)*t+rng.uniform(-j, j)*.6))
        return out
    top = (cx, base-h); L, R = (cx-w*.52, base), (cx+w*.55, base)
    ls, rs = side(*top, *L, 8, w*.018), side(*top, *R, 8, w*.018)
    ridge = [top]
    for i in range(1, 8): ridge.append((cx+w*(.05 if i % 2 else -.045)*rng.uniform(.6, 1.5)+w*.02*i*.5, base-h*(1-i/7)))
    o = f'<path d="{poly([top]+rs+[R, L]+ls[::-1])}" fill="{dark}"' + (f' stroke="{INK}" stroke-width="{ink}" stroke-linejoin="round"' if ink else "") + '/>'
    o += f'<path d="{poly(ridge+[L]+ls[::-1])}" fill="{mid}"/>'
    snow = shade = ""
    for i in range(1, 7):  # snow runs down the lit face, in shards
        y = base-h*(1-i/8); t = i/8; xl, xr = cx-w*.5*t, ridge[i][0]
        for k in range(2+i//3):
            a = xl+(xr-xl)*(k+rng.uniform(.25, .75))/(2+i//3); q = h*rng.uniform(.1, .24)
            snow += poly([(a, y-h*.05), (a+w*.035, y+q*.35), (a-w*.015, y+q*.5), (a-w*.05, y+q), (a-w*.045, y+q*.35)])
        b = cx+w*.5*t*rng.uniform(.25, .8); q = h*rng.uniform(.08, .2)
        shade += poly([(b, y), (b+w*.06, y+q), (b+w*.03, y+q*.7), (b+w*.01, y+q*.95)])
    cap = [top, (cx-w*.085, base-h*.83), (cx-w*.11, base-h*.74), (cx-w*.06, base-h*.77), (cx-w*.045, base-h*.64), (cx-w*.005, base-h*.75), (cx+w*.03, base-h*.66), (cx+w*.045, base-h*.8), (cx+w*.085, base-h*.76)]
    return o + f'<path d="{snow}" fill="{light}"/><path d="{poly(cap)}" fill="{light}"/><path d="{shade}" fill="{mid}"/>'

def mountains(x0, x1, base, hmin, hmax, seed, light=ICE, mid=BLUE, dark=DEEP, step=.55):
    rng = random.Random(seed); x, o = x0, []
    while x < x1:
        h = rng.uniform(hmin, hmax); w = h*rng.uniform(2, 2.7); o.append((h, mountain(x+w*.2, base, w, h, rng, light, mid, dark))); x += w*step
    return "".join(s for _, s in sorted(o, key=lambda q: -q[0]))

def pine(x, base, h, rng, snow=True, body="#0E1B45"):
    n = 5; d = f"M{f(x-h*.03)} {f(base)}v{f(-h*.2)}h{f(h*.06)}v{f(h*.2)}Z"; s = ""
    for i in range(n):  # bottom tier first
        t = i/n; y = base-h*(.1+.74*t); w = h*(.25-.185*t)*rng.uniform(.92, 1.08); tip = y-h*.27
        pts = [(x, tip)] + [(x+w*q, y-h*.27*(1-q)+(h*.03 if k % 2 else 0)) for k, q in enumerate((.35, .55, .72, 1))]
        low = [(x+w*(1-2*k/8), y+(h*.035 if k % 2 else 0)) for k in range(1, 8)]
        lft = [(x-w*q, y-h*.27*(1-q)+(h*.03 if k % 2 else 0)) for k, q in reversed(list(enumerate((.35, .55, .72, 1))))]
        d += poly(pts+low+lft)
        s += poly([(x, tip), (x-w*.46, y-h*.13), (x-w*.98, y-h*.005), (x-w*.62, y-h*.06), (x-w*.4, y-h*.05), (x-w*.26, y-h*.12), (x-w*.06, y-h*.1), (x+w*.06, y-h*.18)])
        if i < 4: s += poly([(x+w*.45, y-h*.1), (x+w*.97, y-h*.005), (x+w*.62, y-h*.035)])
    return f'<path d="{d}" fill="{body}"/>' + (f'<path d="{s}" fill="{CREAM if snow is True else snow}"/>' if snow else "")

def spray(pts, rng, ink=5, halfdots=True):
    """Comic powder cloud from (x, y, r) puffs: ink edge, blue shadow, white tops."""
    c = lambda dx, dy, k: "".join(f'<circle cx="{f(x+dx*r)}" cy="{f(y+dy*r)}" r="{f(r*k)}"/>' for x, y, r in pts)
    return f'<g fill="{INK}">{c(0, 0, 1+ink/30)}</g><g fill="{GLACIER}">{c(0, 0, 1)}</g><g fill="{ICE}">{c(-.1, -.12, .88)}</g><g fill="#fff">{c(-.2, -.24, .68)}</g>'

def flecks(x0, y0, x1, y1, n, rng, rmin=1.5, rmax=7):
    return "".join(f'M{f(rng.uniform(x0, x1))} {f(rng.uniform(y0, y1))}m-{r} 0a{r} {r} 0 1 0 {f(2*r)} 0a{r} {r} 0 1 0 -{f(2*r)} 0' for r in (round(rmin+(rmax-rmin)*rng.random()**2.5, 1) for _ in range(n)))

# ---------- the rider. Faces right, board under the feet, about 100 units tall ----------
RIDES = {
 "carve": dict(hip=(-9,5), sh=(7,-14), head=(17,-27), front=[(23,-3),(33,12)], back=[(-10,-21),(-25,-31)], kf=(21,6), kb=(-27,9), scarf=[(5,-19),(-12,-30),(-27,-24),(-43,-35),(-58,-29)], tilt=10),
 "glide": dict(hip=(-7,2), sh=(3,-19), head=(10,-33), front=[(19,-18),(34,-24)], back=[(-12,-16),(-28,-18)], kf=(19,5), kb=(-25,7), scarf=[(1,-24),(-15,-27),(-28,-35),(-43,-29),(-57,-37)], tilt=2),
 "grab":  dict(hip=(-8,8), sh=(5,-9), head=(13,-23), front=[(22,1),(19,23)], back=[(-10,-17),(-24,-30)], kf=(23,5), kb=(-26,7), scarf=[(3,-14),(-13,-22),(-25,-16),(-40,-26),(-52,-22)], tilt=14),
}
FEET = ((-19, 27), (19, 27))

def rider(pose, ink=2.2, detail=False):
    P = RIDES[pose] if isinstance(pose, str) else pose; back, body = "", ""
    def add(d, fill, sh=None, shc=None, t="", ol=True):
        nonlocal back, body
        if ol: back += f'<path d="{d}"{t}/>'
        body += f'<path d="{d}"{t} fill="{fill}" stroke="{INK}" stroke-width="{f(ink*.55)}" stroke-linejoin="round"/>'
        if sh: body += f'<path d="{sh}"{t} fill="{shc}"/>' + (f'<path d="{sh}"{t} fill="url(#dt)"/>' if detail else "")
    def line(d, c=INK, w=1.2):
        nonlocal body
        body += f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    def arm(j, far=False):
        (ex, ey), (hx, hy) = j; q = math.hypot(hx-ex, hy-ey); u = ((hx-ex)/q, (hy-ey)/q); n = (-u[1], u[0]); wr = (hx-u[0]*5, hy-u[1]*5)
        if detail or far is None:
            for a, l in ((-.75, 8), (-.28, 11), (.12, 11.5), (.5, 10)):
                v = (u[0]*math.cos(a)+n[0]*math.sin(a), u[1]*math.cos(a)+n[1]*math.sin(a)); add(tube([(hx-u[0]*2, hy-u[1]*2), (hx+v[0]*l*.5, hy+v[1]*l*.5), (hx+v[0]*l, hy+v[1]*l)], [2.5, 2.3, 1.9], 4)[0], HAIR)
        add(tube([(hx-u[0]*4, hy-u[1]*4), (hx, hy), (hx+u[0]*3, hy+u[1]*3)], [4.2, 4.6, 3.8], 4)[0], HAIR)
        s = (P["sh"][0]+(0 if far else 1), P["sh"][1]+1); o, sh = tube([s, (ex, ey), wr], [6.6, 6, 5]); add(o, MINT_S if far else MINT, sh, "#1C7C86" if far else MINT_S)
        if not far: line(f"M{f(ex-n[0]*4-u[0]*3)} {f(ey-n[1]*4-u[1]*3)}L{f(ex+n[0]*1)} {f(ey+n[1]*1)}M{f(ex-n[0]*5+u[0]*2)} {f(ey-n[1]*5+u[1]*2)}L{f(ex+u[0]*3)} {f(ey+u[1]*3)}", INK, 1.3)
        add(poly([(wr[0]+n[0]*a+u[0]*b, wr[1]+n[1]*a+u[1]*b) for a, b in ((5.6,-2),(5.4,2),(-5.4,2),(-5.6,-2))]), ORANGE)
    # board
    add("M-49 25C-53 24-54 28-49 31C-42 35-34 36-26 36H28C37 36 45 34 51 29C55 25 52 22 48 24C42 29 36 31 28 31H-26C-35 31-43 29-49 25Z", ORANGE)
    line("M-44 30.500C-36 33.500-30 33.700-24 33.700H26C35 33.700 42 32 47 28".replace("500", "5").replace("700", "7"), CREAM, 1.5)
    for s, c, sc in ((P["scarf"], "#B8400F", None), ([(x, y-2.5) for x, y in P["scarf"]], ORANGE, None)):
        s = s if sc or c == ORANGE else [(x*.93+1, y+4+i*.8) for i, (x, y) in enumerate(s)]
        add(tube(s, [3, 4, 4, 4.4], 7)[0], c)
    sx, sy = P["scarf"][-1]; px, py = P["scarf"][-2]; a = math.atan2(sy-py, sx-px)
    line("".join(f"M{f(sx-math.sin(a)*k+math.cos(a)*1)} {f(sy-2.5+math.cos(a)*k+math.sin(a)*1)}l{f(math.cos(a)*6)} {f(math.sin(a)*6+k*.2)}" for k in (-3, 0, 3)), ORANGE, 1.8)
    arm(P["back"], True)
    for (fx, fy), k in ((FEET[0], P["kb"]), (FEET[1], P["kf"])):
        add(f"M{fx-6} {fy-8}H{fx+5}V{fy-3}L{fx+9} {fy}V{fy+4}H{fx-7}Z", CREAM if detail else "#C9D8F2"); line(f"M{fx-6} {fy-1}L{fx+6} {fy-3}", INK, 2)
        o, s = tube([P["hip"], k, (fx-.5, fy-5)], [9, 8.4, 6.6]); add(o, PANT, s, PANT_S)
        mx, my = k; line(f"M{f(mx-4)} {f(my-3)}L{f(mx+2)} {f(my)}L{f(mx-3)} {f(my+4)}M{f((mx+fx)/2-3)} {f((my+fy)/2)}L{f((mx+fx)/2+3)} {f((my+fy)/2-2)}", GLACIER, .9)
    (hx, hy), (x, y) = P["hip"], P["sh"]; q = math.hypot(hx-x, hy-y); u = ((hx-x)/q, (hy-y)/q); n = (-u[1], u[0])
    at = lambda a, b: (x+u[0]*a+n[0]*b, y+u[1]*a+n[1]*b); side = 1 if n[0] < 0 else -1
    add(poly([at(-2, side*7), at(-1, side*17), at(q*.55, side*18), at(q*.75, side*8)]), "#22306E"); add(poly([at(q*.2, side*13), at(q*.2, side*19), at(q*.5, side*20), at(q*.5, side*13)]), ORANGE)
    o, s = tube([at(0, 0), at(q*.5, 0), at(q+2, 0)], [9.6, 10.6, 10]); add(o, MINT, s, MINT_S)
    a, b, c, d = at(0, 0), at(q*.95, 1), at(-2, side*4), at(q*.7, side*7)
    line(f"M{f(a[0])} {f(a[1])}L{f(b[0])} {f(b[1])}", INK, 1); line(f"M{f(c[0])} {f(c[1])}L{f(d[0])} {f(d[1])}", "#22306E", 3)
    # head
    kx, ky = P["head"]; t = f' transform="translate({kx} {ky}) rotate({P["tilt"]})"'
    for dd, c in (("M-10 -2L-17 1L-11 3L-16 8L-9 7L-10 12L0 10L-2 -4Z", HAIR), ("M-7-6C-9 6-4 13 4 13C10 13 13 8 13 2L12-7Z", SKIN), ("M-12-4C-14-17-4-21 3-20C12-19 14-12 13-5L12-3L-11-1Z", CREAM), ("M-12.5-6L13-8.500V-2.500L-12 0Z".replace("500", "5"), ORANGE)):
        add(dd, c, t=t)
    body += (f'<g{t}><circle cx="-3" cy="-21" r="4" fill="{MINT}" stroke="{INK}" stroke-width="{f(ink*.5)}"/><path d="M-7 4C-5 10 0 13 4 13C1 10 0 6 0 2Z" fill="{SKIN_S}"/><path d="M3-19L2-9M-4-18L-5-8M9-17L9-10" stroke="{GLACIER}" stroke-width="1"/>'
             f'<path d="M-10-2L2-2V3L-9 2Z" fill="#22306E"/><path d="M1-5C6-7 13-6 16-5C18-1 16 4 13 5C9 6 4 5 1 4C-1 1-1-2 1-5Z" fill="{ORANGE}" stroke="{INK}" stroke-width="{f(ink*.5)}"/><path d="M3-3C7-4.500 12-4 14.500-3C15.500 0 14 2.500 12.500 3C9 4 5 3 3 2.500C2 1 2-1 3-3Z" fill="{GLACIER}"/>'.replace(".500", ".5") +
             f'<path d="M4-2L8-3L6 2L4 1.500ZM10-3L12-3L10 2.500L8.500 2.500Z" fill="#fff"/><path d="M6 9Q9 10.500 12 7.500" fill="none" stroke="{INK}" stroke-width="1.3" stroke-linecap="round"/></g>'.replace(".500", ".5"))
    nx, ny = (x+kx)/2, (y+ky)/2+2; add(tube([(nx-9, ny-2), (nx, ny+3), (nx+9, ny+1)], [4, 5, 4], 5)[0], ORANGE); line(f"M{f(nx-4)} {f(ny)}L{f(nx-2)} {f(ny+5)}M{f(nx+3)} {f(ny+1)}L{f(nx+3)} {f(ny+5)}", "#8F2F0C", 1.2)
    arm(P["front"])
    edge = f'<g transform="translate(-2 1.2)" fill="{CREAM}" stroke="{CREAM}" stroke-width="{f(ink*1.9)}">{back}</g>' if detail else f'<g fill="{CREAM}" stroke="{CREAM}" stroke-width="{f(ink*3)}" stroke-linejoin="round">{back}</g>'
    return f'{edge}<g fill="{INK}" stroke="{INK}" stroke-width="{f(ink*1.6)}" stroke-linejoin="round">{back}</g>{body}'
