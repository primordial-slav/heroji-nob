"""More slips a single book prints four times or more (no other book prints them), read by hand in context; builds on
the pending corrections from 320825 on. python only_write2.py <root> <start> [--write]"""
import json, sys, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1]); START = int(sys.argv[2])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
MAP = {
    23: {'goidne': 'godine', 'stupo': 'stupio', 'stupion': 'stupio'},
    24: {'prolikom': 'prilikom', 'ubrigadi': 'u brigadi'},
    73: {'Dunćerskog': 'Dunđerskog', 'Mado': 'Malo'},          # "u Zabregu, Mado Crniće"
    79: {'borbii': 'borbi'}, 75: {'Ođžaci': 'Odžaci'}, 118: {'Kompletincima': 'Komletincima'},
    57: {'pogknuo': 'poginuo', 'ietočna': 'istočna', 'Nodravina': 'Podravina', 'Boona': 'Bosna'},
    80: {'orpskoj': 'srpskoj', 'Koemajski': 'Kosmajski', 'srpekoj': 'srpskoj'},
    7: {'NOVod': 'NOV od', 'UNOVod': 'U NOV od', 'barigadi': 'brigadi'},
    48: {'Učssnik': 'Učesnik', 'Neregvi': 'Neretvi', 'ragu': 'ratu'},     # "U ragu komandir čete"
    91: {'tvrćavske': 'tvrđavske', 'Bupriji': 'Ćupriji'}, 11: {'Srbnn': 'Srbin'},
    22: {'iog': 'pog', 'geže': 'teže', 'vojvoćanska': 'vojvođanska'},   # "iog. 11.04.1945", "geže ranjen"
    102: {'rođn': 'rođen'}, 6: {'nepozanti': 'nepoznati'}, 89: {'pošbije': 'pogibije'}, 28: {'Tomovićk': 'Tomović«'},
}
SPECIAL = {24: {'u I"JOBod': 'u NOB od', 'u f-JOBod': 'u NOB od'}}
cf0 = ROOT / 'corrections.json'
C0 = json.loads(cf0.read_text(encoding='utf-8'))
pending = {}                                   # the texts the batches not yet applied set (320825 on): start from them
for c in C0:
    if 320825 <= c['id'] < START and c.get('action') == 'edit':
        for f, v in c['fields'].items():
            pending[(c['soldier_id'], f)] = v
new = []; nid = START
for code in sorted(set(MAP) | set(SPECIAL)):
    tab = MAP.get(code, {}); sp = SPECIAL.get(code, {})
    pat = re.compile(r'(?<![\w])(' + '|'.join(map(re.escape, sorted(tab, key=len, reverse=True))) + r')(?![\w])')
    for s in json.loads((ROOT / 'website/public' / BRIGADE_CONFIGS[code]['json_file']).read_text(encoding='utf-8')):
        fields, seen = {}, set()
        for f in ('additional_info', 'birth_place', 'death_place'):
            t = pending.get((s['soldier_id'], f), s.get(f) or '')
            m = pat.sub(lambda x: (seen.add(x.group(0)), tab[x.group(0)])[1], t)
            for a, b in sp.items():
                if a in m:
                    seen.add(a); m = m.replace(a, b)
            if m != t:
                fields[f] = m
        if fields:
            what = ', '.join(f'"{w}" {tab.get(w) or sp.get(w)}' for w in sorted(seen))
            new.append({'id': nid, 'action': 'edit', 'soldier_id': s['soldier_id'], 'fields': fields,
                        'reason': f"OCR error in the entry: {what} (a slip only this book prints, read in context. Sweep 2026-12-04)"})
            nid += 1
import collections
print(len(new), collections.Counter(x['soldier_id'][:4] for x in new))
if '--write' in sys.argv:
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
    assert not any(START <= c['id'] < nid for c in C)
    C.extend(new)
    cf.write_text(json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
    print('written', START, nid - 1)
