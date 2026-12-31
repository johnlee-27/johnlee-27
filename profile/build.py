"""python build.py [--fetch]: redraws the profile. Drop a project file into projects/ and run it (GitHub does this by itself)."""
import datetime, os, sys, urllib.request
from imports import *

USER, ART = 'johnlee-27', ROOT.parent / 'art'
HOWTO = '<!-- how to add a project -->'
G = f'https://github.com/{USER}/'
FIXED = [
    (hero, None), (signal, None),
    (rust, 'https://rust-in-peace.vercel.app', G + 'Rust-in-Peace', 'orange'),
    (nitelite, 'https://nitelite-lamp.vercel.app', G + 'Nite-Lite', 'yellow'),
    (tinkreel, 'https://tinkreel.netlify.app', G + 'Tinkreel', 'mint'),
    (venova, 'https://venova-kappa.vercel.app', G + 'StartupBuddy', 'yellow'),
    (visualiser, 'https://johnlee-27.github.io/EM-1-Mini-Project/', G + 'EM-1-Mini-Project', 'pink'),
    (influx, 'https://influx-studio.netlify.app', G + 'Influx', 'blue')]
LAST = [(chip, None), (activity, None), (city, f'https://github.com/{USER}?tab=repositories')]

def fetch():
    """The real contribution calendar. If GitHub does not answer, the last one stays."""
    q = '{user(login:"%s"){createdAt contributionsCollection{contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}' % USER; f = ROOT / 'data' / 'activity.json'
    try:
        r = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': q}).encode(), {'authorization': f'Bearer {os.environ["GITHUB_TOKEN"]}', 'user-agent': USER}); u = json.load(urllib.request.urlopen(r, timeout=30))['data']['user']
        days = [[d['date'], d['contributionCount']] for w in u['contributionsCollection']['contributionCalendar']['weeks'] for d in w['contributionDays'] if d['contributionCount']]
        if days and days != load('activity.json')['days']: f.write_text(json.dumps({'since': u['createdAt'][:10], 'until': datetime.date.today().isoformat(), 'days': days}), encoding='utf8')
    except Exception as e: print('Kept the last activity:', type(e).__name__)

def picture(name, alt, width='100%'):
    p = lambda k, m: f'<source media="{m}" srcset="art/{name}{k}.svg">'
    return f'<picture>{p("-phone-dark", "(max-width: 600px) and (prefers-color-scheme:dark)")}{p("-phone-light", "(max-width: 600px)")}{p("-dark", "(prefers-color-scheme: dark)")}<img align="top" src="art/{name}-light.svg" width="{width}" alt="{html.escape(alt)}"></picture>'

def link(url, inner): return f'<a href="{html.escape(url)}">{inner}</a>' if url else inner

def main():
    if '--fetch' in sys.argv: fetch()
    ART.mkdir(exist_ok=True); kept, rows, drawn = set(), [], {}
    def draw(f):
        for phone in (False, True):
            for theme in ('dark', 'light'): s, alt = f(theme, phone); s.save(ART, alt); kept.add(f'{s.name}{"-phone" if phone else ""}-{theme}.svg')
        return s.name, alt
    def pair(site, code, colour):
        out = ''
        for kind, url, w in (('open', site, '36%'), ('code', code, '64%')):
            if url: k = drawn.get((kind, colour)) or drawn.setdefault((kind, colour), draw(linkrow(kind, colour))); out += link(url, picture(*k, w))
        return out
    for f, site, *more in FIXED:
        rows.append(link(site, picture(*draw(f))))
        if more: rows.append(pair(site, *more))
    seen, i = set(), 0
    for path in sorted((ROOT.parent / 'projects').iterdir()):
        if path.suffix.lower() not in ('.txt', '.md', '.json', '.zip') or path.name == 'README.md' and HOWTO in path.read_text(encoding='utf8', errors='replace'): continue
        try: got = read(path)
        except Exception as e: got = []; print('::warning::', path.name, type(e).__name__, e)
        print(path.name, '->', ', '.join(p['title'] for p in got) or 'nothing I could read')
        for p in got:
            p['slug'] = 'project-' + (re.sub(r'[^a-z0-9]+', '-', p['title'].lower()).strip('-') or f'n{i + 1}')
            if p['slug'] in seen: continue
            try: row = picture(*draw(lambda theme, phone, p=p, i=i: project(p, i, theme, phone)))
            except Exception as e: print('::warning::', p['title'], type(e).__name__, e); continue
            seen.add(p['slug']); c = p['colour'] if p['colour'] in SHOW else SHOW[i % len(SHOW)]; rows.append(link(p['site'] or p['code'], row))
            if p['site'] and p['code']: rows.append(pair(p['site'], p['code'], c))
            i += 1
    for f, site in LAST: rows.append(link(site, picture(*draw(f))))
    for f in ART.glob('*.svg'):
        if f.name not in kept: f.unlink()
    (ROOT.parent / 'README.md').write_text('<!-- Drawn by profile/build.py. To add a project, drop its file into projects/. -->\n<p align="center">\n' + '\n'.join(rows) + '\n</p>\n', encoding='utf8')
    print(len(rows), 'rows,', len(kept), 'pictures,', sum(f.stat().st_size for f in ART.glob('*.svg')) // 1024, 'KB')

if __name__ == '__main__': main()
