"""Batch A's lost-caron edits on pages set in Cyrillic (the lead's check of 2026-12-04). Those pages' text layers are OCR
of Cyrillic scans and misread ж ш ђ as з с ћ too ("КАРАНОВИН", "роћен", 4-krajiska.pdf p. 39), so a form without a caron
proves nothing there by itself. Batch A stays, text and field, where the 1964 census's village of that name lies in the
općina or region the entry names, or is a town (KEEP_FIELD). Where the form without a caron is a real place where the
entry says, both go back: Radosin is a village of Babušnica (Lužnica), the census's Radošin is in Svilajnac; Maglenca is
Macedonian, Maglenča near Bjelovar. Each revert replaces the word in the latest text, so batch B's edits of the same
records stay. (First written 2026-12-04 as an undo of every text edit, a4eb5a46; narrowed the same evening.)
python cyrillic_revert.py <root> <the lead's tsv> [--write]"""
import json, sys, re, glob, subprocess, collections, difflib
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
KEEP_TEXT = {341834, 341835}                      # the page prints Čačak
KEEP_FIELD = {'Boboljusci', 'Cačak', 'Cokrlije', 'Dedovača', 'Podobzir', 'Suica', 'Suljkovac', 'Zagrović', 'Savnik',
              'Sekovići', 'Zivinice', 'Rudinci', 'Ridevštica', 'Sizje', 'Cačinci', 'Masnica'}   # Mašnica: Radovan Zogović's village
rows = [l.split('\t') for l in Path(sys.argv[2]).read_text(encoding='utf-8').splitlines() if l.strip()]
C = json.loads((ROOT / 'corrections.json').read_text(encoding='utf-8'))
byid = {c['id']: c for c in C}
base = {}
for f in glob.glob(str(ROOT / 'website/public/*-soldiers.json')):
    name = 'website/public/' + Path(f).name
    old = json.loads(subprocess.run(['git', '-C', str(ROOT), 'show', '7a474f77:' + name], capture_output=True).stdout.decode('utf-8') or '[]')
    for s in old:
        base[s['soldier_id']] = s
def value(sid, k, below):
    v = None
    for c in C:
        if c.get('action') == 'edit' and c.get('soldier_id') == sid and k in c.get('fields', {}) and 319000 <= c['id'] < below:
            v = c['fields'][k]
    return v if v is not None else (base.get(sid, {}).get(k) or '')
def pairs(a, b):
    A, B = re.findall(r'\w+', a), re.findall(r'\w+', b)
    out = []
    for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B).get_opcodes():
        if t == 'replace' and i2 - i1 == j2 - j1:
            out += list(zip(A[i1:i2], B[j1:j2]))
    return out
nid = max([c['id'] for c in C if 340001 <= c['id'] < 345000]) + 1
new, odd = [], []
for cid, sid, where, change, verdict in rows:
    cid = int(cid); c = byid[cid]
    old_w = change.split('->')[0].strip()
    fields = {}
    for k, after in c['fields'].items():
        if k == 'additional_info' and cid in KEEP_TEXT:
            continue
        if old_w in KEEP_FIELD:                    # batch A was right, text and field (the OCR misreads ж ш ђ too)
            continue
        before = value(sid, k, cid)
        latest = value(sid, k, 10 ** 9)
        v = latest
        for a, b in pairs(before, after):
            n_in = len(re.findall(r'(?<!\w)' + re.escape(b) + r'(?!\w)', after)) - len(re.findall(r'(?<!\w)' + re.escape(b) + r'(?!\w)', before))
            v, n = re.subn(r'(?<!\w)' + re.escape(b) + r'(?!\w)', a, v, count=n_in)
            if n != n_in:
                odd.append((cid, sid, k, a, b, n, n_in))
        if v != latest:
            fields[k] = v
    if fields:
        what = ', '.join(sorted({f'{b} {a}' for k in fields for a, b in pairs(value(sid, k, cid), c['fields'][k])}))
        new.append({'id': nid, 'action': 'edit', 'soldier_id': sid, 'fields': fields,
                    'reason': f"Undoes {cid}: {what} as the book prints it (a page set in Cyrillic, whose text cannot lose a caron; "
                              f"the census's village of that name lies elsewhere or the entry's own text stays as printed). "
                              f"00's check of the sweep of 2026-12-04"})
        nid += 1
print(len(new), 'reverts; odd:', odd)
for x in new[:6] + new[-4:]:
    print(x['id'], x['soldier_id'], {k: v[:90] for k, v in x['fields'].items()})
print(collections.Counter(k for x in new for k in x['fields']))
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C2 = json.loads(raw)
    assert len(C2) == len(C) and new[-1]['id'] < 345000 and not any(c['id'] >= new[0]['id'] and c['id'] < 345000 for c in C2)
    C2.extend(new)
    write_text(cf, json.dumps(C2, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
