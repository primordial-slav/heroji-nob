"""The given names census_names.py found that are plain scan slips (read one by one), with the census entry referenced.
python census_names_write.py <root> <census_names.json> [--write]"""
import json, sys, glob, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
TAKE = {'0001500082', '0001500855', '0002000619', '0003022572', '0009000508', '0009000862', '0010000890', '0011000926',
        '0011001476', '0022001132', '0022001870', '0027000851', '0033000328', '0035106701', '0040010246', '0040020241',
        '0044000119', '0045010446', '0067001137', '0073001130', '0073003041',
        '0082001778', '0082003299', '0085000378', '0086000399', '0088000225', '0089000214', '0091000436', '0097001184',
        '0107000660', '0109000809', '0115000154', '0128000482', '0128001059', '0128001234', '0128002078', '0128003995',
        '0128004075', '0128004121'}
X = [x for x in json.loads(Path(sys.argv[2]).read_text(encoding='utf-8')) if x['soldier_id'] in TAKE]
assert len({x['soldier_id'] for x in X}) == len(X) == len(TAKE), (len(X), len(TAKE))
# a census entry already on another record is not taken twice
held = {}
for code, cfg in BRIGADE_CONFIGS.items():
    if code in (122, 131, 132, 133, 134, 135, 136, 137, 138):
        continue
    p = ROOT / 'website' / 'public' / cfg['json_file']
    if not p.exists():
        continue
    for s in json.loads(p.read_text(encoding='utf-8')):
        for o in s.get('other_sources') or []:
            if o.get('soldier_id'):
                held[o['soldier_id']] = s['soldier_id']
cf = ROOT / 'corrections.json'
craw = cf.read_text(encoding='utf-8')
C = json.loads(craw)
refd = {c.get('ref_id'): c['soldier_id'] for c in C if c.get('action') == 'reference'}
nid = max(c['id'] for c in C if c['id'] < 322000) + 1
assert 319500 <= nid < 321000, nid
new = []
for x in X:
    cf_ = re.search(r'\(([^)]+)\)', x['cname']).group(1)
    rf = (x.get('fathers_name') or '').strip()
    same_father = not rf or rf == cf_ or (len(rf.rstrip('.')) == 1 and cf_.startswith(rf.rstrip('.'))) or rf[:3] == cf_[:3]
    can_ref = same_father and x['census'] not in held and x['census'] not in refd
    if not can_ref:
        print('name only:', x['soldier_id'], x['first_name'], '->', x['cname_first'], '| father', rf, 'census', cf_, '| on', held.get(x['census']) or refd.get(x['census']))
    why = (f"the 1964 census has the same man, {x['cname']}: {x['cyear']}, {x['cborn']}, fell {x['cdeath']} (the book: "
           f"{x['birth_year']}, {x['birth_place']}). Sweep 2026-12-04, after the user's question on Ćulafić \"Poazka\"")
    new.append({'id': nid, 'action': 'edit', 'soldier_id': x['soldier_id'], 'fields': {'first_name': x['cname_first']},
                'reason': f"OCR error in the given name: \"{x['first_name']}\" for {x['cname_first']}; " + why})
    if not can_ref:
        new[-1]['reason'] = (f"OCR error in the given name: \"{x['first_name']}\" for {x['cname_first']} (no such name; the 1964 census "
                             f"prints {x['cname']} of the same village and years). Sweep 2026-12-04, after the user's question on Ćulafić \"Poazka\"")
        nid += 1
        continue
    new.append({'id': nid + 1, 'action': 'reference', 'soldier_id': x['soldier_id'], 'ref_book': x['book'],
                'ref_id': x['census'], 'ref_name': x['cname'], 'reason': 'The same man: ' + why})
    nid += 2
print(len(new), new[0]['id'], new[-1]['id'])
if '--write' in sys.argv:
    C.extend(new)
    cf.write_text(json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if craw.endswith('\n') else ''), encoding='utf-8')
    print('written')
