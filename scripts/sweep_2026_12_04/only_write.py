"""Slips a single book prints four times or more (no other book prints them), read by hand in context.
python only_write.py <root> <start> [--write]"""
import json, sys, re
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1]); START = int(sys.argv[2])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
MAP = {
    41: {'hralbrost': 'hrabrost', 'lbrigade': 'brigade'},
    109: {'oenovna': 'osnovna', 'osnovia': 'osnovna', 'zanatoka': 'zanatska', 'iorodica': 'porodica', 'izbetlica': 'izbeglica',
          'lotoru': 'logoru', 'lotor': 'logor'},                       # "u š. lotoru": the Šabac camp
    1: {'boarc': 'borac', 'nvoembra': 'novembra', 'brigdi': 'brigadi', 'IVbataljon': 'IV bataljon', 'Vbataljon': 'V bataljon'},
    36: {'poginuokod': 'poginuo kod', 'poginuona': 'poginuo na', 'pogmuo': 'poginuo', 'pogim': 'poginuo'},
    148: {'Zvomika': 'Zvornika', 'Sređnjedalmatinskog': 'Srednjedalmatinskog', 'mosečki': 'mosorski'},   # Svilajsko-mosorski PO
    19: {'erpske': 'srpske'},
    126: {'Čačanekog': 'Čačanskog', 'uetanka': 'ustanka', 'Takovekog': 'Takovskog', 'partizanekoj': 'partizanskoj'},
    3: {'izviđaćke': 'izviđačke', 'Vrnjaćkoj': 'Vrnjačkoj', 'Potoćcu': 'Potočcu', 'Panćevu': 'Pančevu'},
}
new = []; nid = START
for code, tab in MAP.items():
    pat = re.compile(r'(?<![\w])(' + '|'.join(map(re.escape, sorted(tab, key=len, reverse=True))) + r')(?![\w])')
    for s in json.loads((ROOT / 'website/public' / BRIGADE_CONFIGS[code]['json_file']).read_text(encoding='utf-8')):
        fields, seen = {}, set()
        for f in ('additional_info', 'birth_place', 'death_place'):
            t = s.get(f) or ''
            m = pat.sub(lambda x: (seen.add(x.group(0)), tab[x.group(0)])[1], t)
            if m != t:
                fields[f] = m
        if fields:
            what = ', '.join(f'"{w}" {tab[w]}' for w in sorted(seen))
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
