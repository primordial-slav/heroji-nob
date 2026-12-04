"""Common lowercase words with a caron lost (roden, ucitelj, clan): the bare word is rare and the caron'd word common on the
site; per unit how the unit prints it right and wrong, so a book typed without carons shows."""
import json, sys, re, glob, collections
sys.stdout.reconfigure(encoding='utf-8')
STRIP = str.maketrans('ČĆŠŽĐčćšžđ', 'CCSZDccszd')
site = collections.Counter(); unit = collections.defaultdict(collections.Counter)
for f in glob.glob('website/public/*-soldiers.json'):
    for s in json.load(open(f, encoding='utf-8')):
        c = s['soldier_id'][:4]
        if c == '0122' or 131 <= int(c) <= 138: continue
        for w in re.findall(r'(?<![A-Za-zčćžšđČĆŽŠĐ])[a-zčćžšđ]+(?![A-Za-zčćžšđČĆŽŠĐ])', s.get('additional_info') or ''):
            site[w] += 1; unit[w][c] += 1
best = {}
for w, n in site.items():
    b = w.translate(STRIP)
    if b != w and (b not in best or site[best[b]] < n): best[b] = w
rows = []
for b, w in best.items():
    if b in site and len(b) >= 4 and site[w] >= 20 * site[b] and site[b] >= 2:
        rows.append((site[b], b, w, site[w], dict(unit[b].most_common(4))))
for r in sorted(rows, reverse=True): print(r)
print(len(rows), sum(r[0] for r in rows))
