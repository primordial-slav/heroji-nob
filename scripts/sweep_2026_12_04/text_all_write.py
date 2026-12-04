"""The other books' entry words text_all.py read (one OCR confusion, one common reading outside the book), each read in
context; the real words and nicknames held. python text_all_write.py <root> <text_all.json> <start> [--write]"""
import json, sys, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1]); START = int(sys.argv[3])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
HOLD = {'udarce', 'Dragaševcu', 'Padeš', 'pošt', 'Seša', 'Beša', 'Košutu', 'njec', 'radno', 'Minko', 'Kreca', 'Vinkovce',
        'Kozani', 'Ponja', 'Kaoca', 'krajiš', 'vodina', 'Srbn', 'rodcn', 'Kuni'}
OWN = {(3, 'rodcn'): 'rođen', (95, 'Kuni'): 'Kupi'}
SPECIAL = {(10, 'Srbn\\'): 'Srbin,'}     # "Srbn\ u NOB": the backslash a comma
d = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
new = []; nid = START
for code, v in sorted(d.items(), key=lambda x: int(x[0])):
    code = int(code)
    if code == 21:
        continue
    tab = {w: x[0] for w, x in v['table'].items() if w not in HOLD}
    tab.update({w: r for (c, w), r in OWN.items() if c == code})
    sp = {w: r for (c, w), r in SPECIAL.items() if c == code}
    if not tab and not sp:
        continue
    pat = re.compile(r'(?<![\w-])(' + '|'.join(map(re.escape, sorted(tab, key=len, reverse=True))) + r')(?![\w-])') if tab else None
    for s in json.loads((ROOT / 'website/public' / BRIGADE_CONFIGS[code]['json_file']).read_text(encoding='utf-8')):
        fields, seen = {}, []
        for f in ('additional_info', 'birth_place', 'death_place'):
            t = s.get(f) or ''
            m = t
            if pat:
                m = pat.sub(lambda x: (seen.append(x.group(0)), tab[x.group(0)])[1], m)
            for a, b in sp.items():
                if a in m:
                    seen.append(a); m = m.replace(a, b)
            if m != t:
                fields[f] = m
        if fields:
            what = ', '.join(sorted({f'"{w}" {tab.get(w) or sp.get(w)}' for w in seen}))
            new.append({'id': nid, 'action': 'edit', 'soldier_id': s['soldier_id'], 'fields': fields,
                        'reason': f"OCR error in the entry: {what} (one letter the scan confuses, c/e, n/r, rn/m, p/i; the one "
                                  f"reading the site's entries bear. Sweep 2026-12-04)"})
            nid += 1
for x in new:
    print(x['id'], x['soldier_id'], x['reason'][21:90], list(x['fields']))
print(len(new))
if '--write' in sys.argv:
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
    assert not any(START <= c['id'] < nid for c in C)
    C.extend(new)
    cf.write_text(json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
    print('written', START, nid - 1)
