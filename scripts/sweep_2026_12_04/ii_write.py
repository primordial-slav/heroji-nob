"""Corrections for the "ii" names ii_names.py read with one plain answer (checked one by one; the doubtful left).
A printed father mended gives the nominative too, where the name dictionary knows it. python ii_write.py <root> <ii.json> [--write]"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import genitive_to_nominative
HOLD = {('0009000675', 'last_name'), ('0009000676', 'last_name'), ('0009000677', 'last_name'),  # Marković or Maljković
        ('0022001460', 'last_name'), ('0035000333', 'last_name'), ('0027900024', 'middle_name'),
        ('0057003943', 'last_name'), ('0057003412', 'first_name')}
# the nominative each unit's own records give the mended genitive (the parser had copied the broken middle into the father)
NOM = {'Mojsija': 'Mojsije', 'Mihajila': 'Mihajilo', 'Mile': 'Mile', 'Branislava': 'Branislav', 'Tihomira': 'Tihomir',
       'Živojina': 'Živojin', 'Miloja': 'Miloje', 'Miladina': 'Miladin', 'Nikole': 'Nikola', 'Saliha': 'Salih',
       'Halila': 'Halil', 'Milete': 'Mileta', 'Šime': 'Šime', 'Božidara': 'Božidar', 'Mitrov': 'Mitar'}
T = [x for x in json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))['take'] if (x['soldier_id'], x['field']) not in HOLD]
fields = {}
# read on the page crops (the retyped books print the slip; the order of the list settles the name)
EXTRA = [('0009000675', 'last_name', 'Maiiković', 'Marković'), ('0009000676', 'last_name', 'Maiiković', 'Marković'),
         ('0009000677', 'last_name', 'Maiiković', 'Marković'), ('0009000677', 'first_name', 'Nilkola', 'Nikola'),
         ('0010202080', 'last_name', 'Kiiezević', 'Knežević'),
         ('0010001203', 'middle_name', 'Boiidara', 'Božidara'), ('0010002003', 'middle_name', 'Boiidara', 'Božidara'),
         ('0035003737', 'first_name', 'Miio', 'Mijo'), ('0035008030', 'first_name', 'Miio', 'Mijo'),
         ('0037000724', 'first_name', 'Miio', 'Mijo'), ('0035000333', 'last_name', 'Bariia', 'Barija'),
         ('0039101198', 'first_name', 'Miitailo', 'Mihailo'), ('0041000361', 'first_name', 'Vasiijka', 'Vasiljka'),
         ('0022001460', 'last_name', 'Krajiiović', 'Krajnović'),
         # the census: Mirkov (Dimitrije) Jovan, Kikinda 1925, his brother; Gugleta (Dmitar) Nikola of Bilišane, Obrovac
         ('0009000748', 'last_name', 'Miiikov', 'Mirkov'), ('0079000346', 'middle_name', 'Miitrov', 'Mitrov')]
for sid, k, v, to in EXTRA:
    fields.setdefault(sid, {})[k] = (v, to)
for x in T:
    fields.setdefault(x['soldier_id'], {})[x['field']] = (x['value'], x['to'])
cf = ROOT / 'corrections.json'
craw = cf.read_text(encoding='utf-8')
C = json.loads(craw)
nid = max(c['id'] for c in C if c['id'] < 322000) + 1
assert 319584 <= nid < 321000, nid
named = {}
for c in C:
    for k, n in (('merge_id', 'merge_name'), ('link_id', 'link_name')):
        if c.get(k):
            named.setdefault(c[k], []).append(c['id'])
new = []
for sid, f in fields.items():
    edit = {k: v[1] for k, v in f.items()}
    if 'middle_name' in edit:
        edit['fathers_name'] = NOM[edit['middle_name']]
    if sid == '0035106393':
        edit = {'middle_name': 'Mile', 'fathers_name': 'Mile'}
    if sid in named and ({'last_name', 'first_name'} & set(edit)):
        print('NAMED', sid, named[sid])
    slips = ', '.join(f'"{v[0]}" for {v[1]}' for v in f.values())
    new.append({'id': nid, 'action': 'edit', 'soldier_id': sid, 'fields': edit,
                'reason': f"OCR error in the name: {slips} (the scan reads a letter as \"ii\"; the one reading the site's "
                          f"records bear. Sweep 2026-12-04)"})
    nid += 1
print(len(new), new[0]['id'], new[-1]['id'])
for x in new:
    print(x['soldier_id'], x['fields'])
if '--write' in sys.argv:
    C.extend(new)
    cf.write_text(json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if craw.endswith('\n') else ''), encoding='utf-8')
    print('written')
