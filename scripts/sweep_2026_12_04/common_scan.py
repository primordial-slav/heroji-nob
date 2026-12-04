"""Rare tokens one edit from one of the site's most common words (pogimuo, zemljoradnlk, bataljoma): a substitution, a
dropped or an added letter. Only tokens no other common word is one edit from."""
import json, sys, re, glob, collections
sys.stdout.reconfigure(encoding='utf-8')
L = 'abcdefghijklmnopqrstuvwxyzčćžšđ'
site = collections.Counter(); unit = collections.defaultdict(collections.Counter); ex = {}
for f in glob.glob('website/public/*-soldiers.json'):
    for s in json.load(open(f, encoding='utf-8')):
        c = s['soldier_id'][:4]
        if c == '0122' or 131 <= int(c) <= 138: continue
        t = s.get('additional_info') or ''
        for m in re.finditer(r'(?<![\w])[a-zčćžšđ]+(?![\w])', t):
            w = m.group(0); site[w] += 1; unit[w][c] += 1
            ex.setdefault(w, c + ':' + t[max(0, m.start() - 25):m.end() + 15])
common = {w for w, n in site.items() if n >= 1500 and len(w) >= 5}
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
