"""Words in one unit's entries that are one OCR confusion from a word the same book prints 40+ times (Brngadi for Brigadi,
aprnjta for aprila): the rare word printed at most twice, the common one 40 times as often. python bio_words.py <unit file>"""
import json, sys, re, collections
sys.stdout.reconfigure(encoding='utf-8')
L = json.load(open(sys.argv[1], encoding='utf-8'))
W = re.compile(r"[A-Za-zčćžšđČĆŽŠĐ]+")
cnt = collections.Counter()
where = collections.defaultdict(list)
for s in L:
    for w in W.findall(s.get('additional_info') or ''):
        cnt[w] += 1
        where[w].append(s['soldier_id'])
common = {w: n for w, n in cnt.items() if n >= 40 and len(w) >= 4}
AL = 'abcdefghijklmnoprstuvzčćžšđj'

def near(w):
    for i in range(len(w) + 1):
        for c in AL:
            yield w[:i] + c + w[i:]
        if i < len(w):
            yield w[:i] + w[i + 1:]
            for c in AL:
                yield w[:i] + c + w[i + 1:]
    for i in range(len(w) - 1):
        yield w[:i] + w[i + 1] + w[i] + w[i + 2:]

out = []
for w, n in cnt.items():
    if n > 2 or len(w) < 5 or w in common:
        continue
    cands = {v for v in near(w) if v in common and common[v] >= 40 * n}
    # two letters for one (rn for m, nj for il), as OCR does
    for i in range(len(w) - 1):
        for c in AL:
            v = w[:i] + c + w[i + 2:]
            if v in common and common[v] >= 40 * n:
                cands.add(v)
    if len(cands) == 1:
        v = cands.pop()
        out.append((w, v, n, common[v], where[w][:4]))
out.sort(key=lambda x: -x[3])
for x in out:
    print(*x)
print(len(out))
