"""Places of the census whose caron (first letter or any) the scan lost: the site's word equals the place stripped of carons,
the stripped form is no census place and no word the site prints with carons elsewhere less often. Per unit: how often the unit
prints the place right, so a book typed without carons shows."""
import json, sys, re, glob, collections
sys.stdout.reconfigure(encoding='utf-8')
STRIP = str.maketrans('ČĆŠŽĐčćšžđ', 'CCSZDccszd')
places = collections.Counter()
for f in glob.glob('data-extraction/zrtve-rata/zrtve-rata-1964-*-entries.json'):
    for e in json.load(open(f, encoding='utf-8')):
        for p in re.split(r'[,()]', e.get('born_in') or e.get('birth_place') or ''):
            p = p.strip()
            if p: places[p] += 1
bare = collections.defaultdict(collections.Counter)
for p, n in places.items():
    if p.translate(STRIP) != p: bare[p.translate(STRIP)][p] += n
site = collections.Counter(); unit = collections.defaultdict(collections.Counter)
for f in glob.glob('website/public/*-soldiers.json'):
    for s in json.load(open(f, encoding='utf-8')):
        c = s['soldier_id'][:4]
        if c == '0122' or 131 <= int(c) <= 138: continue
        for k in ('additional_info', 'birth_place', 'death_place'):
            for w in re.findall(r'[A-Za-zčćžšđČĆŽŠĐ]+', s.get(k) or ''):
                site[w] += 1; unit[w][c] += 1
rows = []
for b, cand in bare.items():
    if b in places or len(b) < 5 or b not in site: continue
    p, n = cand.most_common(1)[0]
    if n < 5 or (len(cand) > 1 and cand.most_common(2)[1][1] * 5 > n): continue
    rows.append((site[b], b, p, n, site.get(p, 0), dict(unit[b].most_common(4))))
for r in sorted(rows, reverse=True): print(r)
print(len(rows), sum(r[0] for r in rows))
if '--ctx' in sys.argv:
    want = {r[1] for r in rows}
    ctx = collections.defaultdict(list)
    for f in glob.glob('website/public/*-soldiers.json'):
        for s in json.load(open(f, encoding='utf-8')):
            c = s['soldier_id'][:4]
            if c == '0122' or 131 <= int(c) <= 138: continue
            t = s.get('additional_info') or ''
            for m in re.finditer(r'[A-Za-zčćžšđČĆŽŠĐ]+', t):
                if m.group(0) in want and len(ctx[m.group(0)]) < 2:
                    ctx[m.group(0)].append(c + ':' + t[max(0, m.start() - 25):m.end() + 20].replace('\n', ' '))
    for r in sorted(rows, reverse=True):
        print(r[0], r[1], '>', r[2], ' || '.join(ctx[r[1]]))
