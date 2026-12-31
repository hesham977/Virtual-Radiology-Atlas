#!/usr/bin/env python3
"""Automatic check of the atlas: files, data, licences, links. Run from the root of the repository:
   python3 tools/check.py            files and data only (offline)
   python3 tools/check.py --online   also every outside link"""
import json, os, re, sys, glob, gzip
bad, n = [], {}
J = lambda p: json.load(open(p, encoding='utf-8'))
need = lambda p, who: os.path.isfile(p) or bad.append(f'missing file {p} ({who})')
OPEN = re.compile(r'public domain|cc0|cc by', re.I); links = {}
def lic(s, w):
    if not OPEN.search(s or '') or re.search(r'-n[cd]|noderiv|noncomm', s or '', re.I): bad.append(f'{w}: licence {s!r}')
# 1 studies
C = J('data-rad/cases.json'); LB = {}
for m in C:
    for c in C[m]:
        k = f"{m}_{c['id']}"; need(f'data-rad/{k}.json', k)
        if m == 'xr': continue
        for q in ('img', 'lab'): need(f'data-rad/{k}.{q}.bin.gz', k)
        S = J(f'data-rad/{k}.json'); LB[k] = {e['id']: e['n'] for e in S['labels']}; a, b, d = S['dim']
        for q in ('img', 'lab'):
            v = gzip.open(f'data-rad/{k}.{q}.bin.gz').read()
            if len(v) != a * b * d: bad.append(f'{k}: size of {q}')
            if q == 'lab' and set(v) - {0} - set(LB[k]): bad.append(f'{k}: outline without a name')
        if S['case'].get('gender') == 'f' and any('rostat' in x for x in LB[k].values()): bad.append(f'{k}: prostate in a woman')
        if S['case'].get('gender') == 'm' and any('terus' in x for x in LB[k].values()): bad.append(f'{k}: uterus in a man')
        for p in S.get('pts') or []:
            if not (0 <= p[1] < a and 0 <= p[2] < b and 0 <= p[3] < d): bad.append(f'{k}: point {p[0]} outside')
        if 'o' in S: lic(S['o']['l'][0], k); links.setdefault(S['o']['u'], k)
    n[m] = len(C[m])
# 2 films and ultrasound
F = J('data-film/index.json')['items']; fid = set()
for x in F:
    if x['id'] in fid: bad.append(f"film {x['id']} twice")
    fid.add(x['id']); need(f"data-film/img/{x['id']}.webp", x['id']); lic(x['lic'], x['id'])
    if x.get('v'): need(f"data-film/img/{x['id']}.mp4", x['id'])
    for f in ('t', 'ar', 'by', 'link', 'd', 'k', 'r'):
        if not x.get(f): bad.append(f"film {x['id']}: no {f}")
    for p in x['pts']:
        if not (0 <= p[1] <= 1000 and 0 <= p[2] <= 1000): bad.append(f"film {x['id']}: point {p[0]} outside")
    links.setdefault(x['link'], x['id'])
n['films'] = sum(x['m'] == 'x' for x in F); n['ultrasound'] = sum(x['m'] == 'u' for x in F); n['numbered'] = sum(x['m'] == 'c' for x in F); n['brain'] = sum(x['m'] == 'b' for x in F); n['cine'] = sum(bool(x.get('v')) for x in F)
# 3 questions, cases, lectures, scenes
L = J('data/learn.json'); Y = J('data/scenes.json'); H = J('data/path.json')
def view(v, w):
    if not v: return
    s = v['s']
    if s[:3] != 'xr_' and s not in LB: bad.append(f'{w}: unknown study {s}'); return
    if s[:3] == 'xr_': need(f'data-rad/{s}.json', w); return
    for e in v.get('h') or []:
        if isinstance(e, int) and e not in LB[s]: bad.append(f'{w}: label {e} not in {s}')
seen = set()
for i, q in enumerate(L['Q'] + L['C']):
    w = f"question {i + 1}" if i < len(L['Q']) else f"case {i + 1 - len(L['Q'])}"
    if len(q['o']) != 4 or len({o.lower() for o in q['o']}) != 4 or not 0 <= q['a'] < 4: bad.append(f'{w}: options')
    if not q.get('x') or len(q['w']) != 4 or any(not q['w'][k] for k in range(4) if k != q['a']): bad.append(f'{w}: explanation')
    if q.get('f','').startswith('q:'):
        if q['f'][2:] not in L.get('pics',{}): bad.append(f"{w}: size of {q['f']}")
        need(f"data/q/{q['f'][2:]}.webp", w)
    elif q.get('f') and q['f'] not in fid: bad.append(f"{w}: film {q['f']}")
    view(q.get('v'), w)
for i, l in enumerate(L['L']):
    for t in l['T']: view(t.get('v'), f"lecture {i + 1}: {t['t']}")
if len(H) != len(L['L']): bad.append('goals: number of lectures')
sets = {a for a, _ in L['sets']}; bad += [f'path: {h["q"]}' for h in H if h['q'] not in sets]; bad += [f'path: scene region {x}' for h in H for x in h['s'] if x not in {y['reg'] for y in Y}]
n['questions'] = len(L['Q']); n['kinds'] = {t: sum(q['t'] == t for q in L['Q']) for t in 'dica'}; n['cases'] = len(L['C']); n['topics'] = sum(len(l['T']) for l in L['L']); n['scenes'] = len(Y)
# 4 search and Arabic names
S = J('data/search.json'); A = J('data/names-ar.json')
for e in S['N']:
    if e['n'] not in A: bad.append(f"no Arabic name: {e['n']}")
    for s in e['s']:
        if s[0] not in LB or (s[3] if len(s) > 3 else 0) and s[3] not in LB[s[0]]: bad.append(f"search {e['n']}: {s}")
n['structures'] = len(S['N'])
# 5 program files
for f in glob.glob('*.js') + ['index.html']:
    t = open(f, encoding='utf-8').read(); n.setdefault('versions', set()).update(re.findall(r"\.(?:js|css|json)\?v=(r\d+)", t))
    for x in re.findall(r"""(?:from |import\(|src=|href=)['"]\.?/?([\w./-]+\.(?:js|css|png|svg|webp))""", t): need(x, f)
if len(n['versions']) != 1: bad.append(f"several versions: {n['versions']}")
print(n)
if '--online' in sys.argv:
    import urllib.request, concurrent.futures as cf
    def get(u):
        try: return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0 atlas-link-check'}), timeout=30).status
        except Exception as e: return getattr(e, 'code', str(e)[:60])
    with cf.ThreadPoolExecutor(3) as p:
        for u, r in zip(links, p.map(get, links)):
            if r in (404, 410): bad.append(f'link {u} ({links[u]}): {r}')
            elif r != 200: print('not checked', r, u)
print(f'{len(links)} source links'); print('\n'.join(bad) or 'No errors.'); sys.exit(bool(bad))
