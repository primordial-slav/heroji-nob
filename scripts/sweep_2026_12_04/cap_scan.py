"""Rare tokens one edit from one of the site's most common words (pogimuo, zemljoradnlk, bataljoma): a substitution, a
dropped or an added letter. Only tokens no other common word is one edit from."""
import json, sys, re, glob, collections
sys.stdout.reconfigure(encoding='utf-8')
L = 'abcdefghijklmnopqrstuvwxyzčćžšđABCDEFGHIJKLMNOPRSTUVZČĆŽŠĐ'
site = collections.Counter(); unit = collections.defaultdict(collections.Counter); ex = {}
for f in glob.glob('website/public/*-soldiers.json'):
    for s in json.load(open(f, encoding='utf-8')):
        c = s['soldier_id'][:4]
        if c == '0122' or 131 <= int(c) <= 138: continue
        t = s.get('additional_info') or ''
        for m in re.finditer(r'(?<![\w])[A-ZČĆŽŠĐ][a-zčćžšđ]+(?![\w])', t):
            w = m.group(0); site[w] += 1; unit[w][c] += 1
            ex.setdefault(w, c + ':' + t[max(0, m.start() - 25):m.end() + 15])
common = {w for w, n in site.items() if n >= 400 and len(w) >= 5}
def edits(w):
    out = set()
    for i in range(len(w) + 1):
        for ch in L:
            out.add(w[:i] + ch + w[i:])
            if i < len(w): out.add(w[:i] + ch + w[i + 1:])
        if i < len(w): out.add(w[:i] + w[i + 1:])
    return out
near = collections.defaultdict(set)
for c in common:
    for e in edits(c):
        if e != c: near[e].add(c)
rows = []
for w, n in site.items():
    if n <= 5 and w in near and len(near[w]) == 1 and len(w) >= 6:
        c = next(iter(near[w]))
        rows.append((c, w, n, dict(unit[w].most_common(2)), ex[w]))
for r in sorted(rows): print(r)
print(len(rows), sum(r[2] for r in rows))
places = set()
for f in glob.glob('data-extraction/zrtve-rata/zrtve-rata-1964-*-entries.json'):
    for e in json.load(open(f, encoding='utf-8')):
        for k in ('born_in', 'birth_place', 'died_in', 'death_place'):
            for p in re.split(r'[,()\s]+', e.get(k) or ''):
                if p: places.add(p)
keep = []
for c, w, n, u, e in rows:
    if w in places: continue
    if len(w) == len(c) and w[:-1] == c[:-1]: continue          # a case ending
    if len(w) == len(c) + 1 and w[:-1] == c: continue           # Beogradu / Beograd + a
    if len(w) + 1 == len(c) and c[:-1] == w: continue
    keep.append((c, w, n, u, e))
print('KEEP', len(keep), sum(k[2] for k in keep))
for k in keep: print('K', k[0], k[1], k[2], list(k[3])[:2], k[4][:70])
sys.path.insert(0, 'quality/places')
import gazetteer as G
idx, _ = G.load_geonames()
def known(w):
    f = G.fold(w)
    if f in idx: return True
    for end, rep in (('u', ''), ('u', 'a'), ('a', ''), ('e', 'a'), ('i', 'a'), ('om', ''), ('oj', 'a'), ('ima', 'i'), ('ama', 'e'), ('e', 'i'), ('i', 'e'), ('u', 'o'), ('a', 'o')):
        if f.endswith(end) and f[:len(f) - len(end)] + rep in idx: return True
    return False
strong = [k for k in keep if not known(k[1])]
print('STRONG', len(strong), sum(k[2] for k in strong))
for k in strong: print('S', k[0], k[1], k[2], list(k[3])[:2], k[4][:70])
