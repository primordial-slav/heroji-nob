"""Rare slips of the site's most common words (pogiuo, zemljoradnmik, bolnnci, oktoba), one letter off, each read in
context (common_scan.py); real words, other cases, Slovene forms, the garbled and the dialect "pogino" (36, 40, 45) are held. python common_write.py <root> [--write]"""
import json, sys, re, glob, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
FIX = {
    'aprila': 'aiprila apriila', 'avgusta': 'avgusa avgusita avguta avusta',
    'bataljon': 'baitaljon bataljoan bataljoin bataljom batalon batljon',
    'bataljona': 'baaljona bataliona bataljna bataljonna batalona lbataljona',
    'bataljonu': 'bataijonu batalionu bataljonju bataljonuo batljonu',
    'bolnici': 'boleici boliici bolnci bolnick bolnicn bolnicp bolnifci bolnnci bonici',
    'bolničarka': 'bolničaraka bolničarika bolničarlka bolničarrka bolničarska bolničartka',
    'borac': 'boraic borrac bortac lborac', 'borbama': 'bonbama borama borbam borfbama',
    'borbi': 'bobrbi borbri boribi borlbi', 'brigade': 'briade briagade',
    'brigadi': 'bigadi briadi brigadii brigadir brigai ibrigadi lbrigadi', 'brigadu': 'briadu brigdu',
    'dalmatinske': 'dalmatinke dalmatinsko dalmatinskt dalmatiske dalmatnske damatinske đalmatinske',
    'decembra': 'decembera decembrc decemra docembra', 'delegat': 'delagat delegag delegai delegal delegate deletat dlegat',
    'desetar': 'desertar', 'divizije': 'didizije diviije divizite divzije', 'domaćica': 'domapica domaćic domačica',
    'februara': 'februari februra febuara', 'frontu': 'froitu frongu fronlu fronru',
    'godine': 'codine gocine godime godinc godinme godino godinv godione godire godiče gonine kodine podine',
    'januara': 'janauara', 'jedinice': 'jedinic jedinicie jedninice', 'komandant': 'komanadant komandan',
    'komandir': 'kamandir koimandir komnandir omandir', 'komandira': 'komadira komandirah', 'komesar': 'kjomesar',
    'komesara': 'komensara', 'marta': 'hmarta', 'novembra': 'novedmbra novembr novembrc ovembra',
    'odreda': 'olreda', 'odredu': 'odredud odrodu',
    'oktobra': 'aktobra ktobra oktoba oktobjra oktobora oktobr oktobrav oktobrra oktora',
    'opština': 'opšitina', 'poginula': 'oginula pginula poginuloa',
    'poginuo': 'poginiuo poginnuo poginuio pogiuo pognuo pohinuo proginuo', 'politički': 'politiki politčki',
    'poljopriv': 'poijopriv poljoprov poljpriv', 'pomoćnik': 'iomoćnik pomoćik', 'proleterske': 'preoleterske proleteroke proletersike proleterslke',
    'protiv': 'ppotiv progiv proitiv protie protič prtotiv', 'radnik': 'dradnik raddnik radniik', 'ranjen': 'ranjan',
    'rođen': 'rođein rođpen', 'sahranjen': 'sahbranjen sahrajen sahranejen sahranien sahranje sahranjei shranjen',
    'saniteta': 'sanitega', 'septembra': 'septemba septembara septembr septembrav septembri septemmbra septemra',
    'srpske': 'srpsks srpskv', 'stupio': 'otupio stopio strupio stupiio stupilo stupit stupno stupoio stutpio',
    'upućen': 'uiućen ujpućen ulpućen uoućen upućsn upučen', 'učenik': 'učvnik', 'vodnik': 'voddik vodnih vodniik vvodnik',
    'zamenik': 'amenik zamenih zameniik', 'zamjenik': 'zamjenih zamjeniik zamjeniki zamjenil zamjenk',
    'zemljoradnik': 'zaemljoradnik zehmljoradnik zemljooadnik zemljoradik zemljoradnbik zemljoradnih zemljoradniik '
                    'zemljoradniki zemljoradnič zemljoradnk zemljoradnlik zemljoradnmik zemljoradnnik zemljoranik '
                    'zemljorapnik zemljradnik zemloradnik zemoljoradnik zjemljoradnik zomljoradnik',
}
SPECIAL = {'godineu ': 'godine u ', 'godinei ': 'godine i '}
MAP = {w: r for r, ws in FIX.items() for w in ws.split()}
PAT = re.compile(r'(?<![\w])(' + '|'.join(sorted(MAP, key=len, reverse=True)) + r')(?![\w])')
C = json.loads((ROOT / 'corrections.json').read_text(encoding='utf-8'))
pending = {}
for c in C:
    if c.get('action') == 'edit' and c['id'] >= 319000:
        for f, v in c['fields'].items():
            pending[(c['soldier_id'], f)] = v
LO, LIM = (340001, 345000) if '--hi' in sys.argv else (0, 322000)   # --hi: 05's block of 2026-12-04 (322000 was full)
nid = max([c['id'] for c in C if LO <= c['id'] < LIM] + [LO - 1]) + 1
new, used = [], collections.Counter()
for f in sorted(glob.glob(str(ROOT / 'website/public/*-soldiers.json'))):
    for s in json.load(open(f, encoding='utf-8')):
        code = int(s['soldier_id'][:4])
        if code == 122 or 131 <= code <= 138:
            continue
        seen = []
        t = pending.get((s['soldier_id'], 'additional_info'), s.get('additional_info') or '')
        m = PAT.sub(lambda x: (seen.append(x.group(0)), MAP[x.group(0)])[1], t)
        for a, b in SPECIAL.items():
            if a in m: seen.append(a.strip()); m = m.replace(a, b)
        if m != t:
            used.update(seen)
            what = ', '.join(f'"{w}" {MAP.get(w) or SPECIAL[w + " "].strip()}' for w in sorted(set(seen)))
            new.append({'id': nid, 'action': 'edit', 'soldier_id': s['soldier_id'], 'fields': {'additional_info': m},
                        'reason': f"OCR error in the entry: {what} (a letter of a common word misread. Sweep 2026-12-04)"})
            nid += 1
print(len(new), 'records,', sum(used.values()), 'words; unused:', sorted(set(MAP) - set(used)))
if '--write' in sys.argv:
    sys.path.insert(0, str(ROOT / 'scripts'))
    from safe_write import write_text
    cf = ROOT / 'corrections.json'
    raw = cf.read_text(encoding='utf-8'); C = json.loads(raw)
    assert not any(c['id'] >= new[0]['id'] and c['id'] < LIM for c in C) and new[-1]['id'] < LIM
    C.extend(new)
    write_text(cf, json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''))
    print('written', new[0]['id'], new[-1]['id'])
