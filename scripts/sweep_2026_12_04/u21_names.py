"""The 4. srpska's names the scan broke in its own way (š for li/il/i, gg for i/n, p or n for i, J for l): a name rare on
the site, each such letter tried as each reading, kept where exactly one reading gives a name the site's records bear
often (given names and fathers 20+, surnames 5+), or one reading 10 times as often as the next.
python u21_names.py <root> <unit code> <out.json>"""
import json, sys, re, collections, itertools
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1]); CODE = int(sys.argv[2])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
SKIP = {122, 131, 132, 133, 134, 135, 136, 137, 138}
F = ('last_name', 'first_name', 'middle_name', 'fathers_name')
cnt = {k: collections.Counter() for k in F}
for code, cfg in sorted(BRIGADE_CONFIGS.items()):
    p = ROOT / 'website' / 'public' / cfg['json_file']
    if code in SKIP or not p.exists():
        continue
    for s in json.loads(p.read_text(encoding='utf-8')):
        for k in F:
            if s.get(k):
                cnt[k][s[k]] += 1
MIN = {'last_name': 5, 'first_name': 20, 'middle_name': 10, 'fathers_name': 20}
SLOT = re.compile(r'jš|ggg|gg|ššš|šš|š|(?<=[a-zčćžđ])J|(?<=[a-zčćžšđ])[pn](?=[a-zčćžšđ])')
READ = {'jš': ['li', 'lj', 'il', 'jš'], 'š': ['š', 'li', 'il', 'i', 'l', 'lj', 'ili', 'ri', 'ti', 'h', 'ni', 'ji', 'ij'],
        'šš': ['li', 'il', 'ili', 'lij', 'ilij', 'ii', 'ni', 'iti', 'išl', 'ilj'],
        'ššš': ['ili', 'ilij', 'lili'],
        'gg': ['i', 'n', 'li', 'ni', 'in', 'il', 'u', 'r', 'ri'],
        'ggg': ['i', 'n', 'ni', 'in', 'ili'],
        'J': ['l', 'J', 'lj'],
        'p': ['p', 'i', 'n'], 'n': ['n', 'i', 'u', 'r', 'l']}
U = json.loads((ROOT / 'website' / 'public' / BRIGADE_CONFIGS[CODE]['json_file']).read_text(encoding='utf-8'))
out, held = [], []
for s in U:
    for k in F:
        v = s.get(k) or ''
        if not v or cnt[k][v] > 2:
            continue
        slots = [(m.start(), m.end(), m.group()) for m in SLOT.finditer(v)]
        if not slots or len(slots) > 4:
            continue
        opts = collections.Counter()
        for combo in itertools.product(*[READ[g] for _, _, g in slots]):
            w, last = '', 0
            for (a, b, g), c in zip(slots, combo):
                w += v[last:a] + c
                last = b
            w += v[last:]
            if w != v and cnt[k][w] >= MIN[k]:
                opts[w] = cnt[k][w]
        o = opts.most_common(3)
        if len(o) == 1 or (len(o) > 1 and o[0][1] >= 10 * o[1][1]):
            out.append({'soldier_id': s['soldier_id'], 'field': k, 'value': v, 'to': o[0][0], 'n': o[0][1], 'others': o[1:]})
        elif o:
            held.append({'soldier_id': s['soldier_id'], 'field': k, 'value': v, 'opts': o})
for x in out:
    print('T', x['soldier_id'], x['field'], x['value'], '->', x['to'], x['n'], x['others'])
for x in held:
    print('H', x['soldier_id'], x['field'], x['value'], x['opts'])
print(len(out), len(held))
Path(sys.argv[3]).write_text(json.dumps({'take': out, 'held': held}, ensure_ascii=False, indent=1), encoding='utf-8')
