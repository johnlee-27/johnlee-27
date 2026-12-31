"""Reads whatever is dropped into projects/ and turns it into one section of the profile."""
import io, json, re, zipfile
from sections2 import *

SHOW = ('orange', 'mint', 'yellow', 'pink', 'blue')
flat = lambda v: re.sub(r'\s+', ' ', re.sub(r'[\x00-\x1f\x7f-\x9f\ufffe\uffff]', ' ', re.sub(r'<[^<>]*>|[*_`#<>]+|!?\[([^\]]*)\]\([^)]*\)', lambda m: m[1] or '', str(v if v is not None else '')))).strip()
def short(v, most):
    v = flat(v); v = v if len(v) <= most else v[:most].rsplit(' ', 1)[0].rstrip(' ,;:'); return v

def settings(text):
    """Optional lines at the very top of a file: site: ..., code: ..., colour: ..., made with: ..."""
    got = {}
    for l in text.splitlines()[:12]:
        m = re.match(r'\s*(site|code|colou?r|made with|title|about)\s*:\s*(.+?)\s*$', l, re.I)
        if m: got[m[1].lower().replace('color', 'colour')] = m[2]
        elif l.strip(): break
    return got

def shape(a, model=None, extra=None):
    e = extra or {}; board = a.get('board') or ''; board = board.get('pick', '') if isinstance(board, dict) else board; parts = [p for p in a.get('parts') or [] if isinstance(p, dict)] if isinstance(a.get('parts'), list) else []; model = model if isinstance(model, dict) else {}; model = model.get('parts') if isinstance(model.get('parts'), list) else []
    facts = [board and short(board, 34), isinstance(a.get('hours'), (int, float)) and a['hours'] > 0 and f'{a["hours"]} hours', parts and f'{len(parts)} parts']; link = lambda v: v if re.match(r'https://[^\s"<>]+$', str(v or '')) else ''
    return dict(title=short(e.get('title') or a.get('title') or a.get('name'), 34) or 'New project', line=short(e.get('about') or a.get('one_line') or a.get('description'), 150), what=short(a.get('what'), 230), facts=[f for f in facts if f] or [short(e.get('made with') or a.get('made_with'), 80)], site=link(e.get('site') or a.get('site')), code=link(e.get('code') or a.get('code_link')), colour=e.get('colour', '').lower(), model=[p for p in model if isinstance(p, dict)])

def from_text(t, name):
    e = settings(t); block = {m[1]: m[2] for m in re.finditer(r'\[\[tinkreel:(\w+)\]\][^\n]*\n(.*?)(?=\[\[tinkreel:|\Z)', t, re.S)}
    def js(k):
        try: return json.loads(re.sub(r'^\s*```.*$', '', block.get(k, ''), flags=re.M).strip() or 'null')
        except ValueError: return None
    a = js('project')
    if isinstance(a, dict): return [shape(a, js('model'), e)]
    body = '\n'.join(l for l in t.splitlines() if not re.match(r'\s*(site|code|colou?r|made with|title|about)\s*:', l, re.I)); head = re.search(r'^\s*#\s+(.+)$', body, re.M); rest = body[head.end():] if head else body
    paras = [flat(p) for p in re.split(r'\n\s*\n', re.sub(r'```.*?```', '', rest, flags=re.S)) if p.strip() and not re.match(r'\s*([#|>\-!<]|\[!|\d+\.)', p)]; paras = [p for p in paras if len(p) > 25]
    return [shape(dict(title=flat(head[1]) if head else name, one_line=paras[0] if paras else '', what=paras[1] if len(paras) > 1 else ''), None, e)] if head or e.get('title') or paras else []

def from_json(v, name):
    if not isinstance(v, dict): return []
    if isinstance(v.get('docs'), dict): return [shape(d['a'], (v.get('packs', {}).get(k[6:]) or {}).get('model')) for k, d in v['docs'].items() if k.startswith('ideas/') and isinstance(d, dict) and d.get('status') == 'done' and isinstance(d.get('a'), dict)]
    a = v.get('project') or v.get('a') or (v.get('idea') or {}).get('a') or v; pack = v.get('pack') or v
    return [shape(a, pack.get('model') if isinstance(pack, dict) else None, {k: v[k] for k in ('site', 'code', 'colour', 'made with') if isinstance(v.get(k), str)})] if isinstance(a, dict) and (a.get('title') or a.get('name')) else []

def read(path):
    name = re.sub(r'[-_]+', ' ', re.sub(r'(-tinkreel-v\d+)?\.\w+$', '', path.name)).strip().capitalize()
    try:
        if path.suffix.lower() == '.zip':
            z = zipfile.ZipFile(io.BytesIO(path.read_bytes())); files = sorted((i for i in z.infolist() if not i.is_dir() and i.file_size < 3_000_000), key=lambda i: (i.filename.count('/'), i.filename))
            texts = [(i.filename, z.read(i).decode('utf8', 'replace')) for i in files if re.search(r'(\.txt|\.json|readme\.md)$', i.filename, re.I) and 'node_modules' not in i.filename][:40]
            for f, t in texts:
                if '[[tinkreel:project]]' in t: return from_text(t, name)
            for f, t in texts:
                if f.lower().endswith('readme.md'): return from_text(t, name)
            return []
        t = path.read_text(encoding='utf8', errors='replace'); return from_json(json.loads(t), name) if path.suffix.lower() == '.json' else from_text(t, name)
    except (ValueError, KeyError, zipfile.BadZipFile): return []


# ---------- a 3D model as dots: close together along its edges, further apart on its faces ----------
def cloud(parts, most):
    num = lambda v, d=0: float(v) if isinstance(v, (int, float)) and math.isfinite(v) else d
    todo = []
    for p in parts[:120]:
        z = [abs(num(v)) for v in (p.get('size') or [])]; pos = [num(v) for v in list(p.get('pos') or [0, 0, 0])[:3]]; rot = [math.radians(num(v)) for v in list(p.get('rot') or [0, 0, 0])[:3]]
        line = [[num(v) for v in q[:3]] for q in p.get('points') or [] if isinstance(q, (list, tuple)) and len(q) >= 3]
        if len(pos) == 3 and len(rot) == 3 and (z or line): todo.append((p.get('shape'), z, pos, rot, line, str(p.get('color') or '')))
    if not todo: return []
    reach = [(pos[i] + e * max(z or [0]) / 2) for _, z, pos, _, line, _ in todo if not line for i in range(3) for e in (-1, 1)]; far = max(max(reach) - min(reach), 1) if reach else 100
    span = lambda h, st: [-h + 2 * h * i / m for m in [max(1, round(2 * h / st))] for i in range(m + 1)]
    def loop(r, y, st): m = max(6, round(TAU * r / st)); return [(r * math.cos(TAU * i / m), y, r * math.sin(TAU * i / m)) for i in range(m)]
    def sample(fine):
        E, F, out, seen = far * fine, far * fine * 3.1, [], set()
        for k, z, pos, rot, line, c in todo:
            edge, face = [], []
            if k == 'box' and len(z) >= 3:
                h = [v / 2 for v in z[:3]]
                for ax in range(3):
                    u, v = [i for i in range(3) if i != ax]
                    for su in (-1, 1):
                        for sv in (-1, 1):
                            for t in span(h[ax], E): q = [0, 0, 0]; q[ax] = t; q[u] = su * h[u]; q[v] = sv * h[v]; edge.append(q)
                        for a in span(h[u], F)[1:-1]:
                            for d in span(h[v], F)[1:-1]: q = [0, 0, 0]; q[ax] = su * h[ax]; q[u] = a; q[v] = d; face.append(q)
            elif k in ('cylinder', 'cone') and len(z) >= 2:
                edge += loop(z[0], -z[1] / 2, E) + (loop(z[0], z[1] / 2, E) if k == 'cylinder' else [(0, z[1] / 2, 0)])
                for y in span(z[1] / 2, F)[1:-1]: face += loop(z[0] * (1 if k == 'cylinder' else .5 - y / z[1]) or 1, y, F)
            elif k == 'sphere' and z:
                for y in span(z[0], F * .7)[1:-1]: face += loop(math.sqrt(max(.01, z[0] ** 2 - y ** 2)), y, F * .7)
            elif k == 'ring' and len(z) >= 2: edge += [(x, q, y) for q in (-z[1], z[1]) for x, _, y in loop(z[0], 0, E)] + [(x, q, y) for r in (z[0] - z[1], z[0] + z[1]) if r > 0 for x, q, y in loop(r, 0, E)]
            elif k == 'pipe' and len(z) >= 3: edge += [q for y in (-z[2] / 2, z[2] / 2) for r in z[:2] if r for q in loop(r, y, E)]
            for a, d in zip(line, line[1:]): m = max(1, round(math.dist(a, d) / E)); edge += [[a[i] + (d[i] - a[i]) * t / m for i in range(3)] for t in range(m + 1)]
            if line: pos, rot = [0, 0, 0], [0, 0, 0]
            for pts, e in ((edge, 1), (face, 0)):
                for x, y, q in pts:
                    y, q = y * math.cos(rot[0]) - q * math.sin(rot[0]), y * math.sin(rot[0]) + q * math.cos(rot[0]); x, q = x * math.cos(rot[1]) + q * math.sin(rot[1]), -x * math.sin(rot[1]) + q * math.cos(rot[1]); x, y = x * math.cos(rot[2]) - y * math.sin(rot[2]), x * math.sin(rot[2]) + y * math.cos(rot[2])
                    v = (x + pos[0], y + pos[1], q + pos[2]); key = tuple(round(w / (E * .82)) for w in v)
                    if key not in seen: seen.add(key); out.append((*v, c, e))
        return out
    fine = .016; pts = sample(fine)
    while len(pts) > most: fine *= 1.09; pts = sample(fine)
    if len(pts) < 12: return []
    mid = [(min(p[i] for p in pts) + max(p[i] for p in pts)) / 2 for i in range(3)]; return [(p[0] - mid[0], p[1] - mid[1], p[2] - mid[2], p[3], p[4]) for p in pts]

def tint(c, s, main):
    m = re.fullmatch(r'#([0-9a-fA-F]{6})', c)
    if not m: return s.col('ink')
    r, g, b = (int(m[1][i:i + 2], 16) for i in (0, 2, 4)); hi, lo = max(r, g, b), min(r, g, b)
    if hi - lo < 46: return s.col('ink') if (hi > 120) == s.dark or hi <= 120 and not s.dark else s.col('soft')
    return s.col(min(('orange', 'yellow', 'blue', 'mint', 'pink', 'green', 'red'), key=lambda k: sum((a - int(DARK[k][i:i + 2], 16)) ** 2 for a, i in zip((r, g, b), (1, 3, 5)))))

def project(p, i, theme, phone=False):
    """One dropped-in project: its name, what it does, and its own 3D model turning."""
    main = p['colour'] if p['colour'] in SHOW else SHOW[i % len(SHOW)]; left = i % 2 == 0; W, H = (400, 540) if phone else (880, 430); s = Strip(p['slug'], W, H, theme, phone); N, T = 36, 12; pts = cloud(p['model'], 1150 if not phone else 760)
    cx, cy, k = (200, 390, 250) if phone else ((640 if left else 236), 244, 350); tx, tw = (13, 374) if phone else ((20, 400) if left else (470, 392)); fr = []
    if pts:
        wide = 2 * max(math.hypot(q[0], q[2]) for q in pts) or 1; tall = 2 * max(abs(q[1]) for q in pts); k = min((400 if not phone else 330) / wide, (H - 40 if not phone else 268) / (.94 * tall + .3 * wide)); cy = H / 2 if not phone else H - 148
        tones = {c: tint(c, s, main) for c in {q[3] for q in pts}}
        for f in range(N):
            a = TAU * f / N; ca, sa = math.cos(a), math.sin(a); G = {}
            for x, y, z, c, e in pts:
                X, Z = x * ca + z * sa, -x * sa + z * ca; G.setdefault((tones[c], Z > 0, e), []).append((cx + X * k, cy - y * k * .94 + Z * k * .30))
            fr.append(''.join(f'<path d="{"".join(f"M{x:.0f} {y:.0f}h0" for x, y in v)}" stroke="{c}" stroke-width="{((5 if e else 3.4) if near else (3.6 if e else 2.4)) * (.8 if phone else 1):.1f}"{"" if near else " opacity=\".55\""}/>' for (c, near, e), v in sorted(G.items(), key=lambda q: q[0][1:])))
    else: # no model in the file: a Lissajous figure of its own, worked out from the name
        h = sum(ord(c) * (j + 3) for j, c in enumerate(p['title'])); A, B = [(3, 2), (5, 4), (3, 4), (5, 6), (2, 1), (4, 3)][h % 6]
        for f in range(N): q = [(cx + k * .52 * math.sin(A * t + TAU * f / N), cy + k * .42 * math.sin(B * t)) for t in (TAU * j / 300 for j in range(300))]; fr.append(f'<path d="{"".join(f"M{x:.0f} {y:.0f}h0" for x, y in q)}" stroke="{s.col(main)}" stroke-width="{4 if phone else 5}"/>')
    s.frames(fr, T, 'md'); words = p['title'].split(); best = max(range(1, len(words) + 1), key=lambda n_: min(fit(l, tw + (60 if not phone and left else 0), 104 if n_ < 3 else 74) for l in split(words, n_)) * (1 if n_ < 3 else .8)) if len(words) > 1 else 1; L = split(words, min(best, 3)); tz = min(fit(l, tw, 104 if not phone else 70) for l in L); y = 12
    for l in L: y += tz * .94; s.text(tx - 3, y - tz * .1, l, tz, 'display', main)
    y += 30 if phone else 34; z = 16.5 if phone else 19
    if p['line']: y = s.para(tx, y, p['line'].rstrip('.') + ('' if p['line'][-1] in '।!?' else '.'), z, tw)
    if p['what'] and not phone and y < 270: y = s.para(tx, y + 12, sentence(p['what'], 170), 16.5, tw)
    if any(p['facts']): s.text(tx, min(H - 18, y + (14 if phone else 18)), '. '.join(f for f in p['facts'] if f) + '.', 15 if phone else 17, 'bold', 'ink')
    return s, f'{p["title"]}. {p["line"]}'

def split(words, k):
    if k <= 1: return [' '.join(words)]
    total = sum(map(len, words)); out, line = [], []
    for w in words:
        if line and len(out) < k - 1 and sum(map(len, line)) + len(w) / 2 > total / k: out.append(' '.join(line)); line = []
        line.append(w)
    return out + [' '.join(line)]

def sentence(t, most):
    out = ''
    for q in re.split(r'(?<=[.!?])\s+', t):
        if len(out) + len(q) > most: break
        out = f'{out} {q}'.strip()
    return out or short(t, most).rstrip('.') + '.'


def influx(theme, phone=False):
    W, H = (400, 268) if phone else (880, 210); s = Strip('influx', W, H, theme, phone); r = random.Random(3); tz = 66 if phone else 92; s.text(12 if phone else 17, tz * .8 + 6, 'INFLUX', tz, 'display', 'blue')
    s.para(14 if phone else 21, tz * .8 + (38 if phone else 48), 'An AI studio for people who make videos: scripts, images, short clips and trends. Built with team RADIENCE at a hackathon.', 16.5 if phone else 19, 372 if phone else 400)
    x0, base, st, m = (16, 250, 13, 7) if phone else (470, 176, 14, 11); s.style('@keyframes eq{0%,100%{transform:scaleY(.22)}50%{transform:scaleY(1)}}.eq{transform-origin:0 ' + str(base) + 'px;animation:eq 1.6s ease-in-out infinite}')
    for i in range(int((W - x0 - 10) / st) + 1):
        x = x0 + i * st; h = m * (.35 + .65 * abs(math.sin(i * .42) * math.cos(i * .17 + .6))) * st; k = ('blue', 'mint', 'pink', 'yellow')[(i // 7) % 4]
        s.add(f'<path class="eq" style="animation-duration:{1.1 + r.random() * 1.5:.2f}s;animation-delay:{-r.random() * 3:.2f}s" d="M{x} {base}V{n(base - (h * .8 if phone else h))}" stroke="{s.col(k)}" stroke-width="{7 if phone else 8}" stroke-dasharray="0 {st - 2}"/>')
    return s, 'INFLUX. An AI studio for creators, built with team RADIENCE at a hackathon.'


def linkrow(kind, colour):
    """Two short strips that sit side by side: open it, and read the code."""
    def draw(theme, phone=False):
        W, H = ((144, 256)[kind == 'code'], 58) if phone else ((317, 563)[kind == 'code'], 64); s = Strip(f'{kind}-{colour}', W, H, theme, phone); z = 17 if phone else 21; t = 'Read the code' if kind == 'code' else 'Open it live'; x = (4 if kind == 'code' else 14) if phone else (0 if kind == 'code' else 21); w = measure(t, z, 'bold')
        s.style('@keyframes run{to{stroke-dashoffset:-28}}.u{animation:run 1.4s linear infinite}').text(x, 26, t, z, 'bold', 'ink').add(f'<path class="u" d="M{x + 1} 38H{n(x + w)}" stroke="{s.col(colour)}" stroke-width="4.4" stroke-dasharray="0 7"/>'); return s, t
    return draw
