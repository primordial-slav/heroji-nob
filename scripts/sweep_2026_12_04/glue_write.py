"""Words the scan ran together: a preposition and the place after it (kodLaćarka, uNOB, naSuvoj), a verb or "od" and the
date (poginuo21., od23.), and the pairs read by hand (boracbolničarka, poginuojula). A stray "i" before a place
(iMladenovac, iBeograd) is left: it may be a speck, not "i". python glue_write.py <root> [--write]"""
import json, sys, re, glob, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
HAND = {'boracbolničarka': 'borac bolničarka', 'boracranjen': 'borac ranjen', 'boracvodnik': 'borac vodnik',
        'brigadujuna': 'brigadu juna', 'dalmbrigadi': 'dalm. brigadi', 'diviziječlan': 'divizije član', 'domaja': 'do maja',
        'gaNijemci': 'ga Nijemci', 'kaoborac': 'kao borac', 'krajemjula': 'krajem jula', 'oddecembra': 'od decembra',
        'odjanuara': 'od januara', 'odjula': 'od jula', 'odjuna': 'od juna', 'odmarta': 'od marta',
        'odnovembra': 'od novembra', 'odseptembra': 'od septembra', 'poginuojanuara': 'poginuo januara',
        'poginuojula': 'poginuo jula', 'poginuojuna': 'poginuo juna', 'selaKrupac': 'sela Krupac', 'selaNovi': 'sela Novi',
        'stupioavgusta': 'stupio avgusta', 'četeFOS': 'čete FOS', 'četeKB': 'čete KB', 'četeOBJV': 'čete OBJV',
        'naDriniizmeđu': 'na Drini između', 'iDivizije': 'i Divizije', 'iSrbiju': 'i Srbiju', 'iŽivkom': 'i Živkom',
        'iCrne': 'i Crne', 'iJumadijske': 'Šumadijske', 'zaJlenik': 'zamenik', 'boracMrkaljs': 'borac Mrkaljs'}
HOLD = {'naOrugliciu', 'doMaha', 'zaJlenik'}
SPECIAL = {'u iNOB': 'u NOB'}
HP = re.compile(r'(?<![\w])(' + '|'.join(map(re.escape, sorted(HAND, key=len, reverse=True))) + r')(?![\w])')
P = re.compile(r'(?<![\w.])(u|na|iz|kod|od|sa|do|za|pri|blizu)([A-ZČĆŽŠĐ][a-zčćžšđ]{2,}|NOB|NOV|NOVJ|NOR|KPJ|SKOJ)(?![\w])')
D = re.compile(r'(?<![\w])([Rr]ođen|[Rr]ođena|[Pp]oginuo|[Pp]oginula|[Rr]anjen|[Rr]anjena|[Uu]mro|[Uu]mrla|[Nn]estao|od|do)(\d{1,2}\.)')
C = json.loads((ROOT / 'corrections.json').read_text(encoding='utf-8'))
pending = {}
for c in C:
    if c.get('action') == 'edit' and c['id'] >= 319000:
        for f, v in c['fields'].items():
            pending[(c['soldier_id'], f)] = v
LO, LIM = (340001, 345000) if '--hi' in sys.argv else (0, 322000)   # --hi: 05's block of 2026-12-04 (322000 was full)
nid = max([c['id'] for c in C if LO <= c['id'] < LIM] + [LO - 1]) + 1
new, used = [], collections.Counter()
for f in sorted(glob.glob(str(ROOT / 'website/public/*-soldiers.json'))):
    for s in json.load(open(f, encoding='utf-8')):
        code = int(s['soldier_id'][:4])
        if code == 122 or 131 <= code <= 138:
            continue
        seen = []
        t = pending.get((s['soldier_id'], 'additional_info'), s.get('additional_info') or '')
        m = t
        for a, b in SPECIAL.items():
            if a in m: seen.append(a); m = m.replace(a, b)
        m = HP.sub(lambda x: (seen.append(x.group(0)), HAND[x.group(0)])[1], m)
        m = P.sub(lambda x: x.group(0) if x.group(0) in HOLD else (seen.append(x.group(0)), x.group(1) + ' ' + x.group(2))[1], m)
        m = D.sub(lambda x: (seen.append(x.group(0)), x.group(1) + ' ' + x.group(2))[1], m)
        if m != t:
            used.update(seen)
            what = ', '.join(f'"{w}"' for w in sorted(set(seen)))
            new.append({'id': nid, 'action': 'edit', 'soldier_id': s['soldier_id'], 'fields': {'additional_info': m},
                        'reason': f"OCR error in the entry: {what} (two words the scan ran together. Sweep 2026-12-04)"})
            nid += 1
print(used.most_common(40))
print(len(new), 'records,', sum(used.values()), 'joins', collections.Counter(x['soldier_id'][:4] for x in new).most_common(6))
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
    assert not any(c['id'] >= new[0]['id'] and c['id'] < LIM for c in C) and new[-1]['id'] < LIM
    C.extend(new)
    write_text(cf, json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
