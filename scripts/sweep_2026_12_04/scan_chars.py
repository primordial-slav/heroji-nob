"""Characters no name or place can hold, over every unit's records (not 122, 131-138): a word mixing Cyrillic and
Latin letters, a digit inside a word (2rnovnica), signs (® » | ~ ^ ¬ { } < >), "ii"/"jj" in a name, "fl" opening a
word of a place. python scan_chars.py <root> <out.json>"""
import json, sys, re, collections
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
ROOT = Path(sys.argv[1])
sys.path.insert(0, str(ROOT / 'scripts'))
from name_utils import BRIGADE_CONFIGS
SKIP = {122, 131, 132, 133, 134, 135, 136, 137, 138}
NAMES = ('last_name', 'first_name', 'middle_name', 'fathers_name')
PLACES = ('birth_place', 'death_place')
CYR = re.compile(r'[Ѐ-ӿ]')
LAT = re.compile(r'[A-Za-zčćžšđČĆŽŠĐ]')
SIGN = re.compile(r'[®»«|~^¬{}<>@#$%&*=+_\\]')
out = collections.defaultdict(list)
for code, cfg in sorted(BRIGADE_CONFIGS.items()):
    if code in SKIP:
        continue
    p = ROOT / 'website' / 'public' / cfg['json_file']
    if not p.exists():
        continue
    for s in json.loads(p.read_text(encoding='utf-8')):
        for k in NAMES + PLACES:
            v = s.get(k) or ''
            if not v:
                continue
            for w in re.split(r'[\s,()\-—/.;:]+', v):
                if not w:
                    continue
                if CYR.search(w) and LAT.search(w):
                    out['mixed'].append((s['soldier_id'], k, v))
                if re.search(r'[A-Za-zčćžšđČĆŽŠĐ]\d|\d[A-Za-zčćžšđČĆŽŠĐ]', w) and not re.fullmatch(r'\d+(a|b|ih|og|om|i|e)?', w):
                    out['digit'].append((s['soldier_id'], k, v))
                if CYR.search(w) and not LAT.search(w):
                    out['cyrillic'].append((s['soldier_id'], k, v))
            if SIGN.search(v):
                out['sign'].append((s['soldier_id'], k, v))
            if k in NAMES and re.search(r'ii|jj|[a-zčćžšđ][A-ZČĆŽŠĐ]', v.replace('-', ' ').replace("'", '')):
                if not re.search(r'(Mc|Mac|De|Di|La|Le|O)[A-Z]', v):
                    out['name_letters'].append((s['soldier_id'], k, v))
            if k in PLACES and re.search(r'(^|[\s\-—])[Ff]l[a-z]', v):
                out['fl'].append((s['soldier_id'], k, v))
for k, v in out.items():
    print(k, len(v))
    for x in v[:25]:
        print('  ', *x)
Path(sys.argv[2]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
