"""Generate every SVG in assets/ from data/profile.json. Standard library only, deterministic output."""
import datetime as dt, json, math, random
from scenery import *

DATA = json.loads((ROOT / "data/profile.json").read_text(encoding="utf-8"))
DT = f'<pattern id="dt" width="2.2" height="2.2" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><circle cx="1.1" cy="1.1" r=".5" fill="{INK}"/></pattern>'
CALM = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
SOFT = "#A9BEEA"

def label(x, y, s, c, seed, size=19):
    """Angled lettered tag. Returns (markup, width)."""
    d, w = letter(s, size, .17, seed); w = round(w)+46
    return (f'<g transform="translate({f(x)} {f(y)})"><path d="M10 0H{w}L{w-10} {size*2}H0Z" fill="{INK}" stroke="{c}" stroke-width="3"/><path transform="translate(21 {size*.48:.1f})" d="{d}" fill="{CREAM}"/></g>'), w

def rays(x, y, flip=1, c=ORANGE):
    return f'<path transform="translate({x} {y}) scale({flip} 1)" d="M0 -22L34 -42L30 -34ZM4 -2L46 -8L44 0ZM0 18L34 34L28 38Z" fill="{c}"/>'

# ------------------------------------------------------------------ hero
def hero():
    W, H = 1280, 590; rng = random.Random(12)
    o = f'<defs>{DT}<clipPath id="r"><path d="M716 0H{W}V404L562 452Z"/></clipPath><clipPath id="l"><path d="M0 0H700L548 452L0 492Z"/></clipPath></defs><rect width="{W}" height="{H}" fill="{INK}"/>'
    # left: night sky and range
    o += '<g clip-path="url(#l)">' + halftone(0, 0, 720, 330, 11, lambda x, y: .95-(x*.55+y)/330, BLUE, .9) + halftone(300, 0, 720, 480, 11, lambda x, y: (x-420)/420-.1, DEEP, 1)
    o += halftone(0, 250, 660, 480, 9, lambda x, y: (y-260)/240, BLUE, .7)
    o += mountains(60, 640, 470, 70, 130, 21) + "".join(pine(x, 480-(x*.04), rng.uniform(46, 88), rng) for x in range(250, 600, 24)) + "</g>"
    # right: bright slope
    o += f'<g clip-path="url(#r)"><rect x="540" width="760" height="460" fill="{GLACIER}"/>' + halftone(540, 0, W, 330, 12, lambda x, y: (x-760)/600-y/420+.12, BLUE, .9)
    sun = "".join(poly([(1010, 170), (1010+900*math.cos(a), 170+900*math.sin(a)), (1010+900*math.cos(a+.06), 170+900*math.sin(a+.06))]) for a in (i*.349 for i in range(18)))
    o += f'<path d="{sun}" fill="{ICE}" opacity=".4"/>' + mountains(560, 1300, 400, 120, 230, 33, "#fff", GLACIER, BLUE)
    o += "".join(pine(x, 392-rng.uniform(0, 14), rng.uniform(60, 120), rng) for x in (612, 640, 676, 1176, 1216, 1254))
    o += f'<path d="M520 420Q800 330 1300 250V470H520Z" fill="{ICE}"/><path d="M520 440Q820 360 1300 300V470H520Z" fill="#fff"/>' + halftone(540, 330, W, 460, 9, lambda x, y: (y-340)/170*(1-abs(x-900)/700), GLACIER, .8)
    back = [(1010+i*17+rng.gauss(0, 14), 352-i*11+rng.gauss(0, 24), rng.uniform(14, 36)) for i in range(17)]
    o += spray(back, rng) + "</g>"
    o += f'<path d="M708 -6L554 452" stroke="{INK}" stroke-width="18"/><path d="M713 -6L559 452" stroke="{CREAM}" stroke-width="5"/><path d="M-10 495L{W+10} 403" stroke="{INK}" stroke-width="16"/><path d="M-10 493L{W+10} 401" stroke="{CREAM}" stroke-width="5"/>'
    # rider breaks out of the panel
    pose = dict(hip=(-9,4), sh=(9,-13), head=(19,-27), front=[(26,-3),(39,13)], back=[(-9,-22),(-25,-34)], kf=(22,5), kb=(-28,8), scarf=[(6,-19),(-12,-33),(-28,-25),(-45,-38),(-63,-30)], tilt=14)
    o += f'<g class="b"><g transform="translate(938 226) rotate(-17) scale(-4.1 4.1)">{rider(pose, 1.35, True)}</g></g>'
    front = [(770+i*25+rng.gauss(0, 9), 452-i*9.5+rng.gauss(0, 7), rng.uniform(10, 24)) for i in range(17)]
    o += spray(front, rng) + f'<path d="{flecks(690, 250, 860, 420, 26, rng)}{flecks(1080, 120, 1270, 330, 40, rng, 1.5, 9)}" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
    # lettering
    o += f'<g transform="rotate(-6 60 300)">'
    d, w = letter("MANAS VIGNESH VARMA", 25, .18, 17); k = 392/w
    o += f'<path d="M92 54H520L508 100H80Z" fill="{ORANGE}"/><path d="M84 46H514L502 92H72Z" fill="{CREAM}"/><path transform="translate(94 56) scale({k:.3f})" d="{d}" fill="{INK}"/>'
    d, w = letter("CODE THE", 88, .18, 25); o += f'<g transform="translate(104 118) scale({400/w:.3f})">{stamp(d, CREAM, BLUE, 5, 5)}</g>'
    d, w = letter("DOWNHILL", 120, .21, 14); o += f'<g transform="translate(64 226) scale({596/w:.3f})">{stamp(d, ORANGE, "#A8330A", 5, 6, 14)}</g>'
    o += f'<path d="{brush([(150,388),(340,376),(580,372)], 15, rng, .2)}" fill="{CREAM}"/><path d="{brush([(270,408),(400,399),(530,397)], 8, rng, .2)}" fill="{ORANGE}"/></g>'
    o += f'<path transform="translate(528 92)" d="M0 10L14 -32L20 -28ZM16 22L50 -10L54 -3ZM22 36L64 26L64 33Z" fill="{CREAM}"/>'
    o += "".join(pine(x, b, h, rng) for x, b, h in ((128, 500, 150), (24, 560, 290), (84, 574, 190), (1196, 566, 128), (1256, 580, 190), (1150, 576, 88)))
    # top-right comic issue stamp
    total_k = f"{DATA['total']:,}"
    o += f'<g transform="translate(1038 22) rotate(3)"><path d="M8 6H214L204 54H-2Z" fill="{ORANGE}"/><path d="M2 0H208L198 48H-8Z" fill="{INK}" stroke="{CREAM}" stroke-width="3"/>'
    o += text(100, 21, f"ISSUE #26 · {total_k} COMMITS", 13, MINT, 800, "middle") + text(100, 39, f"{DATA.get('original_repos', 45)} ORIGINAL REPOS SHIPPED", 11.5, CREAM, 700, "middle") + "</g>"
    # labels
    tags = [label(0, 0, s, c, 60+i, 20) for i, (s, c) in enumerate((("DEVELOPER", ORANGE), ("AI BUILDER", MINT), ("GAME DEV", ORANGE), ("OPEN SOURCE", GLACIER)))]
    x = (W-sum(w+22 for _, w in tags)+22)/2
    for m, w in tags: o += f'<g transform="translate({f(x)} 516)">{m}</g>'; x += w+22
    # subtle falling snow in hero
    for i in range(18):
        T = rng.choice((4.5, 6.0, 7.5)); sx = rng.uniform(30, W-30); dx = rng.uniform(-35, -10)
        o += f'<circle r="{f(rng.uniform(1.2, 2.4))}" cx="{f(sx)}" cy="-6" fill="#fff" opacity=".65"><animateTransform attributeName="transform" type="translate" values="0 0;{f(dx)} {H+12}" dur="{T:.2f}s" begin="-{rng.uniform(0, T):.2f}s" repeatCount="indefinite"/></circle>'
    save("hero.svg", W, H, o, "Manas Vignesh Varma. Code the Downhill. Developer, AI builder, game dev, open source.",
         "@keyframes b{0%,100%{transform:translateY(0)}50%{transform:translateY(-7px)}}.b{animation:b 3.2s ease-in-out infinite}" + CALM)

def week_stats():
    days = [d for w in DATA["weeks"] for d in w]
    active = sum(1 for d in days if d[2] > 0)
    best = max(days, key=lambda d: d[2]) if days else ["", 0, 0, 0]
    best_streak = cur = 0
    for d in days:
        if d[2] > 0: cur += 1; best_streak = max(best_streak, cur)
        else: cur = 0
    return active, best[2], best[0], best_streak

# ------------------------------------------------------------------ contribution slope
GX, GY, PITCH, CELL = 84, 152, 17.2, 14.2
D, STEP, RUN = 13.0, .05, 9.6
LEVEL = ["#183069", "#2166C4", "#49A9F2", "#8FD8F5", MINT]

def line_at(t):
    """The run: linked carves, one big air with a backflip, more carves. Returns x, y, rotation, pose, airborne."""
    g = lambda t: (-70+1190*t/RUN, GY+66+44*math.sin(2*math.pi*t/2.4-.6)*min(1, .55+t/6))
    j0, j1 = 4.0, 5.7; u = (t-j0)/(j1-j0); air = 0 < u < 1
    h = lambda t: 88*4*((t-j0)/(j1-j0))*(1-(t-j0)/(j1-j0)) if j0 < t < j1 else 0
    x, y = g(t); y -= h(t); a, b = g(t-.06), g(t+.06)
    r = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0]))*.62
    if u >= 1: r -= 360
    elif air: r -= 360*u*u*(3-2*u)
    return x, y, r, "grab" if .12 < u < .86 else "carve" if b[1]-a[1] > 2 else "glide", air

def anim(attr, values, times=None, discrete=False, kind=None):
    tag, typ = ("animateTransform", f' type="{kind}"') if kind else ("animate", "")
    k = ' keyTimes="' + ";".join(f"{t/D:.4f}".rstrip("0").rstrip(".") for t in times) + '"' if times else ""
    return f'<{tag} attributeName="{attr}"{typ} dur="{D:g}s" repeatCount="indefinite"{k}' + (' calcMode="discrete"' if discrete else "") + f' values="{";".join(values)}"/>'

def pulse(p, attr="opacity"):
    if p[0][0] > 0: p = [(0, p[0][1])] + p
    if p[-1][0] < D: p = p + [(D, p[-1][1])]
    return anim(attr, [f"{v:g}" for _, v in p], [t for t, _ in p])

def slope(name, moving=True):
    W, H = 1040, 392; rng = random.Random(9); weeks = DATA["weeks"]
    frame = "M26 16L1032 10L1012 374L8 382Z"
    o = f'<defs><rect id="c" width="{CELL}" height="{CELL}" rx="2.4"/><clipPath id="v"><path d="{frame}"/></clipPath>' + "".join(f'<g id="{p}">{rider(p, 2.6)}</g>' for p in RIDES)
    o += f'</defs><rect width="{W}" height="{H}" fill="{INK}"/><g clip-path="url(#v)"><rect width="{W}" height="{H}" fill="#0D1640"/>'
    o += halftone(480, 8, W, 130, 9, lambda x, y: (x-540)/620*(1-(y-8)/150), BLUE, .8)
    o += f'<g>{mountains(560, 1060, 124, 34, 66, 5)}</g>' + f'<path d="M520 124H1040V132H520Z" fill="#0D1640"/>'
    o += mountains(-20, 330, 392, 44, 78, 8) + f'<path d="M-10 392V366Q300 322 620 352T1050 322V392Z" fill="{ICE}"/><path d="M-10 392V378Q320 338 640 364T1050 340V392Z" fill="#fff"/>' + halftone(0, 330, W, 392, 8, lambda x, y: (y-346)/60*.7, GLACIER, .75)
    d, w = letter("CONTRIBUTION SLOPE", 40, .18, 31)
    o += f'<g transform="translate(62 46) rotate(-2) scale({440/w:.3f})">{stamp(d, CREAM, BLUE, 3, 3)}</g><path d="{brush([(150,103),(320,96),(500,91)], 6, rng, .25)}" fill="{ORANGE}"/>'
    months = [wk[0][0][:7] for wk in weeks]
    for i, m in enumerate(months):
        if (i == 0 or m != months[i-1]) and months[i:i+3] == [m]*3: o += text(f(GX+i*PITCH), GY-11, dt.date.fromisoformat(m+"-01").strftime("%b"), 15, CREAM)
    for r, n in enumerate(("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")): o += text(GX-10, f(GY+r*PITCH+12), n, 12.5, SOFT, 500, "end")
    grid = [(GX+i*PITCH, GY+d[1]*PITCH, d[3]) for i, wk in enumerate(weeks) for d in wk]
    o += "".join(f'<use href="#c" x="{f(x)}" y="{f(y)}" fill="{LEVEL[l]}"/>' for x, y, l in grid)
    by = GY+7*PITCH+28
    active, peak, _, streak = week_stats()
    o += f'<text x="{GX}" y="{f(by)}" font-family="{SANS}" font-size="15.5" fill="{CREAM}"><tspan font-size="22" font-weight="800" fill="{MINT}">{DATA["total"]:,}</tspan> contributions · <tspan font-weight="700" fill="{ORANGE}">{active}</tspan> active days · <tspan font-weight="700" fill="{GLACIER}">{peak}</tspan> peak day · <tspan font-weight="700" fill="{MINT}">{streak}d</tspan> streak</text>'
    o += text(836, f(by), "Less", 14, CREAM, 500, "end") + "".join(f'<use href="#c" x="{846+i*19}" y="{f(by-12)}" fill="{c}"/>' for i, c in enumerate(LEVEL)) + text(946, f(by), "More", 14, CREAM)
    edge = f'</g><path d="{frame}" fill="none" stroke="{CREAM}" stroke-width="4" stroke-linejoin="round"/>'
    n = round(D/STEP); S = [line_at(min(i*STEP, RUN)) for i in range(n+1)]
    foot = lambda s: (s[0]-30*SC*math.sin(math.radians(s[2])), s[1]+30*SC*math.cos(math.radians(s[2])))
    pts = [foot(s) for s in S]; R = round(RUN/STEP); lab = f'Contribution Slope: {DATA["total"]} contributions in the last year'
    air = [i for i in range(R) if S[i][4]]; runs = [(0, air[0]), (air[-1]+1, R)]
    if not moving:
        k = round(6.6/STEP); s = S[k]; tr = "M"+"L".join(f"{f(x)} {f(y)}" for x, y in pts[runs[1][0]:k+1])
        o += f'<path d="{tr}" fill="none" stroke="{GLACIER}" stroke-width="9" stroke-linecap="round" opacity=".7"/><path d="{tr}" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
        o += spray([(pts[k-j][0]+rng.gauss(-4, 4), pts[k-j][1]-rng.uniform(0, 9), 8-j*.5) for j in range(1, 13)], rng, 3)
        o += f'<g transform="translate({f(s[0])} {f(s[1])}) rotate({f(s[2])}) scale({SC})"><use href="#{s[3]}"/></g>' + edge
        return save(name, W, H, o, lab)
    # squares turn to fresh powder as the rider passes
    for x, y, l in grid:
        q = [math.hypot(a-x-7, b-y-7) for a, b in pts[:R]]; j = min(range(R), key=q.__getitem__)
        if q[j] < 25: t = max(.1, j*STEP); o += f'<use href="#c" x="{f(x)}" y="{f(y)}" fill="{"#fff" if l else GLACIER}" opacity="0">{pulse([(t-.06, 0), (t+.06, .95), (min(D-.02, t+1.5), 0)])}</use>'
    # carved snow trail: grows behind the board, then melts from the far end
    for a, b in runs:
        P = pts[a:b]; cum = [0]
        for p, q in zip(P, P[1:]): cum.append(cum[-1]+math.dist(p, q))
        L = lambda i: cum[max(0, min(len(cum)-1, i-a))]
        dash = [f"0 {f(L(i-52))} {f(max(0, L(i)-L(i-52)))} 9999" if a < i < b+52 else "0 0 0 9999" for i in range(0, n+1, 2)]
        dd = "M"+"L".join(f"{f(x)} {f(y)}" for x, y in P); tr = anim("stroke-dasharray", dash)
        for c, w_, op in ((INK, 12, .55), (GLACIER, 8, .9), ("#fff", 4.5, 1)): o += f'<path d="{dd}" fill="none" stroke="{c}" stroke-width="{w_}" opacity="{op}" stroke-dasharray="0 0 0 9999">{tr}</path>'
    # powder thrown off the board, with bursts at take-off and landing
    for i in range(2, R, 2):
        if S[i][4]: continue
        m = 7 if i in (air[0]-1, air[0]-2, air[-1]+1, air[-1]+2) else 1 + (S[i][3] == "carve")
        x, y = pts[i]; t = i*STEP
        for _ in range(m):
            r = rng.uniform(2, 5.5) if m < 7 else rng.uniform(4, 9); dx, dy = -rng.uniform(4, 34), -rng.uniform(6, 34); e = min(D-.02, t+rng.uniform(.45, .9))
            k = [0, t-.01, t, e, D]
            o += f'<circle r="{f(r)}" cx="{f(x-8)}" cy="{f(y-2)}" fill="{rng.choice(("#fff", "#fff", ICE))}" opacity="0">{anim("opacity", ["0", "0", "1", "0", "0"], k)}{anim("cx", [f(x-8), f(x-8), f(x-8), f(x+dx), f(x+dx)], k)}{anim("cy", [f(y-2), f(y-2), f(y-2), f(y+dy), f(y+dy)], k)}</circle>'
    # rider
    ks = [0]+[i for i in range(1, n) if S[i][3] != S[i-1][3]]
    o += "<g>" + anim("transform", [f"{f(s[0])} {f(s[1])}" for s in S], kind="translate") + "<g>" + anim("transform", [f(s[2]) for s in S], kind="rotate") + f'<g transform="scale({SC})">'
    for p in RIDES: o += f'<g opacity="{int(S[0][3] == p)}"><use href="#{p}"/>{anim("opacity", [str(int(S[i][3] == p)) for i in ks], [i*STEP for i in ks], True)}</g>'
    o += "</g></g></g>"
    # falling snow, each flake loops a whole number of times
    for i in range(34):
        T = rng.choice((D/2, D/3)); x = rng.uniform(20, 1020); dx = rng.uniform(-50, -10)
        o += f'<circle r="{f(rng.uniform(1, 2.6))}" cx="{f(x)}" cy="-6" fill="#fff" opacity=".75"><animateTransform attributeName="transform" type="translate" values="0 0;{f(dx)} 410" dur="{T:.3f}s" begin="-{rng.uniform(0, T):.2f}s" repeatCount="indefinite"/></circle>'
    save(name, W, H, o+edge, lab+", with a snowboarder carving across the calendar")

SC = .72

# ------------------------------------------------------------------ headings and project panels
def heading(name, s, seed, art):
    W, H = 1040, 128; rng = random.Random(seed); d, w = letter(s, 44, .19, seed); tw = min(520, w*1.02); k = tw/w; x = (W-tw)/2
    o = f'<rect width="{W}" height="{H}" fill="{INK}"/>' + halftone(0, 0, W, H, 9, lambda a, b: abs(a-520)/620*(b/150), BLUE, .75) + art(rng)
    o += f'<path d="M{f(x-34)} 22H{f(x+tw+52)}L{f(x+tw+30)} 102H{f(x-56)}Z" fill="{INK}" stroke="{ORANGE}" stroke-width="5"/><g transform="translate({f(x)} 38) scale({k:.3f})">{stamp(d, CREAM, BLUE, 3, 3)}</g>'
    save(name, W, H, o + rays(round(x-64), 62, -1) + rays(round(x+tw+60), 62), s.title())

def range_sides(rng):
    return mountains(-60, 250, 128, 46, 92, 41) + mountains(800, 1080, 128, 50, 96, 44) + "".join(pine(x, 128, rng.uniform(40, 76), rng) for x in (14, 44, 1000, 1028))

def lifts(rng):
    cab = "".join(f'<path d="M{x} {y}v16" stroke="{CREAM}" stroke-width="2"/><rect x="{x-17}" y="{y+16}" width="34" height="26" rx="6" fill="{c}" stroke="{INK}" stroke-width="3"/><path d="M{x-11} {y+21}h9v9h-9ZM{x+2} {y+21}h9v9h-9Z" fill="{ICE}"/>' for x, y, c in ((90, 54, ORANGE), (200, 45, MINT), (842, 20, MINT), (960, 10, ORANGE)))
    return mountains(-60, 260, 128, 30, 60, 47) + mountains(790, 1080, 128, 30, 64, 48) + f'<path d="M-10 62L1050 2" stroke="{CREAM}" stroke-width="2.5"/>' + cab

S_ = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'

def burst(cx, cy, r, rng, c, n=14, k=.5):
    return f'<path d="{poly([(cx+math.cos(i*math.pi/n)*(r if i % 2 else r*k)*rng.uniform(.85, 1.15), cy+math.sin(i*math.pi/n)*(r if i % 2 else r*k)*rng.uniform(.85, 1.15)) for i in range(2*n)])}" fill="{c}" {S_}/>'

def art_pen(W, H, rng):
    pen = lambda c, c2: f'<path d="M-96-12H40L52-9V9L40 12H-96C-104 12-104-12-96-12Z" fill="{c}" {S_}/><path d="M52-9L78-3V3L52 9Z" fill="{CREAM}" {S_}/><path d="M78-2L88 0L78 2Z" fill="{INK}"/><path d="M-96-12H-40V12H-96C-104 12-104-12-96-12Z" fill="{c2}" {S_}/><path d="M-92-16H-34V-11H-92Z" fill="{CREAM}" stroke="{INK}" stroke-width="2.5"/><path d="M-30-6H36" stroke="#fff" stroke-width="3" opacity=".7"/>'
    ln = "".join(poly([(W/2+math.cos(a)*70, 178+math.sin(a)*70), (W/2+math.cos(a)*330, 178+math.sin(a)*330), (W/2+math.cos(a+.07)*330, 178+math.sin(a+.07)*330)]) for a in (i*.262 for i in range(24)))
    desk = f'<path d="M0 236H{W}V{H}H0Z" fill="#8A4B22"/><path d="M0 236H{W}M0 262H{W}M90 236L60 {H}M250 236L276 {H}" stroke="{INK}" stroke-width="3"/>'
    paper = f'<path d="M26 226L96 214L104 268L36 276Z" fill="{CREAM}" {S_}/><path d="M44 238L86 231M46 248L88 241M48 258L76 254" stroke="{BLUE}" stroke-width="2.5"/>'
    return f'<path d="{ln}" fill="{GLACIER}" opacity=".75"/>{desk}{paper}{burst(W/2, 196, 62, rng, ORANGE)}{burst(W/2, 196, 34, rng, CREAM)}<g transform="translate({W/2-76} 146) rotate(34)">{pen(BLUE, DEEP)}</g><g transform="translate({W/2+76} 146) scale(-1 1) rotate(34)">{pen("#E0431B", ORANGE)}</g>'

def art_manas(W, H, rng):
    P = [(70, 152, 24, MINT), (172, 124, 27, ORANGE), (278, 150, 24, GLACIER), (106, 232, 27, ORANGE), (222, 228, 29, MINT), (288, 246, 20, CREAM)]
    link = "".join(f"M{P[a][0]} {P[a][1]}L{P[b][0]} {P[b][1]}" for a, b in ((0,1),(1,2),(0,3),(1,3),(1,4),(2,4),(3,4),(4,5),(2,5),(0,4)))
    o = halftone(0, 60, W, H, 10, lambda x, y: .7-math.hypot(x-W/2, y-190)/260, "#1C7C86", .9) + f'<path d="{link}" stroke="{INK}" stroke-width="9"/><path d="{link}" stroke="{MINT}" stroke-width="3.5" stroke-dasharray="9 6"/>'
    for i, (x, y, r, c) in enumerate(P):
        hair = ("M-13-3C-16-20 16-20 13-3C8-10-6-10-13-3Z", "M-14 5C-19-22 19-22 14 5C12-8-8-8-14 5Z", "M-12-4L-14-14L-5-11L0-18L6-11L14-14L12-4Z")[i % 3]
        o += f'<g transform="translate({x} {y}) scale({r/24:.2f})"><circle r="25" fill="{c}" {S_}/><path d="M-19 16C-14 6 14 6 19 16C10 27-10 27-19 16Z" fill="{DEEP}"/><circle cy="-2" r="11.5" fill="{(SKIN, "#E3A873", SKIN_S)[i % 3]}" stroke="{INK}" stroke-width="2.5"/><path d="{hair}" fill="{INK}"/><path d="M-4-1v2M4-1v2M-3 5Q0 7 3 5" stroke="{INK}" stroke-width="2" stroke-linecap="round" fill="none"/></g>'
    bub = lambda x, y, c, t: f'<g transform="translate({x} {y})"><path d="M0 0H44V26H20L12 35L12 26H0Z" fill="{c}" {S_}/>{t}</g>'
    return o + bub(190, 72, CREAM, f'<path d="M9 9H35M9 17H27" stroke="{INK}" stroke-width="3"/>') + bub(34, 92, CREAM, f'<path d="M22 6C27 10 27 14 22 20C17 14 17 10 22 6Z" fill="{ORANGE}"/>') + bub(262, 92, CREAM, f'<path d="M22 5V14M22 19V20" stroke="{ORANGE}" stroke-width="4" stroke-linecap="round"/>')

def art_vaak(W, H, rng):
    wave = "M150 190" + "".join(f"L{150+i*6} {190-(1 if i % 2 else -1)*abs(math.sin(i*.55))*46*math.exp(-((i-9)/8)**2):.0f}" for i in range(1, 19)) + "L262 190"
    o = halftone(0, 60, W, H, 10, lambda x, y: .85-math.hypot(x-92, y-180)/190, BLUE, .9)
    o += "".join(f'<path d="M{92+r*.8:.0f} {180-r*.7:.0f}A{r} {r} 0 0 1 {92+r*.8:.0f} {180+r*.7:.0f}" fill="none" stroke="{MINT}" stroke-width="4" opacity="{op}"/>' for r, op in ((62, 1), (82, .6)))
    o += f'<path d="M92 246V276M62 278H122" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M92 240V276M62 278H122" stroke="{CREAM}" stroke-width="8" stroke-linecap="round"/><path d="M50 172V190C50 246 134 246 134 190V172" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/><path d="M50 172V190C50 246 134 246 134 190V172" fill="none" stroke="{CREAM}" stroke-width="8" stroke-linecap="round"/>'
    o += f'<rect x="64" y="104" width="56" height="112" rx="28" fill="{ORANGE}" {S_}/><path d="M70 136H114M66 152H118M66 168H118" stroke="{INK}" stroke-width="4"/><path d="M74 124C76 114 84 110 92 110" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += f'<path d="{wave}" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/><path d="{wave}" fill="none" stroke="{MINT}" stroke-width="4.5" stroke-linejoin="round"/>'
    o += f'<path d="M190 88H308V140H244L230 156L230 140H190Z" fill="{CREAM}" {S_}/>' + text(249, 123, "Speak", 25, INK, 800, "middle")
    return o + f'<path d="M178 226H308V284H178Z" fill="{INK}" stroke="{CREAM}" stroke-width="4"/><path d="M190 243H250M258 243H296M190 257H276M190 271H230" stroke="{MINT}" stroke-width="6"/><path d="M238 271H268" stroke="{ORANGE}" stroke-width="6"/>'

def art_pralaya(W, H, rng):
    o = f'<rect width="{W}" height="{H}" fill="{DEEP}"/>' + halftone(0, 40, W, 230, 10, lambda x, y: .85-math.hypot(x-230, y-130)/170, BLUE, .9)
    px = "".join(f"M{x} {y}h10v10h-10Z" for x in range(150, 310, 10) for y in range(54, 214, 10) if math.hypot(x+5-230, y+5-134) < 66)
    cr = "".join(f"M{x} {y}h10v10h-10Z" for x, y in ((200, 104), (210, 104), (200, 114), (250, 94), (260, 154), (250, 154), (260, 144), (220, 164)))
    o += f'<path d="{px}" fill="{ORANGE}"/><path d="{cr}" fill="#C94E0C"/>' + "".join(f'<path d="M{rng.randint(1, 33)*10} {rng.randint(6, 13)*10}h4v4h-4Z" fill="{CREAM}"/>' for _ in range(16))
    for y, c, a, ph in ((196, BLUE, 17, 0), (222, GLACIER, 15, 2), (250, BLUE, 13, 4), (276, DEEP, 10, 1)):
        top = [(x, y+a*round(math.sin(x/34+ph)*3)/3) for x in range(0, int(W)+11, 10)]
        st = "".join(f"V{f(b)}H{x+10}" for x, b in top); o += f'<path d="M0 {H}V{f(top[0][1])}{st}V{H}Z" fill="{c}" stroke="{INK}" stroke-width="3"/><path d="M0 {f(top[0][1]+2)}{"".join(f"V{f(b+2)}H{x+10}" for x, b in top)}" fill="none" stroke="{CREAM}" stroke-width="3.5"/>'
        if y == 222: o += f'<path d="M58 210C80 238 140 240 170 204C150 216 84 220 58 210Z" fill="{MINT}" {S_}/><path d="M104 214V186C104 174 124 174 124 186V214Z" fill="{CREAM}" {S_}/><circle cx="114" cy="168" r="9" fill="{SKIN}" stroke="{INK}" stroke-width="3"/><path d="M106 162C106 152 122 152 122 162ZM108 172C110 186 118 186 120 172Z" fill="{INK}"/><path d="M134 216V150" stroke="{INK}" stroke-width="5"/>'
    return o

def art_jugaad(W, H, rng):
    wheel = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{INK}" stroke-width="13"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{CREAM}" stroke-width="5"/><path d="{"".join(f"M{x} {y}L{f(x+math.cos(a)*r)} {f(y+math.sin(a)*r)}" for a in (i*.628 for i in range(10)))}" stroke="{ICE}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="6" fill="{ORANGE}" stroke="{INK}" stroke-width="3"/>'
    o = halftone(0, 50, W, 250, 10, lambda x, y: (x-100)/300-(y-120)/400, "#1C7C86", .9) + f'<path d="M0 {H}V262L{W} 236V{H}Z" fill="{DEEP}"/><path d="M0 262L{W} 236" stroke="{CREAM}" stroke-width="4"/>'
    o += f'<g transform="rotate(-4 170 220)"><path d="M58 194H284V210H58Z" fill="#B8733A" {S_}/><path d="M80 202H150M176 202H262" stroke="{INK}" stroke-width="2"/>{wheel(98, 224, 33)}{wheel(248, 224, 33)}'
    o += f'<path d="M92 194V122" stroke="{INK}" stroke-width="13"/><path d="M92 194V122" stroke="{MINT}" stroke-width="6"/><circle cx="92" cy="112" r="38" fill="{INK}" stroke="{CREAM}" stroke-width="4"/>' + "".join(f'<path transform="rotate({a} 92 112)" d="M92 112C80 98 84 80 98 80C108 90 104 104 92 112Z" fill="{GLACIER}"/>' for a in (0, 90, 180, 270)) + f'<circle cx="92" cy="112" r="6" fill="{ORANGE}"/>'
    o += f'<path d="M166 194V146C166 136 176 136 176 126V114H196V126C196 136 206 136 206 146V194Z" fill="{MINT}" {S_}/><path d="M174 104H198V116H174Z" fill="{ORANGE}" {S_}/><path d="M166 156H206V176H166Z" fill="{CREAM}" stroke="{INK}" stroke-width="3"/><path d="M224 194V112L288 130L224 152" fill="{ORANGE}" {S_}/><path d="M92 160Q160 176 224 150" fill="none" stroke="{CREAM}" stroke-width="3"/></g>'
    return o + f'<path d="M14 112H42M6 134H36M18 156H40" stroke="{CREAM}" stroke-width="4" stroke-linecap="round"/>'

def art_beenhere(W, H, rng):
    o = halftone(0, 50, W, H, 10, lambda x, y: .8-math.hypot(x-180, y-190)/230, BLUE, .9) + f'<path d="M20 110L120 92L220 112L322 92V268L220 288L120 268L20 286Z" fill="{CREAM}" {S_}/><path d="M120 92V268M220 112V288" stroke="{INK}" stroke-width="2.5"/>'
    o += f'<path d="M36 250C70 190 96 250 128 206S190 150 214 176S270 150 300 118" fill="none" stroke="{ORANGE}" stroke-width="5" stroke-dasharray="11 8"/><path d="M128 206L96 140M214 176L250 250" fill="none" stroke="{BLUE}" stroke-width="4" stroke-dasharray="7 7"/>'
    pin = lambda x, y, c: f'<path d="M{x} {y}C{x-22} {y-28} {x-14} {y-46} {x} {y-46}C{x+14} {y-46} {x+22} {y-28} {x} {y}Z" fill="{c}" stroke="{INK}" stroke-width="3.5"/><circle cx="{x}" cy="{y-30}" r="6" fill="{CREAM}"/>'
    o += pin(96, 142, GLACIER) + pin(300, 120, ORANGE) + pin(252, 254, MINT)
    return o + f'<g transform="translate(168 204)"><circle r="50" fill="{INK}" stroke="{CREAM}" stroke-width="5"/><circle r="40" fill="{DEEP}"/><path d="M0-34V-28M0 28V34M-34 0H-28M28 0H34" stroke="{CREAM}" stroke-width="4"/><g transform="rotate(38)"><path d="M0-33L9 0H-9Z" fill="{ORANGE}" {S_}/><path d="M0 33L9 0H-9Z" fill="{ICE}" {S_}/></g><circle r="5" fill="{CREAM}"/></g>'

PANELS = [("pen-fight", "PEN FIGHT", "ANDROID + ROBLOX", art_pen, BLUE), ("manas", "MANAS", "MULTI-AGENT AI", art_manas, DEEP), ("vaak", "VAAK", "LIVE CAPTIONS", art_vaak, "#123A78"),
          ("pralaya", "PRALAYA", "PIXEL ADVENTURE", art_pralaya, DEEP), ("jugaad", "JUGAAD", "GODOT PHYSICS", art_jugaad, "#16456B"), ("beenhere", "BEENHERE", "AGENT SKILL", art_beenhere, DEEP)]

def panels():
    for i, (name, title, tag, art, bg) in enumerate(PANELS):
        c = i % 3; W = (353.6, 343.2, 343.2)[c]; H = 312; rng = random.Random(70+i); s = 13
        # neighbours lean the same way, so the gutters read as slanted comic panel breaks
        x0, x1 = (16 if c == 0 else 8), (W-16 if c == 2 else W-8)
        q = [(x0+(0 if c == 0 else s), 8), (x1+(0 if c == 2 else s)-(0 if c == 2 else s), 8), (x1-(0 if c == 2 else s), H-8), (x0, H-8)]
        o = f'<defs><clipPath id="k"><path d="{poly(q)}"/></clipPath></defs><rect width="{W}" height="{H}" fill="{INK}"/><g clip-path="url(#k)"><rect width="{W}" height="{H}" fill="{bg}"/>{art(W, H, rng)}</g><path d="{poly(q)}" fill="none" stroke="{CREAM}" stroke-width="4.5" stroke-linejoin="round"/>'
        d, w = letter(title, 32, .19, 80+i); x = q[0][0]+4
        o += f'<g transform="rotate(-4 {f(x)} 40)"><path d="M{f(x+6)} 20H{f(x+w+42)}L{f(x+w+26)} 72H{f(x-4)}Z" fill="{ORANGE}"/><path d="M{f(x+2)} 14H{f(x+w+36)}L{f(x+w+20)} 66H{f(x-8)}Z" fill="{CREAM}" stroke="{INK}" stroke-width="3"/><path transform="translate({f(x+12)} 24)" d="{d}" fill="{INK}"/></g>'
        tw = len(tag)*8.6+26; tx = W-tw-22
        o += f'<g transform="translate({f(tx)} 270)"><path d="M8 0H{f(tw)}L{f(tw-8)} 26H0Z" fill="{INK}" stroke="{MINT}" stroke-width="2.5"/>' + text(tw/2, 17.5, tag, 11.5, MINT, 800, "middle") + "</g>"
        save(f"projects/{name}.svg", W, H, o, f"{title.title()} comic panel")

# ------------------------------------------------------------------ tech stack and footer
STACK = [("LANGUAGES", ORANGE, ["TypeScript, Python, C", "GDScript, C#, Luau", "Rust, Dart, Java"]), ("FRONTEND", MINT, ["React, Vite", "Tailwind CSS, Three.js", "Flutter"]), ("BACKEND", GLACIER, ["Node.js, Express, FastAPI", "Supabase, PostgreSQL", "Firebase, SQLite"]),
         ("AI AND ML", MINT, ["Gemini API", "Multi-agent simulation", "NumPy, pandas"]), ("GAME DEV", ORANGE, ["Godot, Unity", "Phaser, Roblox"]), ("TOOLS", GLACIER, ["Git, GitHub Actions", "Docker, Cloudflare", "Electron, Tauri"])]

def stack():
    W, H = 1040, 372; rng = random.Random(6)
    o = f'<rect width="{W}" height="{H}" fill="{INK}"/>' + halftone(0, 0, W, H, 10, lambda x, y: (y-60)/380, BLUE, .65) + mountains(-60, 1080, 372, 60, 140, 52)
    for i, (t, c, ls) in enumerate(STACK):
        x, y = 26+(i % 3)*334, 12+(i//3)*178; d, w = letter(t, 27, .18, 90+i)
        o += f'<g transform="translate({x} {y})"><path d="M20 8H326L312 170H6Z" fill="{c}"/><path d="M14 2H318L304 162H0Z" fill="#0D1640" stroke="{CREAM}" stroke-width="3"/><path transform="translate(26 18)" d="{d}" fill="{c}"/><path d="{brush([(24,57),(24+w*.5,55),(28+w,53)], 4, rng, .3, False)}" fill="{CREAM}"/>'
        o += "".join(text(24, 85+k*27, l, 20, CREAM, 600) for k, l in enumerate(ls)) + "</g>"
    save("stack.svg", W, H, o, "Tech stack. " + ". ".join(f"{t.capitalize()}: {', '.join(l)}" for t, _, l in STACK))

def footer():
    W, H = 1280, 360; rng = random.Random(15)
    o = f'<defs>{DT}</defs><rect width="{W}" height="{H}" fill="{INK}"/>' + halftone(0, 0, W, 300, 11, lambda x, y: (y-30)/330, BLUE, .85)
    o += f'<circle cx="930" cy="112" r="62" fill="{ORANGE}"/>' + halftone(868, 50, 992, 174, 9, lambda x, y: (y-80)/100 if math.hypot(x-930, y-112) < 56 else 0, "#C9460C", .9)
    o += mountains(-80, 1340, 300, 90, 190, 61) + f'<path d="M-10 {H}V290Q300 236 660 276T1290 246V{H}Z" fill="{ICE}"/><path d="M-10 {H}V312Q330 262 700 300T1290 274V{H}Z" fill="#fff"/>' + halftone(0, 270, W, H, 9, lambda x, y: (y-276)/110, GLACIER, .75)
    # lodge with lit windows
    o += f'<g transform="translate(1010 168)"><path d="M8 52H176V116H8Z" fill="#7A3E1E" {S_}/><path d="M8 68H176M8 84H176M8 100H176" stroke="{INK}" stroke-width="2"/><path d="M138 22V-10H158V34Z" fill="#57617F" {S_}/><path d="M-14 58L92-10L198 58L186 66L92 8L-2 66Z" fill="#fff" {S_}/><path d="M28 70h34v26h-34ZM122 70h34v26h-34Z" fill="#FFD36B" {S_}/><path d="M45 70v26M139 70v26" stroke="{INK}" stroke-width="3"/><path d="M78 70h28v46H78Z" fill="{DEEP}" {S_}/><g class="s"><circle cx="152" cy="-26" r="9" fill="{ICE}"/><circle cx="162" cy="-44" r="12" fill="{ICE}"/><circle cx="178" cy="-66" r="15" fill="{ICE}" opacity=".7"/></g></g>'
    o += "".join(pine(x, b, h, rng) for x, b, h in ((40, 320, 190), (104, 330, 130), (940, 296, 120), (1232, 318, 180), (640, 290, 70), (672, 292, 96)))
    tr = "M1010 290C900 300 880 262 760 284S620 330 520 306"
    o += f'<path d="{tr}" fill="none" stroke="{GLACIER}" stroke-width="9"/><path d="{tr}" fill="none" stroke="{INK}" stroke-width="2"/>'
    o += f'<g transform="translate(448 236) rotate(-6) scale(-1.75 1.75)">{rider("glide", 1.8, True)}</g>' + spray([(505+i*11, 300-rng.uniform(0, 16), rng.uniform(5, 14)) for i in range(9)], rng, 4)
    d, w = letter("SEE YOU AT THE BOTTOM", 42, .17, 99)
    o += f'<g transform="translate(150 62) rotate(-4) scale({560/w:.3f})">{stamp(d, CREAM, "#A8330A", 4, 4, 9)}</g><path d="{brush([(330,112),(520,98),(700,88)], 8, rng, .25)}" fill="{ORANGE}"/><path d="{flecks(0, 0, W, 260, 70, rng, 1, 3.5)}" fill="#fff"/>'
    save("footer.svg", W, H, o, "See you at the bottom. The snowboarder rides home past a lodge at sunset.", "@keyframes s{0%,100%{transform:translate(0,0)}50%{transform:translate(6px,-6px)}}.s{animation:s 5s ease-in-out infinite}" + CALM)

def telemetry():
    W, H = 1040, 144; rng = random.Random(21)
    active, peak, peak_date, streak = week_stats()
    cards = [
        ("COMMITS", f"{DATA['total']:,}", "LAST 12 MONTHS", MINT, ORANGE),
        ("SHIPPED", f"{DATA.get('original_repos', 45)}", f"{DATA.get('public_repos', 51)} PUBLIC REPOS", ORANGE, MINT),
        ("PEAK DAY", f"{peak}", f"ON {peak_date}" if peak_date else "SINGLE DAY HIGH", GLACIER, CREAM),
        ("BEST RUN", f"{streak}D", f"{active} ACTIVE DAYS", MINT, GLACIER),
    ]
    o = f'<rect width="{W}" height="{H}" fill="{INK}"/>' + halftone(0, 0, W, H, 10, lambda x, y: (y-10)/150, BLUE, .5)
    for i, (lbl, val, sub, c, c2) in enumerate(cards):
        x = 24 + i * 250
        o += f'<g transform="translate({x} 14)"><path d="M16 6H242L230 116H4Z" fill="{c}"/><path d="M10 0H236L224 110H-2Z" fill="#0D1640" stroke="{CREAM}" stroke-width="3"/>'
        d, w = letter(val, 40, .2, 100+i)
        o += f'<g transform="translate(22 34) scale({min(1.0, 150/max(w,1)):.3f})">{stamp(d, CREAM, BLUE, 3, 3)}</g>'
        o += text(22, 24, lbl, 12.5, c, 800) + text(20, 96, sub, 12, c2, 700) + "</g>"
    save("telemetry.svg", W, H, o, f"Stats: {DATA['total']} commits, {DATA.get('original_repos', 45)} original repos, {peak} peak day commits, {streak} day streak.")

def follow_cta():
    W, H = 1040, 112; rng = random.Random(22)
    o = f'<rect width="{W}" height="{H}" fill="{INK}"/>' + halftone(0, 0, W, H, 9, lambda x, y: (x-120)/920, BLUE, .75)
    o += f'<path d="M18 12H1026L1014 100H6Z" fill="#0D1640" stroke="{ORANGE}" stroke-width="4"/>'
    d, w = letter("FOLLOW THE RUN", 32, .19, 44)
    o += f'<g transform="translate(40 24) scale({min(1.0, 440/max(w,1)):.3f})">{stamp(d, CREAM, BLUE, 3, 3)}</g>'
    o += text(42, 82, "GAMES, MULTI-AGENT AI & OPEN-SOURCE TOOLS — DAILY SHIPS ON THE SLOPE", 13.5, MINT, 700)
    # clickable-looking comic CTA button
    o += f'<g class="p" transform="translate(650 22)"><path d="M14 6H342L330 70H2Z" fill="{INK}"/><path d="M8 0H336L324 64H-4Z" fill="{ORANGE}" stroke="{CREAM}" stroke-width="3.5"/>'
    o += text(166, 30, "+ FOLLOW @MANASVIGNESH", 18, INK, 900, "middle") + text(164, 50, "STAR REPOS & JOIN THE BUILD", 11.5, CREAM, 800, "middle") + "</g>"
    o += rays(628, 54, -1, MINT)
    save("follow-cta.svg", W, H, o, "Follow @manasvignesh on GitHub for games, multi-agent AI, and open-source tools.",
         "@keyframes p{0%,100%{transform:translate(650px,22px)}50%{transform:translate(650px,19px)}}.p{animation:p 2.4s ease-in-out infinite}" + CALM)

if __name__ == "__main__":
    hero(); telemetry(); follow_cta(); slope("contribution-slope.svg"); slope("contribution-slope-static.svg", False)
    heading("heading-projects.svg", "FEATURED PROJECTS", 35, range_sides); panels()
    heading("heading-stack.svg", "TECH STACK", 36, lifts); stack(); footer()
