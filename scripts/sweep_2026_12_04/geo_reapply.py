"""Six of geo_revert.py's undos were wrong (the lead's re-check of 2026-12-04, GeoNames by the entry's place): 344062
Čelinac stands in a list of battles, not after its općina; Šumanovac lies 11 km from Požega, Šestanovac 13 km from
Velika Kladuša, Žabljak 5 km from Barilović, Škodinovac 8 km from Daruvar, Žabari 22 km from Brčko. Each record gets back
the text it had before the undo (batch B's edits, written earlier, included). python geo_reapply.py <root> [--write]"""
import json, sys, glob, subprocess
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
UNDOS = [344062, 344038, 344056, 344059, 344060, 344052]
C = json.loads((ROOT / 'corrections.json').read_text(encoding='utf-8'))
byid = {c['id']: c for c in C}
base = {}
for f in glob.glob(str(ROOT / 'website/public/*-soldiers.json')):
    name = 'website/public/' + Path(f).name
    for s in json.loads(subprocess.run(['git', '-C', str(ROOT), 'show', '7a474f77:' + name], capture_output=True).stdout.decode('utf-8') or '[]'):
        base[s['soldier_id']] = s
def value(sid, k, below):
    v = None
    for c in C:
        if c.get('action') == 'edit' and c.get('soldier_id') == sid and k in c.get('fields', {}) and 319000 <= c['id'] < below:
            v = c['fields'][k]
    return v if v is not None else (base.get(sid, {}).get(k) or '')
nid = max(c['id'] for c in C if 340001 <= c['id'] < 345000) + 1
new = []
for u in UNDOS:
    c = byid[u]; sid = c['soldier_id']
    later = [x['id'] for x in C if x['id'] > u and x.get('soldier_id') == sid and x.get('action') == 'edit'
             and set(x.get('fields', {})) & set(c['fields'])]
    assert not later, (u, later)
    fields = {k: value(sid, k, u) for k in c['fields']}
    word = c['reason'].split(':')[1].split(' as the scan')[0].strip()
    new.append({'id': nid, 'action': 'edit', 'soldier_id': sid, 'fields': fields,
                'reason': f"Takes back {u} ({word}): batch A's caron was right, GeoNames has the caroned place by the entry's "
                          f"place{', and the word stands in a list of battles' if u == 344062 else ''}. 00's re-check of the sweep of 2026-12-04"})
    nid += 1
for x in new:
    print(x['id'], x['soldier_id'], {k: v[:110] for k, v in x['fields'].items()})
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C2 = json.loads(raw)
    assert len(C2) == len(C) and new[-1]['id'] < 345000
    C2.extend(new)
    write_text(cf, json.dumps(C2, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'], 'units:', sorted({int(x['soldier_id'][:4]) for x in new}))
