"""Places whose caron the scan lost (Sabac, Sipovo, Zabalj, Cačak, Sentrupert): the site's word is a village of the 1964
census with one or more of its carons missing, the bare form is no census place, and the census reads it one way. Real
words, nicknames, surnames and locatives of other places are held (HOLD, read in context).
python caron_write.py <root> [--list] [--write]"""
import json, sys, re, glob, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
STRIP = str.maketrans('ČĆŠŽĐčćšžđ', 'CCSZDccszd')
HOLD = {
    # real words, a club, other places with the bare spelling
    'Borac', 'Borca', 'Vodenica', 'Nedelja', 'Zagrade', 'Zavode', 'Brdani', 'Padene', 'Pecani', 'Crnice', 'Decani',
    'Precno', 'Rastes', 'Konice', 'Mihaljevici', 'Celije', 'Raska', 'Lovca', 'Crnca', 'Vinca', 'Susine',
    # nicknames and surnames ("zvani Skale", "Tine Zeleznik", "zvana Tolic")
    'Skale', 'Taras', 'Mance', 'Zeleznik', 'Vukovic', 'Tolic', 'Bunic', 'Krize', 'Ljubac', 'Skopljak',
    # locatives and genitives of other places ("u Mitrovici", "u Petkovici", "iz Orlovaca")
    'Mitrovici', 'Sokolovici', 'Petkovici', 'Markovici', 'Ratkovici', 'Marici', 'Ilici', 'Popovici', 'Berkovici',
    'Rodici', 'Konjevici', 'Jugovici', 'Miljkovici', 'Banovici', 'Crnici', 'Orlovaca', 'Konjusa', 'Zaklopaca',
    # the 14. srednjobosanska prints "(opština Žepce)" 249 times: the book's own form; Celić a nickname too
    'Žepce', 'Celić',
}
# "-ici" for "-ići" is as often the locative of a place in -ica (u Tomašici, u Đakovici): only these, read in context
ICI = {'Babici', 'Sovici', 'Uzici', 'Tubici', 'Ramici', 'Bakici', 'Barici', 'Veselici', 'Sabici', 'Rakelici'}
places = collections.Counter()
for f in glob.glob(str(ROOT / 'data-extraction/zrtve-rata/zrtve-rata-1964-*-entries.json')):
    for e in json.load(open(f, encoding='utf-8')):
        for p in re.split(r'[,()]', e.get('born_in') or e.get('birth_place') or ''):
            p = p.strip()
            if p: places[p] += 1
bare = collections.defaultdict(collections.Counter)
for p, n in places.items():
    if p.translate(STRIP) != p: bare[p.translate(STRIP)][p] += n
CAR = re.compile('[ČĆŠŽĐčćšžđ]')
def reading(w):
    """The census place this word is with carons lost, or None."""
    if w in HOLD or (w.endswith('ici') and w not in ICI) or w in places or len(w) < 5 or not w[0].isupper():
        return None
    cand = bare.get(w.translate(STRIP))
    if not cand:
        return None
    (p, n), *rest = cand.most_common(2)
    if n < 5 or (rest and rest[0][1] * 5 > n) or p == w:
        return None
    # the word's own carons must all be the place's (Cačak -> Čačak, never Čačak -> Cačak)
    if any(a != b and a not in 'CSZDcszd' for a, b in zip(w, p)) or len(CAR.findall(w)) >= len(CAR.findall(p)):
        return None
    return p
C = json.loads((ROOT / 'corrections.json').read_text(encoding='utf-8'))
pending = {}
for c in C:
    if c.get('action') == 'edit' and c['id'] >= 319000:
        for f, v in c['fields'].items():
            pending[(c['soldier_id'], f)] = v
# common words with the caron lost, each bare form 20 times rarer on the site than the right one and no word of its own
WORDS = {'roden': 'rođen', 'cete': 'čete', 'ceti': 'četi', 'vodenim': 'vođenim', 'domacica': 'domaćica',
         'oslobodenja': 'oslobođenja', 'clan': 'član', 'krajiske': 'krajiške', 'duznostima': 'dužnostima'}
WL = re.compile(r'(?<![\w-])(' + '|'.join(WORDS) + r')(?![\w-])')
W = re.compile(r'(?<![\w-])[A-ZČĆŠŽĐ][a-zčćšžđ]+(?![\w-])')
new, seen_all, memo = [], collections.Counter(), {}
LO, LIM = (340001, 345000) if '--hi' in sys.argv else (0, 322000)   # --hi: 05's block of 2026-12-04 (322000 was full)
nid = max([c['id'] for c in C if LO <= c['id'] < LIM] + [LO - 1]) + 1
for f in sorted(glob.glob(str(ROOT / 'website/public/*-soldiers.json'))):
    for s in json.load(open(f, encoding='utf-8')):
        code = int(s['soldier_id'][:4])
        if code == 122 or 131 <= code <= 138:
            continue
        fields, seen = {}, set()
        for k in ('additional_info', 'birth_place', 'death_place'):
            t = pending.get((s['soldier_id'], k), s.get(k) or '')
            def sub(m):
                w = m.group(0)
                if w not in memo: memo[w] = reading(w)
                if memo[w] and not re.search(r'(zvan[ia]|zv\.)\s*$', m.string[:m.start()]):   # a nickname stays
                    seen.add(w); seen_all[(w, memo[w])] += 1
                    return memo[w]
                return w
            m = W.sub(sub, t)
            if k == 'additional_info':
                m = WL.sub(lambda x: (seen.add(x.group(0)), seen_all.update([(x.group(0), WORDS[x.group(0)])]),
                                      memo.setdefault(x.group(0), WORDS[x.group(0)]))[2], m)
            if m != t:
                fields[k] = m
        if fields:
            what = ', '.join(f'"{w}" {memo[w]}' for w in sorted(seen))
            new.append({'id': nid, 'action': 'edit', 'soldier_id': s['soldier_id'], 'fields': fields,
                        'reason': f"OCR error in the entry: {what} (the scan lost the caron; each place a village of the 1964 census's. "
                                  f"Sweep 2026-12-04)"})
            nid += 1
if '--list' in sys.argv:
    for (w, p), n in seen_all.most_common():
        print(n, w, p)
print(len(new), 'records,', len(seen_all), 'words', collections.Counter(x['soldier_id'][:4] for x in new).most_common(8))
if '--write' in sys.argv:
    assert new and new[-1]['id'] < LIM
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
    assert not any(c['id'] >= new[0]['id'] and c['id'] < LIM for c in C)
    C.extend(new)
    write_text(cf, json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
