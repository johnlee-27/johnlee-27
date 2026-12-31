from engine import *

TAU = math.tau
sig = lambda v: 1 / (1 + math.exp(-v))


def hero(theme, phone=False):
    """The name, standing in the pattern two transmitters make when their waves cross."""
    W, H = (400, 392) if phone else (880, 424); s = Strip('hero', W, H, theme, phone); name = load('name.json')
    g = (W - (24 if phone else 40)) / name['w']; nw, nh = name['w'] * g, name['h'] * g; x0, y0 = (W - nw) / 2, 74 if phone else 76
    B, T = 20, 3.2; field = {}; step = 9 if phone else 11; sea = 226 if phone else 268
    src = [(W * .2, sea * .98), (W * .86, -10)]; lam = 54 if phone else 74
    inside = {(round((x0 + x * g) / step), round((y0 + y * g) / step)) for x, y, _ in name['d']}
    for j in range(int(sea / step) + 1):
        for i in range(int(W / step) + 1):
            x, y = i * step + step / 2, j * step + step / 2
            if any((round(x / step) + a, round(y / step) + b) in inside for a in (0,) for b in (0,)): continue
            re = im = 0
            for sx, sy in src:
                d = math.hypot(x - sx, y - sy); a = 1 / (1 + d / 420); re += a * math.cos(TAU * d / lam); im += a * math.sin(TAU * d / lam)
            amp = min(1, math.hypot(re, im) / 1.35); edge = min(1, (sea - y) / 60); k = int(amp * edge * 4)
            field.setdefault((k, int((math.atan2(-im, re) / TAU) % 1 * B)), []).append((x, y))
    for k in range(5):
        lo, hi = [(1, 1.4), (1.1, 3), (1.2, 4.6), (1.3, 6.4), (1.4, 8)][k]; o = [(.35, .4), (.32, .6), (.3, .8), (.3, .95), (.3, 1)][k]
        s.waves(f'f{k}_', B, T, f'stroke-width:{lo * (.8 if phone else 1)}px;opacity:{o[0]}', f'stroke-width:{hi * (.8 if phone else 1)}px;opacity:{o[1]}')
        for b in range(B): s.dots(field.get((k, b)), ['dim', 'blue', 'blue', 'blue', 'mint'][k], 1, f'f{k}_{b}')
    G = 26; letters = {}
    for x, y, v in name['d']: letters.setdefault(int((x / name['w'] * 1.6 + y / name['h'] * .22) % 1 * G), []).append((x0 + x * g + g / 2, y0 + y * g + g / 2))
    s.waves('nm', G, 3.8, f'stroke-width:{g * .74:.2f}px;stroke:{s.col("orange")}', f'stroke-width:{g * 1.02:.2f}px;stroke:{s.col("hot")}')
    for b in range(G): s.dots(letters.get(b), 'orange', g * .42, f'nm{b}')
    lines = [('I build things that',), ('sense', 'orange', ', '), ('think', 'blue', ' and '), ('talk', 'yellow', '.')]
    size = min(34 if phone else 74, (W - (26 if phone else 40)) / measure('sense, think and talk.', 1, 'display')); y = sea + (54 if phone else 66); t2 = ''.join(f'<tspan fill="{s.col(c)}">{w}</tspan>{e}' for w, c, e in lines[1:])
    x = 14 if phone else 20; s.text(x, y, lines[0][0], size, 'display').text(x, y + size * 1.02, t2, size, 'display')
    s.para(x + 1, y + size * 1.02 + (32 if phone else 0), 'Swarit Khanang. Electronics and telecommunication at VIT, Mumbai.', 16.5, W - 40) if phone else None
    return s, 'SWARIT, in dots, with two waves crossing behind it. I build things that sense, think and talk.'


def signal(theme, phone=False):
    """One message on its way out: analog, sampled, bits, then on a carrier."""
    W, H = (400, 236) if phone else (880, 256); s = Strip('signal', W, H, theme, phone); N, T = 40, 5; mid, A = (118, 44) if phone else (146, 54)
    if not phone: s.para(21, 28, 'Swarit Khanang. I study electronics and telecommunication at VIT, Mumbai: how the world is measured, turned into numbers, and sent.', 19, 800)
    e = [0, 92, 188, 278, W + 8] if phone else [0, 232, 424, 618, W + 8]; per = 230 if not phone else 150
    m = lambda x, t: .62 * math.sin(TAU * (x / per - t)) + .33 * math.sin(TAU * (2 * x / per - 2 * t) + 1.1); st = 12 if phone else 16; bw = per / 8; fr = []
    for f in range(N):
        t = f / N; a = [(x, mid - A * m(x, t)) for x in range(int(e[0]) - 4, int(e[1]), 4 if phone else 5)]
        smp = [(x, mid - A * m(x, t)) for x in range(int(e[1]) + 4, int(e[2]) - 4, st)]; bits = []; carrier = []; on = lambda cell: 1 if (1, 0, 1, 1, 0, 0, 1, 0)[int(cell) % 8] else -1
        for x in range(int(e[2]) + 2, int(e[3]) - 2, 4 if phone else 5):
            xb = x - t * per; cell = math.floor(xb / bw); v = on(cell); bits.append((x, mid - A * .74 * v))
            if v != on(cell - 1) and xb - cell * bw < (4 if phone else 5): bits += [(x, mid - A * .74 * q / 5) for q in range(-5, 6)]
        last = None; x = e[3] + 4.
        while x < e[4]:
            xb = x - t * per; cell = math.floor(xb / bw); p = (x, mid - A * .92 * math.sin(TAU * xb / bw + (0 if on(cell) > 0 else math.pi)))
            if last is None or math.hypot(p[0] - last[0], p[1] - last[1]) >= (4.2 if phone else 5.2): carrier.append(p); last = p
            x += .35
        r = 1.7 if phone else 2.1; P = lambda p: ''.join(f'M{n(x)} {n(y)}h0' for x, y in p); c = s.col
        fr.append(f'<path d="{P(a)}" stroke="{c("orange")}" stroke-width="{r * 2}"/><path d="{"".join(f"M{x} {mid}V{n(y)}" for x, y in smp)}" stroke="{c("yellow")}" stroke-width="1.6" stroke-dasharray="0 4"/><path d="{P(smp)}" stroke="{c("yellow")}" stroke-width="{7 if not phone else 5.4}"/><path d="{P(bits)}" stroke="{c("mint")}" stroke-width="{r * 2}"/><path d="{P(carrier)}" stroke="{c("blue")}" stroke-width="{r * 1.7}"/>')
    s.add(f'<path d="M0 {mid}H{W}" stroke="{s.col("dim")}" stroke-width="1.6" stroke-dasharray="0 8"/>').frames(fr, T, 'sg')
    if phone:
        for (a, b, c), x in zip((('Analog', 'orange', 0), ('Sampled', 'yellow', 0), ('Bits', 'mint', 0), ('On air', 'blue', 0)), (14, e[1] + 2, e[2] + 4, e[3] + 8)): s.text(x, 198, a, 16, 'bold', b)
        s.para(14, 22, 'I study how the world is measured, turned into numbers, and sent.', 16.5, 372)
    else:
        for (a, b, c), x in zip((('Analog', 'orange', 'what a sensor hears'), ('Sampled', 'yellow', 'measured in steps'), ('Bits', 'mint', 'only ones and zeros'), ('On air', 'blue', 'riding a carrier wave')), (21, e[1] + 4, e[2] + 4, e[3] + 6)): s.text(x, 230, a, 21, 'bold', b).text(x, 250, c, 14.5, 'text', 'soft')
    return s, 'I study electronics and telecommunication at VIT, Mumbai. A signal crosses the page: analog, sampled, bits, then on a carrier wave.'


def rust(theme, phone=False):
    """Reflected light, colour by colour, while clean steel rusts. RI = red / blue."""
    W, H = (400, 474) if phone else (880, 470); s = Strip('rust', W, H, theme, phone); N, T = 44, 9; base, tall = (428, 150) if phone else (440, 150); pit = 8
    tz = fit('Rust In Peace', W - (24 if phone else 40), 120); s.text(12 if phone else 17, tz * .86 + 16, 'Rust In Peace', tz, 'display', 'orange'); y = tz * .86 + (46 if phone else 56)
    s.para(14 if phone else 21, y, 'Rust soaks up blue light and throws back red. A TCS34725 colour sensor reads both, checks them against white paper, and divides: red over blue. That one number says how far the rust has gone.' if not phone else 'Rust soaks up blue light and throws back red. A colour sensor reads both and divides: red over blue. That number says how far the rust has gone.', 16.5 if phone else 18.5, 372 if phone else 500)
    if not phone: s.para(21, y + 116, 'Arduino Uno and a 16×2 LCD. A prototype, made with my chemistry team.', 15.5, 560, fill='soft')
    lam = lambda x: 400 + 300 * x / W; clean = lambda l: .56 + .0001 * (l - 550); rusty = lambda l: .07 + .36 * sig((l - 585) / 20)
    hue = lambda l: ['#7a4dff', '#4b6bff', '#2f9bff', '#17c6e8', '#1fd38a', '#74d93b', '#c9d92b', '#ffc81f', '#ff9a1f', '#ff6a2a', '#ff4530', '#f0303a'][min(11, int((l - 400) / 25))]; groups = {}
    for x in range(pit // 2, W, pit): groups.setdefault(hue(lam(x)), []).append(x)
    fr = []; big = 58 if phone else 104; rx = W - (12 if phone else 18); ry = base - tall - (24 if phone else 16) if phone else y + 58
    for f in range(N):
        u = .72 * (.5 - .5 * math.cos(TAU * f / N)) ; R = lambda l: (1 - u) * clean(l) + u * rusty(l); q = ''
        for h, xs in groups.items(): q += f'<path d="{cols((x, base, base - max(0, round(R(lam(x)) / .62 * tall / pit) * pit)) for x in xs)}" stroke="{h}"/>'
        ri = R(635) / R(465); word, k = ('LOW', 'green') if ri < 1.25 else ('MEDIUM', 'blue') if ri < 1.7 else ('HIGH', 'red')
        q = f'<g stroke-width="{5.2 if not phone else 4.6}" stroke-dasharray="0 {pit}">{q}</g><text class="d" x="{rx}" y="{n(ry)}" font-size="{big}" letter-spacing="{-big * .045:.1f}" text-anchor="end" fill="{s.col(k)}">{ri:.2f}</text><text class="b" x="{rx - 2}" y="{n(ry + (22 if phone else 30))}" font-size="{16 if phone else 20}" text-anchor="end" fill="{s.col(k)}">{word} RUST</text>'
        fr.append(q)
    s.fonts |= {'display', 'bold'}; s.frames(fr, T, 'rs')
    if phone: s.text(14, ry, 'Rust Index', 17, 'bold').text(14, ry + 21, 'red ÷ blue', 15, 'text', 'soft')
    s.text(14 if phone else 21, base + (22 if phone else 21), '400 nm', 13.5 if phone else 14.5, 'text', 'soft').text(W / 2, base + (22 if phone else 21), 'expected curve' if phone else 'light coming back off the metal (expected curve)', 13.5 if phone else 14.5, 'text', 'soft', 'middle').text(W - (12 if phone else 18), base + (22 if phone else 21), '700 nm', 13.5 if phone else 14.5, 'text', 'soft', 'end')
    return s, 'Rust In Peace. Rust soaks up blue light and reflects red. A TCS34725 colour sensor and an Arduino Uno compare the two against white paper: red divided by blue is the Rust Index, below 1.25 is low, above 1.70 is high. Prototype.'


def nitelite(theme, phone=False):
    """V gate = 9 V x R_LDR / (R1 + R_LDR), as the room goes dark."""
    W, H = (400, 520) if phone else (880, 456); s = Strip('nitelite', W, H, theme, phone); N, T = 48, 9; bot, top = (480, 332) if phone else (420, 208); X0, X1 = 0, W
    tz = fit('NiteLite', 262 if phone else 600, 150); s.text(12 if phone else 17, tz * .86 + 14, 'NiteLite', tz, 'display', 'yellow'); y = tz * .86 + (44 if phone else 52)
    lx, ly, LR = (337, 58, 50) if phone else (742, 122, 112)
    V = lambda q: 9 * sig((q - .52) * 11); Y = lambda v: bot - (bot - top) * v / 9; path = [(x, Y(V(x / W))) for x in range(2, W, 5 if phone else 6)]
    if phone: s.para(14, y + 32, 'No microcontroller. As the room goes dark, the light sensor lets the MOSFET’s gate climb. Past its threshold, the lamp comes on.', 16.5, 372); s.para(14, y + 118, 'The odd part: tap the sensor and it stays on. The gate should forget a touch in about 12 microseconds, so it has to be floating.', 16.5, 372)
    else: s.para(21, y, 'A night lamp with no microcontroller. As the room goes dark, the light sensor lets the MOSFET’s gate climb. Past its threshold, the lamp comes on.', 18.5, 540); s.para(21, y + 100, 'The odd part: tap the sensor and it stays on. By our sums the gate should forget a touch in about 12 microseconds, so it has to be floating.', 16.5, 400)
    s.add(f'<path d="M0 {n(Y(4))}H{W}M0 {n(Y(2))}H{W}" stroke="{s.col("dim")}" stroke-width="2.4" stroke-dasharray="0 {6 if phone else 8}"/>'); s.dots(path, 'dim', 1.7)
    s.text(W - (12 if phone else 18), Y(4) + (Y(2) - Y(4)) / 2 + 5, 'threshold, 2 to 4 V', 13.5 if phone else 14.5, 'text', 'soft', 'end')
    prog = [min(1, max(0, (f / N) / .5)) if f / N < .5 else 1 if f / N < .72 else max(0, 1 - (f / N - .72) / .24) for f in range(N)]; prog = [p * p * (3 - 2 * p) for p in prog]; fr = []
    ring = [[(lx + r * math.cos(TAU * i / k + r), ly + r * math.sin(TAU * i / k + r)) for i in range(k)] for r, k in ((0, 1), (9, 6), (18, 12), (27, 18), (36, 24), (45, 28), (54, 32), (64, 34), (75, 34), (87, 34), (100, 34), (114, 34)) if (r <= LR)]
    for p in prog:
        x = 6 + p * (W - 14); v = V(x / W); on = min(1, max(0, (v - 2.6) / 2.6)); q = ''.join(f'M{n(a)} {n(b)}h0' for a, b in path if a <= x); o = f'<path d="{q}" stroke="{s.col("yellow")}" stroke-width="{4.4 if phone else 5.4}"/><path d="M{n(x)} {n(Y(v))}h0" stroke="{s.col("ink")}" stroke-width="{11 if phone else 15}"/>'
        for i, pts in enumerate(ring):
            core = i < 6; w = (4.9 if core else 4.6 - (i - 6) * .55) * (.62 if phone else 1); z = max(0, min(1, on * 1.7 - i * .075)); o += f'<path d="{"".join(f"M{n(a)} {n(b)}h0" for a, b in pts)}" stroke="{s.col("yellow" if z > .05 else "dim")}" stroke-width="{n(max(1.6, w * (.45 + .75 * z) * 1.35))}" opacity="{.25 + .75 * z if z > .05 else .55:.2f}"/>' if core or z > .05 else ''
        o += f'<text class="b" x="{n(min(max(x, 34), W - 40))}" y="{n(Y(v) + ((-14 if p < .55 else 30) if phone else (-18 if p < .55 else 38)))}" font-size="{16 if phone else 19}" text-anchor="{"end" if p > .5 else "middle"}" fill="{s.col("ink")}">{v:.1f} V</text>'
        fr.append(o)
    s.fonts.add('bold'); s.frames(fr, T, 'nl')
    s.text(14 if phone else 21, bot + (26 if phone else 26), 'daylight', 13.5 if phone else 14.5, 'text', 'soft').text(W - (12 if phone else 18), bot + 26, 'dark', 13.5 if phone else 14.5, 'text', 'soft', 'end').text(W / 2, bot + 26, 'gate voltage', 13.5 if phone else 14.5, 'text', 'soft', 'middle')
    return s, 'NiteLite. A night lamp with no microcontroller: a light sensor, one resistor, an N-channel MOSFET and an LED on 9 volts. As the room goes dark the gate voltage climbs past its threshold and the lamp comes on. Tapping the sensor latches it.'
