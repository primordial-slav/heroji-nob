"""Ćovdin (Ћовдин, Petrovac na Mlavi), whose Ћ the retyped books print as Н, К, Е, Б, Rg or Gg: Novdin, Kovdin, Eovdin,
Bovdin, Rgovdin, Ggovdino (the 1964 census: 18 men born "Ćovdin, Petrovac"). The text keeps its ending; the fields take
the village in the nominative. python covdin_write.py <root> [--write]"""
import json, sys, re, glob, os
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
# the printed form -> the place (its Ć the retyped books' Н, К, Е or Б), each checked against the census's villages
RULES = [(re.compile(r'(?<![\w])(?:[NKEB]|Rg|Gg)ovdin([a-z]*)'), 'Ćovdin', 'Ćovdin'),
         (re.compile(r'(?<![\w])[NKEB]upri(j[a-z]*)'), 'Ćupri', 'Ćuprija'),
         (re.compile(r'(?<![\w])[NKB]ićev(ac|cu|ca|cem|čan[a-z]*|ačk[a-z]*)(?![\w])'), 'Ćićev', 'Ćićevac'),
         (re.compile(r'(?<![\w])[BEN]usin(e|ama|i)(?=, Jajce)'), 'Ćusin', 'Ćusine'),
         (re.compile(r'(?<![\w])[NE]ićin(a|i|e)(?=, (?:Rutevac|Aleksinac))'), 'Ćićin', 'Ćićina'),
         (re.compile(r'(?<![\w])Nelije(?=(, zemljoradnik| u Zaplanju))'), 'Ćelije', 'Ćelije'),
         (re.compile(r'(?<![\w])Eatićima(?= kod Kaknja)'), 'Ćatićima', 'Ćatići')]
NOM = {'Ćupriji': 'Ćuprija', 'Ćuprije': 'Ćuprija', 'Ćupriju': 'Ćuprija', 'Ćićevcu': 'Ćićevac', 'Ćićevca': 'Ćićevac',
       'Ćatićima': 'Ćatići'}
cf = ROOT / 'corrections.json'
raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
nid = max(c['id'] for c in C if c['id'] < 322000) + 1
assert nid < 322000
pending = {}
for c in C:
    if c.get('action') == 'edit' and c['id'] >= 319000:
        for f, v in c['fields'].items():
            pending[(c['soldier_id'], f)] = v
new = []
for f in sorted(glob.glob(str(ROOT / 'website/public/*-soldiers.json'))):
    for s in json.load(open(f, encoding='utf-8')):
        if s['soldier_id'][:4] in ('0122',) or 131 <= int(s['soldier_id'][:4]) <= 138:
            continue
        fields, seen = {}, set()
        for k in ('additional_info', 'birth_place', 'death_place'):
            t = pending.get((s['soldier_id'], k), s.get(k) or '')
            m = t
            for rx, head, nom in RULES:
                if head in ('Ćovdin',) and k != 'additional_info':
                    m = rx.sub(lambda x: (seen.add(x.group(0)), nom)[1], m)
                elif head in ('Ćelije', 'Ćatićima'):
                    m = rx.sub(lambda x: (seen.add(x.group(0)), head)[1], m)
                else:
                    m = rx.sub(lambda x: (seen.add(x.group(0)), head + x.group(1))[1], m)
            if k != 'additional_info' and not re.match(r'(u|kod|na|pri|iz|blizu)\s', m):   # a phrase keeps its case
                m = re.sub(r'(?<![\w])(' + '|'.join(NOM) + r')(?![\w])', lambda x: NOM[x.group(1)], m)
            if m != t:
                fields[k] = m
        if fields:
            new.append({'id': nid, 'action': 'edit', 'soldier_id': s['soldier_id'], 'fields': fields,
                        'reason': f"OCR error in the place: {', '.join(sorted(seen))} (the retyped book prints the Ћ of Ćuprija, Ćićevac, "
                                  f"Ćovdin, Ćusine, Ćićina, Ćelije, Ćatići as Н, К, Е or Б; each a village of the 1964 census's). Sweep 2026-12-04"})
            nid += 1
for x in new[:6]:
    print(x['id'], x['soldier_id'], x['fields'])
print(len(new))
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    C.extend(new)
    write_text(cf, json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
