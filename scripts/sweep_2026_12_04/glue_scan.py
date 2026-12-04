"""Two words the scan ran together (poginuokod, uNOB, rođen1920): a rare token that splits into a common word and a common
word (or a number); listed with the unit and a context."""
import json, sys, re, glob, collections
sys.stdout.reconfigure(encoding='utf-8')
L = r'A-Za-zčćžšđČĆŽŠĐ'
site = collections.Counter(); where = collections.defaultdict(list)
for f in glob.glob('website/public/*-soldiers.json'):
    for s in json.load(open(f, encoding='utf-8')):
        c = s['soldier_id'][:4]
        if c == '0122' or 131 <= int(c) <= 138: continue
        t = s.get('additional_info') or ''
        for m in re.finditer(r'(?<![%s0-9])[%s]+(?![%s0-9])' % (L, L, L), t):
            w = m.group(0); site[w] += 1
            if site[w] <= 3: where[w].append((c, t[max(0, m.start() - 25):m.end() + 20]))
rows = []
for w, n in site.items():
    if n > 3 or len(w) < 6: continue
    best = None
    for i in range(2, len(w) - 1):
        a, b = w[:i], w[i:]
        if a.islower() and b[:1].isupper() and site[a] >= 2000 and site[b] >= 30:
            sc = min(site[a], site[b] * 20)
        elif a.islower() and b.islower() and site[a] >= 2000 and site[b] >= 2000 and len(b) >= 3:
            sc = min(site[a], site[b])
        else:
            continue
        if not best or sc > best[0]: best = (sc, a, b)
    if best:
        rows.append((n, w, best[1] + ' ' + best[2], where[w][0][0], where[w][0][1]))
for r in sorted(rows, key=lambda r: r[1]): print(r)
print(len(rows), sum(r[0] for r in rows))
