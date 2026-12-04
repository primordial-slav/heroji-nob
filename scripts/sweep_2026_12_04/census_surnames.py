"""Surnames the scan broke, settled by the 1964 census (Boldinovtć, Podgomik, Petemelj): a unit record whose surname is rare
on the site, and a census entry of the same given name, the same village, birth year within one and death year equal, whose
surname is common and one OCR confusion away. python census_surnames.py <root> <out.json>"""
import json, sys, re, glob, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
SKIP = {122, 131, 132, 133, 134, 135, 136, 137, 138}

def lev(a, b):
    if abs(len(a) - len(b)) > 3:
        return 9
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]

def vstem(place):
    w = re.split(r'[,()\s]+', (place or '').strip())
    w = [x for x in w if x and x[0].isupper() and x not in ('Gornji', 'Donji', 'Veliki', 'Mali', 'Gornje', 'Donje', 'Velika', 'Mala', 'Novi', 'Stari', 'Nova', 'Stara', 'Sveti', 'Sv.')]
    return w[0][:4].lower() if w else ''

census = collections.defaultdict(list)
for f in glob.glob(str(ROOT / 'data-extraction' / 'zrtve-rata' / 'zrtve-rata-1964-*-entries.json')):
    book = Path(f).name.replace('-entries.json', '')
    for e in json.loads(Path(f).read_text(encoding='utf-8')):
        if e.get('birth_year'):
            census[(e['first_name'], e['birth_year'])].append((book, e))
print('census surnames', len(census))

fn = collections.Counter()
recs = []
for code, cfg in sorted(BRIGADE_CONFIGS.items()):
    if code in SKIP:
        continue
    p = ROOT / 'website' / 'public' / cfg['json_file']
    if not p.exists():
        continue
    for s in json.loads(p.read_text(encoding='utf-8')):
        fn[s.get('last_name', '')] += 1
        if s['soldier_id'][4:].startswith('9'):
            continue
        if any((o.get('ref_book') or '').startswith('zrtve-rata-1964') for o in s.get('other_sources') or []):
            continue
        if s.get('birth_year'):
            recs.append({k: s.get(k) for k in ('soldier_id', 'last_name', 'first_name', 'fathers_name', 'birth_year',
                                                'birth_place', 'death_date', 'additional_info')})
for book_e in census.values():
    for b, e in book_e:
        pass
cfn = collections.Counter(e['last_name'] for v in census.values() for b, e in v)
out = []
for r in recs:
    f = r['last_name'] or ''
    if fn[f] > 2 or len(f) < 4:
        continue
    vs = vstem(r['birth_place'])
    dy = (re.search(r'(19\d\d)', r['death_date'] or '') or [None, None])[1] if r['death_date'] else None
    cands = []
    for yy in (-1, 0, 1):
        try: cands += census.get((r['first_name'], str(int(r['birth_year']) + yy)), [])
        except ValueError: pass
    for b, e in cands:
        try:
            if abs(int(e['birth_year']) - int(r['birth_year'])) > 1:
                continue
        except ValueError:
            continue
        if not vs or vstem(e.get('born_in')) != vs:
            continue
        if dy and e.get('death_year') and e['death_year'] != dy:
            continue
        g = e['last_name']
        if g == f or cfn[g] + fn[g] < 5:
            continue
        d = lev(f.lower(), g.lower())
        if d <= 2 and f[:1].lower() == g[:1].lower():
            out.append({**r, 'census': e['soldier_id'], 'book': b, 'cname': e['name'], 'cname_first': g, 'cname_last': g,
                        'cborn': e.get('born_in'), 'cyear': e['birth_year'], 'cdeath': e.get('death_year'), 'd': d})
print(len(out))
for x in out:
    print(x['soldier_id'], x['last_name'], x['first_name'], '->', x['cname'], '|', x['birth_year'], x['birth_place'],
          '|', x['cname'], x['cyear'], x['cborn'], x['cdeath'])
Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
