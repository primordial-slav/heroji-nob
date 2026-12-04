"""Capitalized words one letter off a common place or word of the site (Vlasotipce, Mitrovipa, Smederevska Palaika,
Ćentralnoj, Mosoirskog), found by cap_scan.py: the rare form (5 times at most) is no census place, no GeoNames name in any
case, no case ending of the common word, and one edit from exactly one common word (400+). Each read in context; real
villages, surnames, nicknames and maiden names held. python cap_write.py <root> <cap_strong.txt> [--write]"""
import json, sys, re, glob, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
HOLD = set('''Pakovu Gorenjoj Batica Pravnik Dronja Velija Bibnik Platina Prolja Subotinca Velimo Sloveiac Đakovcu Veljkom
Bijeljinca Slovinac Čipovo Srbima Velina Bračko Milinovac Ponivo Brigadne Natina Gradanica Burđevac Šionica Koprivinica
Goricna Subotina Roćena Pakovec Plijevlja Koslije Veličko Poginuto Gobica Vrtovec Bijelovar Badnja Oračac Vugorac
Brigadnu Rovačica Zbornika Cijelo Janski Veljka Vakovu Savinae Sokoloc Peitrovac Morenica Nemica Raljevu Mešković Panova
Bogajić Klasenica Miladovac Govica Stavinje Lukarac Đurđenac Otoška Spanski Stoćac Graduška Slovenec Hibnik Gojica
Mijanovac Monica Retković Kozenica Bolnik Kolešin Čojnik Goriza Ninkovci Mestar Velimi Sreska'''.split())
TARGET = {'Stubotica': 'Stubica', 'Bctina': 'Betina', 'Pljevaja': 'Pljevalja', 'Baiina': 'Bajina', 'Bagina': 'Babina'}
pairs = {}
for line in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines():
    if not line.startswith('S '):
        continue
    _, c, w = line.split()[:3]
    if w in HOLD:
        continue
    pairs[w] = TARGET.get(w, c)
PAT = re.compile(r'(?<![\w])(' + '|'.join(sorted(pairs, key=len, reverse=True)) + r')(?![\w])')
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
        fields, seen = {}, []
        for k in ('additional_info', 'birth_place', 'death_place'):
            t = pending.get((s['soldier_id'], k), s.get(k) or '')
            m = PAT.sub(lambda x: (seen.append(x.group(0)), pairs[x.group(0)])[1], t)
            if m != t:
                fields[k] = m
        if fields:
            used.update(seen)
            what = ', '.join(f'"{w}" {pairs[w]}' for w in sorted(set(seen)))
            new.append({'id': nid, 'action': 'edit', 'soldier_id': s['soldier_id'], 'fields': fields,
                        'reason': f"OCR error in the entry: {what} (one letter of a place or word misread. Sweep 2026-12-04)"})
            nid += 1
print(len(pairs), 'words,', len(new), 'records,', sum(used.values()), 'mends; unused:', sorted(set(pairs) - set(used))[:20])
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
    assert not any(c['id'] >= new[0]['id'] and c['id'] < LIM for c in C) and new[-1]['id'] < LIM
    C.extend(new)
    write_text(cf, json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
