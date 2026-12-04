"""Signs the scan left inside places (Ž\\gaanja, S\\rčin, drugo| polovini), read on the page crops: the entry and its
field mended. python signs_write.py <root> [--write]"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
# id: (slips in additional_info [(old, new)], fields set, what the page shows)
FIX = {
    '0011000179': ([('Ž\\gaanja', 'Županja')], {'death_place': 'Otok, Županja'}, '"Ž\\gaanja" for Županja'),
    '0011000615': ([('V\\/kovar', 'Vukovar')], {'death_place': 'Sotin, Vukovar'}, '"V\\/kovar" for Vukovar'),
    '0057002092': ([('S\\rčin', 'Surčin')], {'birth_place': 'Surčin, Zemun'}, '"S\\rčin" for Surčin'),
    '0042000349': ([('drugo| polovini', 'drugoj polovini')], {'death_place': 'na Milan planini'}, '"drugo| polovini" for drugoj polovini (the field had taken "u drugo| polovini" as part of the place)'),
    '0028000192': ([('Manastira * Moračkog', 'Manastira Moračkog')], {'death_place': 'kod Manastira Moračkog'}, 'a stray "*" in "kod Manastira * Moračkog"'),
    '0094000051': ([('{(Sisak)', '(Sisak)')], {'death_place': 'kod Odre (Sisak)'}, 'a stray "{" in "{(Sisak)"'),
    '0148002339': ([('u Šibenku {suđen', 'u Šibeniku (suđen')], {'death_place': 'u Šibeniku'}, '"Šibenku {suđen" for Šibeniku (suđen (the field had taken the parenthesis as part of the place)'),
    '0168004679': ([], {'birth_place': 'Komiža, Vis'}, 'a stray "\\," opening the birthplace'),
    '0015900007': ([('u R~ivini', 'u Rivini')], {'birth_place': 'Rivini'}, 'a stray "~" in "R~ivini" (the page prints "у Ривини")'),
    '0021004259': ([('Brko&gana', 'Brkovljana')], {'death_place': 'kod Brkovljana'}, '"Brko&gana" for Brkovljana (the book\'s other men of the 3. bataljon fell or were wounded there on 6 and 7 May 1945)'),
    '0022002559': ([('D. Ba|ve', 'D. Bazije')], {'death_place': 'kod D. Bazije'}, '"D. Ba|ve" for D. Bazije: the 1964 census has the same man, Rajić (Mito) Đura, 1925, Sivac, Kula, fell 1945 at Donja Bazija'),
    '0057003412': ([('iz TPuljma', 'iz Šuljma')], {'first_name': 'Boško', 'birth_place': 'Šuljam'}, '"Boiiko, iz TPuljma" for Boško, iz Šuljma (the retyped page prints Ш broken: БОИ1КО, ТПуљма)'),
}
# "kod Krpža", "kod Krnža" in the 4. srpska: Križ, where the brigade fought on 5-7 May 1945 (88 of its entries say "kod Križa")
KRIZ = ['0021000539', '0021002660', '0021003248', '0021003496', '0021003570', '0021004078', '0021004559', '0021004912',
        '0021004993', '0021004999', '0021005028', '0021005344', '0021005454']
for k in KRIZ:
    FIX[k] = ([('Krpža', 'Križa'), ('Krnža', 'Križa')], {'death_place': 'ispred Križa'} if k == '0021003248' else {},
              '"Krpža"/"Krnža" for Križa, where the brigade fought on 5-7 May 1945 (88 of its entries say "kod Križa")')
recs = {}
for code in sorted({int(i[:4]) for i in FIX}):
    for s in json.loads((ROOT / 'website' / 'public' / BRIGADE_CONFIGS[code]['json_file']).read_text(encoding='utf-8')):
        if s['soldier_id'] in FIX:
            recs[s['soldier_id']] = s
cf = ROOT / 'corrections.json'
craw = cf.read_text(encoding='utf-8')
C = json.loads(craw)
nid = max(c['id'] for c in C if c['id'] < 322000) + 1
assert 319584 <= nid < 321000, nid
new = []
for sid, (subs, f, what) in FIX.items():
    s = recs[sid]
    info = s.get('additional_info') or ''
    assert not subs or any(a in info for a, b in subs), (sid, subs)
    for a, b in subs:
        info = info.replace(a, b)
    fields = dict(f)
    if subs:
        fields['additional_info'] = info
    new.append({'id': nid, 'action': 'edit', 'soldier_id': sid, 'fields': fields,
                'reason': f"OCR error in the entry: {what}, as the page crop reads it. Sweep 2026-12-04"})
    nid += 1
    if sid == '0022002559':
        new.append({'id': nid, 'action': 'reference', 'soldier_id': sid, 'ref_book': 'zrtve-rata-1964-voj',
                    'ref_id': '9027003029', 'ref_name': 'Rajić (Mito) Đura',
                    'reason': 'The same man: the 1964 census has Rajić (Mito) Đura, 1925, Sivac, Kula, fell 1945 at Donja '
                              'Bazija (the book: 1925, Stari Sivac, fell 20. 1. 1945 kod D. Bazije). Sweep 2026-12-04'})
        nid += 1
for x in new:
    print(x['id'], x['soldier_id'], x.get('fields') or x.get('ref_name'))
if '--write' in sys.argv:
    C.extend(new)
    cf.write_text(json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if craw.endswith('\n') else ''), encoding='utf-8')
    print('written')
