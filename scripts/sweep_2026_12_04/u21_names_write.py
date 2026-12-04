"""The 4. srpska's names u21_names.py read (the doubtful held), each mended father given the nominative the unit's own
records give that genitive. python u21_names_write.py <root> <u21names.json> <start> [--write]"""
import json, sys, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1]); START = int(sys.argv[3])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
# printed forms that are surnames of their own (Đušić, Vešković, Bončić, Genić, Vančić, Župac) or two readings (Agggić: Anić, Agić)
HOLD = {'0021000037', '0021000440', '0021000910', '0021005518', '0021005655', '0021006191', '0021006320'}
d = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))
take = [x for x in d['take'] if x['soldier_id'] not in HOLD]
take = [x if x['soldier_id'] != '0021002132' else {**x, 'to': 'Milosava'} for x in take]  # its father is printed Milosav
take += [{**x, 'to': 'Vasilija'} for x in d['held'] if x['value'] == 'Vasššja']
# read by hand: the book's "š" for mi, li, il or in, "Mnt", "Mpt", "Mnj" for Mil, "p" for i (genitive, nominative)
G = {'Mntosava': ('Milosava', 'Milosav'), 'Milutša': ('Milutina', 'Milutin'), 'Mšgana': ('Milana', 'Milan'),
     'Mššvoja': ('Milivoja', 'Milivoje'), 'Čedošra': ('Čedomira', 'Čedomir'), 'Mšgutina': ('Milutina', 'Milutin'),
     'Mntorada': ('Milorada', 'Milorad'), 'Dištrija': ('Dimitrija', 'Dimitrije'), 'Mntoša': ('Miloša', 'Miloš'),
     'Mšorada': ('Milorada', 'Milorad'), 'Mnjšsava': ('Milisava', 'Milisav'), 'Stanišra': ('Stanimira', 'Stanimir'),
     'Mnhapla': ('Mihaila', 'Mihailo'), 'Dragutša': ('Dragutina', 'Dragutin'), 'Mptoša': ('Miloša', 'Miloš'),
     'Tihošra': ('Tihomira', 'Tihomir'), 'Mphaša': ('Mihaila', 'Mihailo'), 'Mgšovana': ('Milovana', 'Milovan'),
     'Vukašša': ('Vukašina', 'Vukašin'), 'Brašklava': ('Branislava', 'Branislav'), 'Kostadša': ('Kostadina', 'Kostadin'),
     'Vasnpija': ('Vasilija', 'Vasilije'), 'Žpzorada': ('Živorada', 'Živorad'), 'Živojša': ('Živojina', 'Živojin'),
     'Mšgoša': ('Miloša', 'Miloš'), 'Mšisava': ('Milisava', 'Milisav')}
NAMES = {('0021000375', 'last_name'): ('Bisjšmović', 'Bislimović'), ('0021005626', 'first_name'): ('Sglasoje', 'Spasoje'),
         ('0021005037', 'last_name'): ('Stojallović', 'Stojanović')}
U0 = json.loads((ROOT / 'website/public' / BRIGADE_CONFIGS[21]['json_file']).read_text(encoding='utf-8'))
have = {(x['soldier_id'], x['field']) for x in take}
for s in U0:
    m = s.get('middle_name')
    if m in G and (s['soldier_id'], 'middle_name') not in have:
        take.append({'soldier_id': s['soldier_id'], 'field': 'middle_name', 'value': m, 'to': G[m][0]})
        if s.get('fathers_name') in ('', None, m) or s.get('fathers_name') == m:
            take.append({'soldier_id': s['soldier_id'], 'field': 'fathers_name', 'value': s.get('fathers_name') or '', 'to': G[m][1]})
    for (sid, f), (v, to) in NAMES.items():
        if s['soldier_id'] == sid:
            assert s[f] == v, (sid, s[f])
            take.append({'soldier_id': sid, 'field': f, 'value': v, 'to': to})
U = {s['soldier_id']: s for s in json.loads((ROOT / 'website/public' / BRIGADE_CONFIGS[21]['json_file']).read_text(encoding='utf-8'))}
pairs = collections.defaultdict(collections.Counter)
for s in U.values():
    if s.get('middle_name') and s.get('fathers_name'):
        pairs[s['middle_name']][s['fathers_name']] += 1
edits = collections.defaultdict(dict); slips = collections.defaultdict(list)
for x in take:
    edits[x['soldier_id']][x['field']] = x['to']
    if x['field'] != 'fathers_name' or x['value'] != edits[x['soldier_id']].get('middle_name') and x['value']:
        slips[x['soldier_id']].append(f"\"{x['value']}\" for {x['to']}")
for sid, e in edits.items():
    s = U[sid]
    if 'middle_name' in e and 'fathers_name' not in e and s.get('fathers_name') in ('', None, s.get('middle_name')):
        nom = pairs[e['middle_name']].most_common(1)
        assert nom, (sid, e)
        e['fathers_name'] = nom[0][0]
cf = ROOT / 'corrections.json'
raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
assert not any(START <= c['id'] < START + len(edits) for c in C)
new = []
for i, (sid, e) in enumerate(edits.items()):
    new.append({'id': START + i, 'action': 'edit', 'soldier_id': sid, 'fields': e,
                'reason': f"OCR error in the name: {', '.join(slips[sid])} (the 4. srpska's scan reads li, il or i as š, i or n as gg; "
                          f"the one reading the site's records bear. Sweep 2026-12-04)"})
    print(START + i, sid, U[sid]['full_name'], e)
if '--write' in sys.argv:
    C.extend(new)
    cf.write_text(json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
    print('written')
