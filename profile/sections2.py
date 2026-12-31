from sections import *


def tinkreel(theme, phone=False):
    W, H = (400, 548) if phone else (880, 440); s = Strip('tinkreel', W, H, theme, phone); bot = load('robot.json'); g = 6.1 if phone else 8.1; ox, oy = (24, 214) if phone else (-62, -14); B = 18
    P = {}
    for x, y, k, v in bot['d']:
        if k == 2 and y > 34 or x > 43 and y > 36: continue
        if k == 2 and 20 < y < 34: k = 0
        P.setdefault((k, v // 2 if k == 1 else 0, int((x * .055 + y * .03) % 1 * B)), []).append((ox + x * g + g / 2, oy + y * g + g / 2))
    white = '#ffffff' if s.dark else '#7f8ba1'; s.style('.bob{animation:bob 5s ease-in-out infinite}@keyframes bob{0%,100%{transform:translateY(-5px)}50%{transform:translateY(7px)}}').add('<g class="bob">')
    for v in range(5):
        a, b = g * (.30 + .14 * v), g * (.42 + .145 * v); s.waves(f'r{v}_', B, 4.2, f'stroke-width:{a:.2f}px', f'stroke-width:{b:.2f}px')
    for (k, v, w), pts in P.items(): s.dots(pts, {0: 'dim', 1: white, 2: 'mint'}[k], g * (.13 if k == 0 else .36), f'r{v}_{w}' if k == 1 else '')
    ex, ey = ox + 25.4 * g, oy + 27.6 * g; eye = [(i, j) for i in range(-2, 3) for j in range(-3, 4) if not (abs(i) == 2 and abs(j) == 3)]
    s.style('.eye{transform-box:fill-box;transform-origin:center;animation:eye 4.6s infinite}@keyframes eye{0%,91%,100%{transform:scaleY(1)}95%{transform:scaleY(.08)}}.look{animation:look 9.2s ease-in-out infinite}@keyframes look{0%,30%,100%{transform:translateX(0)}38%,60%{transform:translateX(' + n(g * 2.4) + 'px)}70%,88%{transform:translateX(' + n(-g * 2) + 'px)}}').add('<g class="look">')
    for dx in (0, 11.5): s.add('<g class="eye">').dots([(ex + (dx + i * .92) * g, ey + j * .92 * g) for i, j in eye], 'mint', g * .45).add('</g>')
    s.dots([(ex + (3.6 + i) * g, ey + (6.6 + (.9 if i in (1, 2, 3) else 0) + (.35 if i == 2 else 0)) * g) for i in range(5)], 'mint', g * .4).add('</g></g>')
    # the antenna calling out
    top = [p for p in bot['d'] if p[2] == 2 and p[1] < 16]; ax, ay = ox + (sum(p[0] for p in top) / len(top) + .5) * g, oy + (sum(p[1] for p in top) / len(top) + .5) * g
    s.style('.call{transform-origin:' + f'{n(ax)}px {n(ay)}px' + ';animation:call 3.6s linear infinite}@keyframes call{0%{transform:scale(.25);opacity:0}15%{opacity:.95}100%{transform:scale(1);opacity:0}}')
    for i in range(3): R = 96 if phone else 58; s.add(f'<path class="call" style="animation-delay:{-1.2 * i}s" d="M{n(ax - R)} {n(ay)}A{R} {R} 0 0 1 {n(ax + R)} {n(ay)}" stroke="{s.col("mint")}" stroke-width="4" stroke-dasharray="0 9"/>')
    if phone: tz = fit('Tinkreel', 376, 120); s.text(12, tz * .8 + 10, 'Tinkreel', tz, 'display', 'mint'); s.para(14, tz * .8 + 44, 'Save a reel of a cool build, paste the link, and find out if you can really make it. If you can: parts at Lamington Road prices, wiring, code, a 3D model and the steps.', 16.5, 372)
    else: x = 372; tz = fit('Tinkreel', W - x - 14, 130); s.text(x, 158, 'Tinkreel', tz, 'display', 'mint'); y = s.para(x + 4, 202, 'Save a reel of a cool build, paste the link, and find out if you can really make it. If you can: parts at Lamington Road prices, wiring, code, a 3D model and the steps.', 19, 470); s.para(x + 4, y + 14, 'Students on campus can also post a build and find a team for it.', 16.5, 500)
    return s, 'Tinkreel. Paste a reel of a hardware build and find out if you can really make it, with parts, prices, wiring, code, a 3D model and steps.'


def venova(theme, phone=False):
    W, H = (400, 520) if phone else (880, 440); s = Strip('venova', W, H, theme, phone); cx, cy, R = (200, 360, 196) if phone else (628, 220, 308); A, T = 60, 7; rnd = random.Random(8)
    s.waves('v', 1, T, '', ''); s.css.pop(); s.style('@keyframes sw{0%{opacity:1;stroke-width:var(--b)}45%{opacity:.16;stroke-width:1.8px}96%{opacity:.16;stroke-width:1.8px}100%{opacity:1;stroke-width:var(--b)}}' + ''.join(f'.a{i}{{animation:sw {T}s linear {-T + T * i / A:.2f}s infinite}}' for i in range(A)))
    rings = 11; sect = {}
    for r in range(2, rings + 1):
        rr = R * r / rings; k = max(6, int(TAU * rr / (13 if phone else 17)))
        for i in range(k):
            t = i / k; x, y = cx + rr * math.sin(TAU * t), cy - rr * math.cos(TAU * t)
            if -4 < x < W + 4 and (164 if phone else -4) < y < H + 4 and (phone or x > 512 or (y > 136 and x > 340)): sect.setdefault(int(t * A), []).append((x, y))
    s.add('<g style="--b:5.4px">' if not phone else '<g style="--b:4.2px">')
    for i, p in sect.items(): s.dots(p, 'yellow', 1, f'a{i}')
    s.add('</g>').style(f'.arm{{transform-origin:{cx}px {cy}px;animation:arm {T}s linear infinite}}@keyframes arm{{to{{transform:rotate(360deg)}}}}').add(f'<path class="arm" d="M{cx} {cy}V{cy - R * (.62 if not phone else .8):.0f}" stroke="{s.col("yellow")}" stroke-width="{4 if phone else 5}" stroke-dasharray="0 9"/>').dots([(cx, cy)], 'ink', 8)
    hits = [(.07, .55, 92), (.19, .66, 71), (.36, .62, 88), (.58, .5, 79), (.71, .8, 66), (.94, .62, 84)]; miss = [(.13, .36, 41), (.27, .5, 58), (.46, .86, 33), (.51, .3, 52), (.65, .58, 47), (.82, .42, 61), (.97, .9, 38)]
    s.style('@keyframes hit{0%{opacity:1;transform:scale(1.5)}12%{transform:scale(1)}70%{opacity:.9}96%{opacity:.25}100%{opacity:1;transform:scale(1.5)}}.h{transform-box:fill-box;transform-origin:center}')
    for t, d, v in miss + hits:
        x, y = cx + R * d * math.sin(TAU * t), cy - R * d * math.cos(TAU * t); ok = v >= 65
        if not (10 < x < W - 10 and (180 if phone else 10) < y < H - 10): continue
        s.add(f'<g class="h" style="animation:hit {T}s linear {-T + T * t:.2f}s infinite">').dots([(x, y)], 'orange' if ok else 'dim', (8 if phone else 11) if ok else 5).add('</g>')
        if ok: s.text(x + (13 if phone else 18), y + 6, v, 17 if phone else 21, 'bold', 'ink')
    if phone: tz = fit('Venova', 376, 110); s.text(12, tz * .8 + 8, 'Venova', tz, 'display', 'yellow'); s.para(14, tz * .8 + 40, 'Matches founders with investors, out of 100. Sixty-five is a match, and both sides see why.', 16.5, 372)
    else: tz = 104; s.text(17, 108, 'Venova', tz, 'display', 'yellow'); y = s.para(21, 156, 'Sweeps through investors and finds the ones who fit a startup. Every pair gets a score out of 100: at 65 it is a match, and both sides see why.', 19, 300); s.para(21, y + 14, 'Started at a hackathon with team RADIENCE.', 16.5, 290)
    return s, 'Venova. Matches early-stage founders with investors who fit them. Every pair gets a score out of 100, and 65 is a match.'


def visualiser(theme, phone=False):
    W, H = (400, 452) if phone else (880, 430); s = Strip('visualiser', W, H, theme, phone); N, T = 40, 10; cx, cy, k = (200, 322, 98) if phone else (640, 250, 138); f = lambda x, y: .52 * (x * x - y * y) + .16 * math.sin(2.2 * x + 1) ; G = 22 if phone else 27; fr = []; tl = .5
    for q in range(N):
        a = .62 + .5 * math.sin(TAU * q / N); ca, sa = math.cos(a), math.sin(a); near, far = [], []; lines = [[], []]
        def pr(x, y): X = x * ca - y * sa; Y = x * sa + y * ca; return cx + X * k, cy + Y * k * tl - f(x, y) * k * .8, Y
        for i in range(G):
            for j in range(G):
                x, y = -1.25 + 2.5 * i / (G - 1), -1.25 + 2.5 * j / (G - 1); X, Y, d = pr(x, y); (near if d > 0 else far).append((X, Y))
        for i in range(64):
            t = -1.25 + 2.5 * i / 63; lines[0].append(pr(t, .3)[:2]); lines[1].append(pr(.3, t)[:2])
        P = lambda p: ''.join(f'M{X:.0f} {Y:.0f}h0' for X, Y in p); px, py, _ = pr(.3, .3); u = .62 if phone else 1
        fr.append(f'<path d="{P(far)}" stroke="{s.col("soft")}" stroke-width="{2.6 * u}" opacity=".55"/><path d="{P(near)}" stroke="{s.col("ink")}" stroke-width="{4 * u}"/><path d="{P(lines[0])}" stroke="{s.col("pink")}" stroke-width="{7 * u}"/><path d="{P(lines[1])}" stroke="{s.col("mint")}" stroke-width="{7 * u}"/><path d="M{px:.0f} {py:.0f}h0" stroke="{s.col("ink")}" stroke-width="{18 * u}"/>')
    s.frames(fr, T, 'sf')
    if phone: tz = fit('Partial Derivative', 376, 60); s.text(12, tz * .8 + 8, 'Partial Derivative', tz, 'display', 'pink').text(12, tz * 1.8 + 8, 'Visualiser', tz, 'display', 'pink'); s.para(14, tz * 1.8 + 42, 'Type any surface. It works out both slopes, shows every step, and then checks its own algebra.', 16.5, 372)
    else: tz = 66; s.text(18, 66, 'Partial Derivative', tz, 'display', 'pink').text(18, 66 + tz * .98, 'Visualiser', tz, 'display', 'pink'); y = s.para(21, 182, 'Type any surface z = f(x, y). It works out both slopes symbolically, writes down every rule it used, then checks its own algebra against numbers.', 19, 330); s.para(21, y + 14, '1,443 lines of working, each one tested.', 16.5, 320)
    return s, 'Partial Derivative Visualiser. Type a surface and it works out both slopes symbolically, shows every step, and checks itself against numbers.'


def chip(theme, phone=False):
    """The toolkit as a floorplan: memory, logic, clocks, and buses with traffic on them."""
    W, H = (400, 640) if phone else (880, 520); s = Strip('chip', W, H, theme, phone); rnd = random.Random(21); c = s.col
    top = 86 if phone else 118; tz = fit('What’s on the chip', W - (24 if phone else 40), 100); s.text(12 if phone else 17, tz * .8 + 6, 'What’s on the chip', tz, 'display')
    x0, y0, x1, y1 = (12, top, W - 12, H - 14) if phone else (18, top, W - 18, H - 16); pad = 13 if phone else 17
    s.style('@keyframes run{to{stroke-dashoffset:-96}}.bus{animation:run 2.4s linear infinite}.sub{animation-direction:reverse}')
    # pads round the edge
    s.waves('pd', 12, 3, 'opacity:.35', 'opacity:1'); P = {}
    for i, x in enumerate(range(int(x0 + pad * 1.6), int(x1 - pad), pad)): P.setdefault(i % 12, []).extend([(x, y0), (x, y1)])
    for i, y in enumerate(range(int(y0 + pad * 1.6), int(y1 - pad), pad)): P.setdefault((i * 5) % 12, []).extend([(x0, y), (x1, y)])
    for i, p in P.items(): s.dots(p, 'yellow', 3 if phone else 3.8, f'pd{i}')
    ix0, iy0, ix1, iy1 = x0 + pad, y0 + pad, x1 - pad, y1 - pad; w, h = ix1 - ix0, iy1 - iy0; gap = 12 if phone else 16
    if phone: plan = [('JavaScript', 0, 0, 1, .20, 'blue', 'logic'), ('Arduino C++', 0, .20, .56, .20, 'orange', 'sram'), ('three.js', .56, .20, .44, .20, 'mint', 'coil'), ('React', 0, .40, .44, .18, 'pink', 'logic'), ('Next.js', .44, .40, .56, .18, 'blue', 'sram'), ('Postgres', 0, .58, .56, .21, 'mint', 'sram'), ('LTspice', .56, .58, .44, .21, 'yellow', 'wave'), ('KiCad', 0, .79, .44, .21, 'pink', 'coil'), ('Node.js', .44, .79, .56, .21, 'green', 'logic')]
    else: plan = [('JavaScript', 0, 0, .40, .56, 'blue', 'logic'), ('Arduino C++', .40, 0, .33, .36, 'orange', 'sram'), ('three.js', .73, 0, .27, .36, 'mint', 'coil'), ('Postgres', .40, .36, .24, .64, 'mint', 'sram'), ('React', 0, .56, .19, .44, 'pink', 'logic'), ('Next.js', .19, .56, .21, .44, 'yellow', 'sram'), ('LTspice', .64, .36, .36, .28, 'yellow', 'wave'), ('KiCad', .64, .64, .19, .36, 'pink', 'coil'), ('Node.js', .83, .64, .17, .36, 'green', 'logic')]
    s.waves('ce', 10, 2.6, 'opacity:.28', 'opacity:.95')
    for name, a, b, dw, dh, k, kind in plan:
        X, Y, X2, Y2 = ix0 + a * w + gap / 2, iy0 + b * h + gap / 2, ix0 + (a + dw) * w - gap / 2, iy0 + (b + dh) * h - gap / 2; fs = (17 if phone else 23); lw = measure(name, fs, 'bold') + 14; lh = fs * 1.35
        free = lambda x, y: not (x < X + lw and y > Y2 - lh)
        if kind == 'sram':
            st = 7 if phone else 8; Q = {}
            for i, x in enumerate(frange(X, X2, st)):
                for j, y in enumerate(frange(Y, Y2, st)):
                    if i % 9 == 8 or j % 9 == 8 or not free(x, y): continue
                    Q.setdefault((i // 9 * 3 + j // 9 * 5 + rnd.randrange(3)) % 10, []).append((x, y))
            for q, p in Q.items(): s.dots(p, k, 2.1 if phone else 2.5, f'ce{q}')
        elif kind == 'logic':
            for j, y in enumerate(frange(Y, Y2, 7 if phone else 8)):
                x = X; d = {}
                while x < X2 - 2:
                    L = rnd.choice((0, 0, 4, 8, 12, 20)); L = min(L, X2 - x)
                    if free(x - 8, y): d.setdefault(rnd.randrange(10), []).append(f'M{n(x)} {n(y)}h{n(L)}')
                    x += L + (7 if phone else 8.5)
                for q, z in d.items(): s.add(f'<path class="ce{q}" d="{"".join(z)}" stroke="{c(k)}" stroke-width="{3.4 if phone else 4.2}"/>')
        elif kind == 'coil':
            R = min((X2 - X) / 2.3, (Y2 - Y - lh - 2) / 1.86); mx, my = (X + X2) / 2, Y + R * .925
            for i, r in enumerate(frange(R, 8, -(8 if phone else 10))):
                p = ''.join(f'{"M" if q == 0 else "L"}{n(mx + r * 1.12 * math.cos(math.pi / 8 + q * math.pi / 4))} {n(min(Y2, max(Y, my + r * math.sin(math.pi / 8 + q * math.pi / 4))))}' for q in range(9)); s.add(f'<path class="bus{" sub" if i % 2 else ""}" d="{p}" stroke="{c(k)}" stroke-width="{3.6 if phone else 4.4}" stroke-dasharray="0 6 0 6 18 6"/>')
        else:
            for q in range(3): p = ''.join(f'{"M" if i == 0 else "L"}{n(x)} {n((Y + Y2 - lh * .8) / 2 + (Y2 - Y - lh) * (.42 - q * .1) * math.sin(TAU * (x - X) / (64 - q * 14)))}' for i, x in enumerate(frange(X + 4, X2 - 2, 2))); s.add(f'<path class="bus" d="{p}" stroke="{c(k)}" stroke-width="{3.4 if phone else 4.4}" stroke-dasharray="0 8" opacity="{1 - q * .3:.1f}"/>')
        s.text(X - 2, Y2 - 1, name, fs, 'bold', 'ink', track=-.015)
    seams = ([(0, .20, 1, 0), (0, .40, 1, 0), (0, .58, 1, 0), (0, .79, 1, 0)] if phone else [(.40, 0, 0, 1), (0, .56, .40, 0), (.40, .36, .60, 0), (.64, .36, 0, .64), (.64, .64, .36, 0)])
    for i, (a, b, dx, dy) in enumerate(seams): s.add(f'<path class="bus{" sub" if i % 2 else ""}" d="M{n(ix0 + a * w)} {n(iy0 + b * h)}l{n(dx * w)} {n(dy * h)}" stroke="{c("ink")}" stroke-width="{3 if phone else 3.8}" stroke-dasharray="0 8 0 8 0 8 0 72"/>')
    return s, 'What’s on the chip: JavaScript, Arduino C++, three.js, React, Next.js, Node.js, Postgres, LTspice and KiCad, laid out like blocks on a silicon die.'


def frange(a, b, d):
    while (a < b if d > 0 else a > b): yield a; a += d


def activity(theme, phone=False):
    """Every week since the account began. A bigger dot is a busier day."""
    import datetime as D
    W, H = (400, 330) if phone else (880, 330); s = Strip('activity', W, H, theme, phone); a = load('activity.json'); days = dict(a['days']); first = D.date.fromisoformat(min(days)); last = D.date.fromisoformat(a['until']); start = first - D.timedelta((first.weekday() + 1) % 7); weeks = max(15, ((last - start).days // 7) + 1)
    if weeks > (26 if phone else 53): start += D.timedelta(7 * (weeks - (26 if phone else 53))); weeks = 26 if phone else 53
    total = sum(days.values()); best = max(days, key=days.get); bd = D.date.fromisoformat(best); x0, top = (16, 136) if phone else (30, 128); gx, gy = (W - 2 * x0) / (weeks - 1), (H - top - 22) / 6; R = min(gx, gy) * .5 ; mx = max(days.values())
    t = f'{total} contributions'; tz = fit(t, W - (24 if phone else 40), 74 if not phone else 60); s.text(12 if phone else 18, tz * .8 + 6, t, tz, 'display'); since = first.strftime('%B %Y'); s.para(14 if phone else 21, tz * .8 + (34 if phone else 38), (f'Since {since}' if (last - first).days < 330 else 'In the last year') + f'. The busiest day was {bd.strftime("%B")} {bd.day}, with {days[best]}.', 16.5 if phone else 18.5, W - 30)
    s.style('@keyframes d{0%,100%{transform:scale(.84)}50%{transform:scale(1.14)}}.dd{transform-box:fill-box;transform-origin:center;animation:d 3.4s ease-in-out infinite}'); hot = ['blue', 'mint', 'yellow', 'orange']; live = []
    for iso, v in days.items():
        k = (D.date.fromisoformat(iso) - start).days
        if 0 <= k < weeks * 7: live.append((x0 + k // 7 * gx, top + k % 7 * gy, math.sqrt(v / mx)))
    B, q = 18, 15 if phone else 17; sea = {}
    for j in range(int((H - top + 24) / q) + 1):
        for i in range(int(W / q) + 1):
            x, y = i * q + q / 2, top - 14 + j * q
            if any(math.hypot(x - a, y - b) < R * (.5 + 1.1 * v) + 5 for a, b, v in live): continue
            near = min(live, key=lambda p: math.hypot(x - p[0], y - p[1]) / (.45 + p[2])); r = math.hypot(x - near[0], y - near[1]); amp = max(0, 1 - r / ((250 if phone else 420) * (.4 + near[2] * .8))); sea.setdefault((min(3, int(amp * 4)), int(r / (46 if phone else 62) * B) % B), []).append((x, y))
    for k, (lo, hi, o1, o2) in enumerate(((1.6, 2, .5, .6), (1.6, 3, .4, .75), (1.6, 4.4, .35, .9), (1.6, 6, .3, 1))): s.waves(f'q{k}_', B, 3, f'stroke-width:{lo}px;opacity:{o1}', f'stroke-width:{hi}px;opacity:{o2}')
    s.style(''.join(f'.q{k}_{i}{{animation-direction:reverse}}' for k in range(4) for i in range(B)))
    for (k, i), p in sea.items(): s.dots(p, ['dim', 'blue', 'blue', 'mint'][k], 1, f'q{k}_{i}')
    for i, (x, y, v) in enumerate(live): s.add(f'<circle class="dd" style="animation-delay:{-i * .37:.2f}s" cx="{n(x)}" cy="{n(y)}" r="{n(R * (.42 + 1.02 * v) * (1.15 if phone else 1))}" fill="{s.col(hot[min(3, int(v * 3.99))])}"/>')
    return s, f'{total} GitHub contributions since {since}. The busiest day was {bd.strftime("%B")} {bd.day}, with {days[best]}.'


def city(theme, phone=False):
    """Signing off: Mumbai, a radio mast, the Sea Link and the last local."""
    W, H = (400, 380) if phone else (880, 440); s = Strip('city', W, H, theme, phone); r = random.Random(5); c = s.col; base = 300 if phone else 344; g = 6 if phone else 7
    t = 'Over and out.'; tz = fit(t, W - (24 if phone else 300), 88); s.text(12 if phone else 18, tz * .8 + 8, t, tz, 'display', 'orange'); s.text(14 if phone else 21, tz * .8 + (36 if phone else 44), 'All my repositories', 17 if phone else 20, 'bold', 'ink', extra='text-decoration="underline" text-underline-offset="5"')
    s.waves('w', 9, 5, 'opacity:.3', 'opacity:1'); win = {}; wall = []; x = 0; edge = W * (.56 if phone else .52)
    while x < edge:
        w = r.randrange(5, 12); h = r.randrange(8, 20 if phone else 26) if x > W * .06 else 9
        for i in range(w):
            for j in range(h):
                X, Y = x + i * g, base - j * g - g / 2
                if i in (0, w - 1) or j == h - 1: wall.append((X, Y))
                elif j % 2 and i % 2 and r.random() < .8: win.setdefault((r.randrange(9), r.choice(('yellow', 'yellow', 'orange', 'blue'))), []).append((X, Y))
        x += (w + 1) * g
    s.dots(wall, 'soft', 1.35, extra='opacity=".75"')
    for (q, k), p in win.items(): s.dots(p, k, 2.4 if phone else 3, f'w{q}')
    # mast, calling
    mx, mh = (W * .30, 150) if phone else (W * .335, 214); L = f'M{n(mx - 13)} {base}L{n(mx)} {base - mh}M{n(mx + 13)} {base}L{n(mx)} {base - mh}' + ''.join(f'M{n(mx - 13 * (1 - q))} {n(base - mh * q)}L{n(mx + 13 * (1 - q - .14))} {n(base - mh * (q + .14))}' for q in (0, .14, .28, .42, .56, .7)); s.add(f'<path d="{L}" stroke="{c("ink")}" stroke-width="3" stroke-dasharray="0 5.4"/>').dots([(mx, base - mh)], 'red', 5)
    s.style(f'.call{{transform-origin:{n(mx)}px {n(base - mh)}px;animation:call 4.8s linear infinite}}@keyframes call{{0%{{transform:scale(.1);opacity:0}}12%{{opacity:1}}100%{{transform:scale(1);opacity:0}}}}')
    for i in range(4): R = 150 if phone else 250; s.add(f'<circle class="call" style="animation-delay:{-1.2 * i}s" cx="{n(mx)}" cy="{n(base - mh)}" r="{R}" fill="none" stroke="{c("orange")}" stroke-width="5" stroke-linecap="round" stroke-dasharray="0 11"/>')
    moon = {}; lx, ly, lr, m = (338, 128, 40, 6) if phone else (752, 104, 78, 8)
    for i in range(-14, 15):
        for j in range(-14, 15):
            d = math.hypot(i, j) * m / lr
            if d <= 1: moon.setdefault((min(4, int((.35 + .65 * max(0, 1 - math.hypot(i * m + lr * .35, j * m + lr * .35) / (1.5 * lr))) * 5)), (i + j) % 7), []).append((lx + i * m, ly + j * m))
    s.waves('mo', 7, 5, 'opacity:.72', 'opacity:1')
    for (v, i), p in moon.items(): s.dots(p, 'yellow', m * (.16 + .075 * v), f'mo{i}')
    # sea link
    dk = base - 22; q = f'M{n(edge)} {dk}H{W}'
    for px in ((W * .72, W * .94) if phone else (W * .68, W * .88)):
        q += f'M{n(px - 12)} {base}L{n(px)} {dk - (92 if phone else 122)}M{n(px + 12)} {base}L{n(px)} {dk - (92 if phone else 122)}'
        for i in range(1, 9): q += ''.join(f'M{n(px)} {n(dk - (90 if phone else 118) + i * 3)}L{n(px + sd * i * (5 if phone else 9.4))} {dk}' for sd in (-1, 1))
    s.add(f'<path d="{q}" stroke="{c("soft")}" stroke-width="2.6" stroke-dasharray="0 6"/>').style('@keyframes run{to{stroke-dashoffset:-88}}.car{animation:run 3s linear infinite}.back{animation-direction:reverse}').add(f'<path class="car" d="M{n(edge)} {dk - 5}H{W}" stroke="{c("yellow")}" stroke-width="4.4" stroke-dasharray="0 34 0 54"/><path class="car back" d="M{n(edge)} {dk + 5}H{W}" stroke="{c("red")}" stroke-width="4" stroke-dasharray="0 52 0 36"/>')
    # the sea
    for i, y in enumerate(range(base + 40, H, 9)): s.add(f'<path class="tide" style="animation-delay:{-i * .7:.1f}s;animation-duration:{4 + i * .5}s" d="M-40 {y}H{W + 40}" stroke="{c("blue")}" stroke-width="{n(2.2 + i * .28)}" stroke-dasharray="0 9 0 9 0 9 0 27 0 9 0 18" opacity="{max(.25, .85 - i * .07):.2f}"/>')
    s.style('@keyframes tide{0%,100%{transform:translateX(-12px)}50%{transform:translateX(14px)}}.tide{animation:tide 5s ease-in-out infinite}')
    # the local, on its bridge
    ry = base + 24; s.add(f'<path d="M0 {ry}H{W}" stroke="{c("soft")}" stroke-width="3" stroke-dasharray="0 7"/>'); cw, car = (76, '') if phone else (104, ''); k = 5
    tr = ''.join(f'<g transform="translate({i * (cw + 7)} 0)"><path d="M6 {ry - 9}H{cw - 6}" stroke="{c("orange")}" stroke-width="{13 if phone else 15}"/><path d="M10 {ry - 10}H{cw - 9}" stroke="{c("bg")}" stroke-width="{7 if phone else 8}" stroke-dasharray="0 {11 if phone else 13}"/></g>' for i in range(k)); L = k * (cw + 7)
    s.style(f'@keyframes train{{0%{{transform:translateX({-L - 20}px)}}62%,100%{{transform:translateX({W + 20}px)}}}}.train{{animation:train 13s linear infinite}}').add(f'<g class="train">{tr}</g>')
    return s, 'Over and out. The Mumbai skyline in dots, with a radio mast calling out, the Sea Link and a passing local train. All my repositories.'
