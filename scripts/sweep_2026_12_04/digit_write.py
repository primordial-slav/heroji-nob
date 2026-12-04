"""Words the scan broke with a digit or a sign for a letter (g0dine, Omolj1ca, Sr5in, ja1|uara), each read in context; the
words too garbled to read are left. python digit_write.py <root> [--write]"""
import json, sys, re, glob, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
MAP = {'g0dine': 'godine', 'k0d': 'kod', 'r0đen': 'rođen', 'r0ćen': 'rođen', 'g0d': 'god', 'Omolj1ca': 'Omoljica',
       'Sr5in': 'Srbin', 'Vo1vodina': 'Vojvodina', 'Sam6bor': 'Samobor', 'Sq1o': 'Selo', 'Komletin!cima': 'Komletincima',
       'Kragu]evca': 'Kragujevca', 'Srbi1a': 'Srbija', 'šatorsk0j': 'šatorskoj', 'korpus4a': 'korpusa',
       'ja1|uara': 'januara', 'ja|nuara': 'januara', 'ro1}en': 'rođen', 'Cp6iHH': 'Srbin', 'područ1u': 'području',
       'zam1enik': 'zamjenik', 'Pogig1uo': 'Poginuo', 'god1še': 'godine', 'god!še': 'godine', 'p01ibički': 'politički',
       'hra1brost': 'hrabrost', 'Pov1e': 'Polje', 'b!rigadi': 'brigadi', 'Rusi1a': 'Rusija', 'bri8ade': 'brigade',
       'rođe!n': 'rođen', 'rad1nik': 'radnik', 'Valjev1skot': 'Valjevskog', 'zemljorad1nik': 'zemljoradnik',
       'osnov1na': 'osnovna', 'av1gusta': 'avgusta', 'stuš1la': 'stupila', 't1etom': 'četom', 'Iv1ića': 'Ivića',
       'Posavotamnav1okom': 'Posavotamnavskom', 'č!an': 'član', 'Nafta!i': 'Naftali'}
SPECIAL = {'zemljoradnik1l ': 'zemljoradnik, ', 'rukovodš1ac21.': 'rukovodilac 21.', 'zeml*orad1šk': 'zemljoradnik'}
PAT = re.compile(r'(?<![\w|!\]}])(' + '|'.join(map(re.escape, sorted(MAP, key=len, reverse=True))) + r')(?![\w|!\]}])')
C = json.loads((ROOT / 'corrections.json').read_text(encoding='utf-8'))
pending = {}
for c in C:
    if c.get('action') == 'edit' and c['id'] >= 319000:
        for f, v in c['fields'].items():
            pending[(c['soldier_id'], f)] = v
nid = max(c['id'] for c in C if c['id'] < 322000) + 1
new, used = [], collections.Counter()
for f in sorted(glob.glob(str(ROOT / 'website/public/*-soldiers.json'))):
    for s in json.load(open(f, encoding='utf-8')):
        code = int(s['soldier_id'][:4])
        if code == 122 or 131 <= code <= 138:
            continue
        seen = []
        t = pending.get((s['soldier_id'], 'additional_info'), s.get('additional_info') or '')
        m = PAT.sub(lambda x: (seen.append(x.group(0)), MAP[x.group(0)])[1], t)
        for a, b in SPECIAL.items():
            if a in m:
                seen.append(a.strip()); m = m.replace(a, b)
        if m != t:
            used.update(seen)
            what = ', '.join(f'"{w}" {MAP.get(w) or SPECIAL.get(w) or SPECIAL.get(w + " ", "").strip()}' for w in sorted(set(seen)))
            new.append({'id': nid, 'action': 'edit', 'soldier_id': s['soldier_id'], 'fields': {'additional_info': m},
                        'reason': f"OCR error in the entry: {what} (a digit or a sign the scan read for a letter. Sweep 2026-12-04)"})
            nid += 1
print(len(new), 'records', sorted((set(MAP) | set(x.strip() for x in SPECIAL)) - set(used)), 'unused')
for x in new[:5]: print(x['soldier_id'], x['reason'][:90])
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
    assert not any(c['id'] >= new[0]['id'] and c['id'] < 322000 for c in C) and new[-1]['id'] < 322000
    C.extend(new)
    write_text(cf, json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
