"""Draws every strip of the profile as an animated SVG. Standard library only."""
import json, math, base64, random, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
load = lambda name: json.loads((ROOT / 'data' / name).read_text(encoding='utf8'))
WIDTHS = load('widths.json')
FONT = {n: base64.b64encode((ROOT / 'fonts' / f'{n}.woff2').read_bytes()).decode() for n in ('display', 'text', 'bold')}

DARK = dict(ink='#f4f5f7', soft='#a9b0bd', dim='#3a4150', grid='#1d232d', bg='#0d1117', orange='#ff5a2a', yellow='#ffc81f', blue='#6d8bff', mint='#4df0d4', pink='#ff6fb1', green='#4fe08a', red='#ff4d4d', hot='#fff1dc')
LIGHT = dict(ink='#0f1218', soft='#565e6c', dim='#c3c9d4', grid='#e6e9ef', bg='#ffffff', orange='#f0420f', yellow='#f0a200', blue='#2643ff', mint='#00a98d', pink='#e0368a', green='#0b9a50', red='#e02424', hot='#ffa51f')

n = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.') if '.' in f'{v:.1f}' else f'{v:.1f}'
esc = lambda s: html.escape(str(s), quote=False)


class Strip:
    def __init__(self, name, w, h, theme, phone=False):
        self.name, self.w, self.h, self.dark, self.phone = name, w, h, theme == 'dark', phone
        self.c = DARK if self.dark else LIGHT
        self.theme, self.css, self.out, self.fonts, self.uid = theme, [], [], set(), 0

    def add(self, s): self.out.append(s); return self
    def style(self, s): self.css.append(s); return self
    def col(self, k): return self.c.get(k, k)

    def text(self, x, y, s, size, face='text', fill='ink', anchor='start', track=None, extra=''):
        s = str(s); self.fonts.add(face); track = track if track is not None else (-.045 if face == 'display' else -.005)
        self.add(f'<text class="{face[0]}" x="{n(x)}" y="{n(y)}" font-size="{n(size)}" fill="{self.col(fill)}"' + (f' text-anchor="{anchor}"' if anchor != 'start' else '') + (f' letter-spacing="{track * size:.2f}"' if track else '') + f' {extra}>{s if "<tspan" in s else esc(s)}</text>')
        return self

    def para(self, x, y, s, size, width, lead=1.42, face='text', fill='soft'):
        for i, l in enumerate(wrap(s, size, width, face)): self.text(x, y + i * size * lead, l, size, face, fill)
        return y + len(wrap(s, size, width, face)) * size * lead

    def dots(self, pts, fill, r, cls='', extra=''):
        """pts: [(x, y)]. One path, however many dots: each is a round cap on a line with no length."""
        if pts: self.add(f'<path d="{"".join(f"M{n(x)} {n(y)}h0" for x, y in pts)}" stroke="{self.col(fill)}" stroke-width="{n(r * 2)}"' + (f' class="{cls}"' if cls else '') + f' {extra}/>')
        return self

    def frames(self, items, seconds, label):
        """items: SVG strings shown one after the other, for ever."""
        N = len(items); k = f'{label}'
        self.style(f'.{k}{{visibility:hidden;animation:{k} {seconds}s step-end infinite}}@keyframes {k}{{0%{{visibility:visible}}{100 / N:.3f}%{{visibility:hidden}}}}')
        for i, s in enumerate(items): self.add(f'<g class="{k}" style="animation-delay:{-seconds + seconds * i / N:.3f}s"{" data-first=\"1\"" if i == 0 else ""}>{s}</g>')
        self.style(f'@media(prefers-reduced-motion:reduce){{.{k}{{animation:none}}.{k}[data-first]{{visibility:visible}}}}')
        return self

    def waves(self, name, count, seconds, frm, to, ease='ease-in-out'):
        """count classes that do the same thing one after the other, so a wave runs through whatever uses them."""
        self.style(f'@keyframes {name}{{0%,100%{{{frm}}}50%{{{to}}}}}' + ''.join(f'.{name}{i}{{animation:{name} {seconds}s {ease} {-seconds * i / count:.2f}s infinite}}' for i in range(count)))
        return self

    def save(self, folder, alt):
        faces = ''.join(f'@font-face{{font-family:{f[0]}{f[0]};src:url(data:font/woff2;base64,{FONT[f]})}}.{f[0]}{{font-family:{f[0]}{f[0]},sans-serif}}' for f in sorted(self.fonts))
        still = '@media(prefers-reduced-motion:reduce){*{animation-play-state:paused!important}}'
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" role="img" aria-label="{html.escape(alt)}"><style>{faces}path,line,polyline{{fill:none;stroke-linecap:round}}{"".join(self.css)}{still}</style>{"".join(self.out)}</svg>'
        f = f'{self.name}{"-phone" if self.phone else ""}-{self.theme}.svg'; (Path(folder) / f).write_text(svg, encoding='utf8'); return len(svg)


def measure(s, size, face='text', track=None):
    t = track if track is not None else (-.045 if face == 'display' else -.005)
    return sum(WIDTHS[face].get(c, 1.05 if ord(c) > 255 else .6) + t for c in s) * size

def wrap(s, size, width, face='text'):
    out, line = [], ''
    for w in s.split():
        if line and measure(f'{line} {w}', size, face) > width: out.append(line); line = w
        else: line = f'{line} {w}'.strip()
    return out + ([line] if line else [])

def fit(s, width, top, face='display'): return min(top, width / measure(s, 1, face))

def cols(points): return ''.join(f'M{n(x)} {n(y0)}V{n(y1)}' for x, y0, y1 in points)
