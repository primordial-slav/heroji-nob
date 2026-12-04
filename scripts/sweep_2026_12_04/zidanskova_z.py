"""The Zidanškova's Ž section (03's note, 2026-12-04): the book lists its Ž names after Zupanič Alojz (p. 20, second column, to
p. 21), and the text layer dropped every Ž there: Zagar, Zalar, Zeleznik, Zerko, Zgajner, Zibemik (also rn read as m),
Zibert, Zibret, Zigart, Zličar, Zloker, Zupanec, Zuraj, Zvikart. "Šmon Avgust-Riko" (0065001117) stays: the book prints
Šmon, with Šmon Ivan and Šmon Martin. python zidanskova_z.py <root> [--write]"""
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
FIX = {'Zagar': 'Žagar', 'Zalar': 'Žalar', 'Zeleznik': 'Železnik', 'Zerko': 'Žerko', 'Zgajner': 'Žgajner',
       'Zibemik': 'Žibernik', 'Zibert': 'Žibert', 'Zibret': 'Žibret', 'Zigart': 'Žigart', 'Zličar': 'Žličar',
       'Zloker': 'Žloker', 'Zupanec': 'Županec', 'Zuraj': 'Žuraj', 'Zvikart': 'Žvikart'}
IDS = ['0065001014', '0065001015', '0065001016', '0065001027'] + [f'00650010{n}' for n in range(47, 62) if n not in (48, 50)] \
      + ['0065001068', '0065001075', '0065001076']
C = json.loads((ROOT / 'corrections.json').read_text(encoding='utf-8'))
S = {s['soldier_id']: s for s in json.loads((ROOT / 'website/public/zidanskova-soldiers.json').read_text(encoding='utf-8'))}
nid = max(c['id'] for c in C if c['id'] < 322000) + 1
new, renamed = [], {}
for i in IDS:
    s = S[i]
    last = FIX[s['last_name']]
    renamed[i] = (f"{s['last_name']} {s['first_name']}", f"{last} {s['first_name']}")
    new.append({'id': nid, 'action': 'edit', 'soldier_id': i, 'fields': {'last_name': last},
                'reason': f"OCR error in the surname: \"{s['last_name']}\" for {last} (the book's Ž section after Zupanič Alojz, "
                          f"pp. 20-21; the text layer dropped its Ž). Sweep 2026-12-04, 03's note"})
    nid += 1
guards = 0
for c in C:
    for k, nk in (('link_id', 'link_name'), ('merge_id', 'merge_name')):
        if c.get(k) in renamed and c.get(nk):
            old, nw = renamed[c[k]]
            c[nk] = c[nk].replace(old.split()[0], nw.split()[0], 1); guards += 1
print(len(new), 'records,', guards, 'guards;', [(x['soldier_id'][-4:], x['fields']['last_name']) for x in new])
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8')
    C.extend(new)
    write_text(cf, json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
