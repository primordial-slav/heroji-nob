"""Batch A's lost-caron edits whose census village lies away from the place the entry names after it (the lead's second
check, 2026-12-04): caron_geo's list of entries naming another općina, read one by one. Where the 1964 census's općina is
only the new name of the entry's srez or a neighbour (Čumić, Kragujevac / Stragari; Ševarice, Bogatić / Šabac; Gređani,
Okučani; Mašnica, Andrijevica: Radovan Zogović's village), batch A stays. Where the entry names a place the census's village
is not near, and no source tells which is right, the entry goes back to what the scan gave (rule 3: two plausible
readings, left as printed): Medare by Nova Gradiška (Medari), Brezane by Vrbovec, Zabari by Brčko, Šestanovac by Velika
Kladuša, and the others in BACK. Each revert replaces the word in the latest text, so batch B's edits stay.
python geo_revert.py <root> [--write]"""
import json, sys, re, glob, subprocess, difflib, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
# the word as the scan gave it, and the start of the place the entry names after it ('' = wherever it stands)
BACK = [('Bolec', 'Zlatar'), ('Brizina', 'Pelješac'), ('Cakovec', 'L. Osik'), ('Celebići', 'Dubica'), ('Celinac', 'Doboj'),
        ('Celinac', 'Jelah'), ('Dukići', 'Šekovići'), ('Durinci', 'Županja'), ('Koska', 'Grubišno'), ('Pobrdani', 'Križevci'),
        ('Ramici', 'Ključ'), ('Rasica', 'Kruševac'), ('Rudinci', 'Žabljak'), ('Sabici', 'Zvornik'), ('Sestanovac', 'Velika Kladuša'),
        ('Skare', 'Mojkovac'), ('Skodinovac', 'Beograd'), ('Socanica', 'Derventa'), ('Stitar', 'Slavonska Požega'),
        ('Sumanovac', 'Slavonska Požega'), ('Surić', 'Temerin'), ('Zabljak', 'Barilović'), ('Zarkovac', 'Ozalj'),
        ('Bakici', 'Podr'), ('Barici', 'Mrkonjić'), ('Cvrljevo', 'Čapljina'), ('Zabalj', 'Tešanj'), ('Medare', 'Nova Gradiška'),
        ('Brezane', 'Vrbovec'), ('Zabari', 'Brčko'), ('Crniče', 'Bugojno'), ('Ljusa', ''), ('Radosin', '')]
C = json.loads((ROOT / 'corrections.json').read_text(encoding='utf-8'))
done = {int(m.group(1)) for c in C if 343995 <= c['id'] < 345000 for m in [re.match(r'Undoes (\d+)', c.get('reason', ''))] if m}
base = {}
for f in glob.glob(str(ROOT / 'website/public/*-soldiers.json')):
    name = 'website/public/' + Path(f).name
    for s in json.loads(subprocess.run(['git', '-C', str(ROOT), 'show', '7a474f77:' + name], capture_output=True).stdout.decode('utf-8') or '[]'):
        base[s['soldier_id']] = s
hist = collections.defaultdict(list)
for c in C:
    if c.get('action') == 'edit' and c['id'] >= 319000:
        for k, v in c['fields'].items(): hist[(c['soldier_id'], k)].append((c['id'], v))
def value(sid, k, below):
    v = None
    for i, x in hist.get((sid, k), []):
        if i < below: v = x
    return v if v is not None else (base.get(sid, {}).get(k) or '')
def pairs(a, b):
    A, B = re.findall(r'\w+', a), re.findall(r'\w+', b)
    return [p for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B).get_opcodes()
            if t == 'replace' and i2 - i1 == j2 - j1 for p in zip(A[i1:i2], B[j1:j2])]
def named_after(text, w):
    m = re.search(r'(?<!\w)' + re.escape(w) + r'\w*\s*(?:,|\(|-|—)\s*(.{0,30})', text)
    return m.group(1) if m else ''
nid = max(c['id'] for c in C if 340001 <= c['id'] < 345000) + 1
new = []; hits = collections.Counter()
for c in C:
    if not (340001 <= c['id'] <= 342733) or c.get('action') != 'edit' or c['id'] in done:
        continue
    sid = c['soldier_id']
    # which BACK word this edit introduced, and where the entry places it
    text_after = c['fields'].get('additional_info') or next(iter(c['fields'].values()))
    todo = []
    for k, after in c['fields'].items():
        for a, b in pairs(value(sid, k, c['id']), after):
            for w, place in BACK:
                if a[:len(w) - 1] == w[:-1] and abs(len(a) - len(w)) <= 3:      # the word or a case of it
                    where = named_after(text_after, b) or named_after(after, b)
                    if not place or where.startswith(place):
                        todo.append((a, b, w))
    if not todo:
        continue
    fields = {}
    for k, after in c['fields'].items():
        latest = value(sid, k, 10 ** 9); v = latest
        for a, b, w in todo:
            v = re.sub(r'(?<!\w)' + re.escape(b) + r'(?!\w)', a, v)
        if v != latest:
            fields[k] = v
    if fields:
        hits.update(w for a, b, w in todo)
        what = ', '.join(sorted({f'{b} {a}' for a, b, w in todo}))
        new.append({'id': nid, 'action': 'edit', 'soldier_id': sid, 'fields': fields,
                    'reason': f"Undoes {c['id']}: {what} as the scan gives it (the 1964 census's village of that name lies away "
                              f"from the place the entry names, and no source tells which is right). 00's check of the sweep "
                              f"of 2026-12-04"})
        nid += 1
print(len(new), 'reverts', dict(hits))
for x in new[:5]: print(x['id'], x['soldier_id'], {k: v[:100] for k, v in x['fields'].items()})
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C2 = json.loads(raw)
    assert len(C2) == len(C) and new[-1]['id'] < 345000
    C2.extend(new)
    write_text(cf, json.dumps(C2, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
