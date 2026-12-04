"""Names with "ii" (the scan's reading of l, u, n, ć, lj or a lone i): each "ii" tried as each of those, the reading kept
only where exactly one gives a name the site's records bear often (given names and fathers 20+, surnames 5+, the
genitive middle name 10+). python ii_names.py <root> <chars.json> <out.json>"""
import json, sys, re, collections, itertools
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS, genitive_to_nominative
SKIP = {122, 131, 132, 133, 134, 135, 136, 137, 138}
cnt = {k: collections.Counter() for k in ('last_name', 'first_name', 'middle_name', 'fathers_name')}
for code, cfg in sorted(BRIGADE_CONFIGS.items()):
    p = ROOT / 'website' / 'public' / cfg['json_file']
    if code in SKIP or not p.exists():
        continue
    for s in json.loads(p.read_text(encoding='utf-8')):
        for k in cnt:
            v = s.get(k)
            if v:
                cnt[k][v] += 1
MIN = {'last_name': 5, 'first_name': 20, 'middle_name': 10, 'fathers_name': 20}
READ = ['i', 'l', 'u', 'n', 'ć', 'lj', 'h', 'il', 'li', 'ii', 'ij', 'ji', 'ri', 'ir', 'r']
rows = json.loads(Path(sys.argv[2]).read_text(encoding='utf-8'))['name_letters']
out, held = [], []
for sid, k, v in rows:
    if 'ii' not in v and 'jj' not in v:
        continue
    parts = re.split(r'(ii+|jj)', v)
    slots = [i for i, x in enumerate(parts) if re.fullmatch(r'ii+|jj', x)]
    opts = []
    for combo in itertools.product(READ + ['j'], repeat=len(slots)):
        q = parts[:]
        for i, c in zip(slots, combo):
            q[i] = c
        w = ''.join(q)
        for ww in {w, w.replace('Z', 'Ž', 1) if w.startswith('Z') else w, w.replace('S', 'Š', 1) if w.startswith('S') else w}:
            if ww != v and cnt[k][ww] >= MIN[k]:
                opts.append((cnt[k][ww], ww))
    opts = sorted(set(opts), reverse=True)
    if len(opts) == 1 or (len(opts) > 1 and opts[0][0] >= 10 * opts[1][0]):
        out.append({'soldier_id': sid, 'field': k, 'value': v, 'to': opts[0][1], 'n': opts[0][0],
                    'others': opts[1:3]})
    else:
        held.append({'soldier_id': sid, 'field': k, 'value': v, 'opts': opts[:4]})
for x in out:
    print('T', x['soldier_id'], x['field'], x['value'], '->', x['to'], x['n'], x['others'])
for x in held:
    print('H', x['soldier_id'], x['field'], x['value'], x['opts'])
Path(sys.argv[3]).write_text(json.dumps({'take': out, 'held': held}, ensure_ascii=False, indent=1), encoding='utf-8')
