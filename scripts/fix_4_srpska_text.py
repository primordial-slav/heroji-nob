"""
The 4. srpska's entries as its scan misread them (2026-12-04, the user's "do the whole 4. srpska book too"). znaci.org re-typeset the
book from an OCR that read its Cyrillic in its own way: li, il or i as "š" ("Popšuo" Poginuo, "aprša" aprila, "Mijšvoje" Milivoje),
i or n as "gg" ("Bojnggk" Bojnik, "bolnicgg" bolnici), i as "p" or "n" ("Brngadi" Brigadi, "Lipolnst" Lipolist, "Paraćnn" Paraćin),
s as "e" ("Mitraljeeka"), rn and m confused. fix_entry_words.py mends one letter in the commonest words; this reads a word the
book prints at most three times, which no record of the site bears as a word, name or place, through up to two of those readings,
and takes the reading only where one word comes out that the book prints 20 times as often (and 10 times or more), or that
the site prints 50 times as often; a second reading a tenth as common or more leaves the word as it stands.

The text and the birthplace and place of death read from it are mended together (a field's word by the same table).

Run: python scripts/fix_4_srpska_text.py [--list] [--write START]
"""
import collections, itertools, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
sys.stdout.reconfigure(encoding='utf-8')
from name_utils import BRIGADE_CONFIGS

CODE = 21
WORD = re.compile(r'[A-ZČĆŽŠĐa-zčćžšđ]+')
SLOT = re.compile(r'ggg|gg|šš|š|rn|m|(?<=[a-zčćžšđ])[pnec]|(?<=[a-zčćžšđ])J(?=[a-zčćžšđ])')
READ = {'š': ['li', 'il', 'i', 'l', 'lj', 'ili', 'ji', 'ij', 'ni'], 'šš': ['ili', 'li', 'il', 'ii', 'lij', 'lil'],
        'gg': ['i', 'n', 'li', 'ni', 'in', 'u'], 'ggg': ['i', 'n', 'ni', 'in', 'ili'],
        'p': ['i', 'n'], 'n': ['i', 'u', 'r', 'l'], 'e': ['c', 's'], 'c': ['e', 'n'], 'J': ['l', 'j'],
        'rn': ['m'], 'm': ['rn']}
# what the list showed to be words of their own
NOT_SLIPS = {'Ranjenb', 'ranješka', 'aprš', 'Kamennci', 'Slatnnka'}
# the slips the book prints too often for the readings above to tell them (four times or more, and no other book prints them),
# each read by hand; the book's real villages that only it names (Kacabać, Slišane, Makrešane, Bratačić, Brkovljana) stay
MAP = {
    'aprnjla': 'aprila', 'aprnjta': 'aprila', 'aprša': 'aprila', 'aprita': 'aprila', 'aprnjča': 'aprila', 'aprnta': 'aprila',
    'aprma': 'aprila', 'airnjta': 'aprila', 'anrnjta': 'aprila', 'airita': 'aprila', 'anrnjča': 'aprila', 'aprnjl': 'april',
    'Bršadi': 'Brigadi', 'Bržadi': 'Brigadi', 'Britadi': 'Brigadi', 'Brngadi': 'Brigadi', 'bršade': 'brigade', 'Bršade': 'Brigade',
    'Brigadiod': 'Brigadi od', 'Brngadiod': 'Brigadi od', 'Brigadggod': 'Brigadi od',
    'Popšuo': 'Poginuo', 'godše': 'godine', 'četiZ': 'četi', 'četp': 'četi', 'bolniciu': 'bolnici u', 'bolnicnj': 'bolnici',
    'zemljoradnž': 'zemljoradnik', 'zemljoradšž': 'zemljoradnik', 'zemgoradnik': 'zemljoradnik', 'zemljoradšk': 'zemljoradnik',
    'zemljoradšš': 'zemljoradnik', 'radnž': 'radnik', 'vodnž': 'vodnik', 'Ranjenjanuara': 'Ranjen januara',
    'nrekomande': 'prekomande', 'nrekomandovan': 'prekomandovan', 'šumadijeke': 'šumadijske', 'foršranja': 'formiranja',
    'kodLovasa': 'kod Lovasa', 'kodĐakova': 'kod Đakova',
    'Mtadenovac': 'Mladenovac', 'Bojnnk': 'Bojnik', 'Bojnž': 'Bojnik', 'Bojšž': 'Bojnik', 'Ktadovo': 'Kladovo',
    'Oeečina': 'Osečina', 'Osečnna': 'Osečina', 'Osečša': 'Osečina', 'Mnjlanovac': 'Milanovac', 'Mnjtanovac': 'Milanovac',
    'Mšanovac': 'Milanovac', 'Tretenik': 'Trstenik', 'Trstennk': 'Trstenik', 'Vrčš': 'Vrčin', 'Prokuilje': 'Prokuplje',
    'Aleksšac': 'Aleksinac', 'Varvarš': 'Varvarin', 'Martšaca': 'Martinaca', 'Mnjtoševac': 'Miloševac',
}


def site_counts():
    words, names = collections.Counter(), set()
    for code, cfg in sorted(BRIGADE_CONFIGS.items()):
        p = ROOT / 'website/public' / cfg['json_file']
        if not p.exists() or code == 122 or 131 <= code <= 138:
            continue
        for s in json.loads(p.read_text(encoding='utf-8')):
            words.update(WORD.findall(s.get('additional_info') or ''))
            for f in ('last_name', 'first_name', 'middle_name', 'fathers_name', 'birth_place', 'death_place'):
                names.update(w.lower() for w in WORD.findall(s.get(f) or ''))
    return words, names


def readings(w):
    slots = [(m.start(), m.end(), m.group()) for m in SLOT.finditer(w)]
    for k in (1, 2):
        for pick in itertools.combinations(slots, k):
            for combo in itertools.product(*[READ[g] for _, _, g in pick]):
                out, last = '', 0
                for (a, b, g), c in zip(pick, combo):
                    out += w[last:a] + c
                    last = b
                yield out + w[last:]


def table(book, site, names):
    lower = collections.Counter()
    for w, n in site.items():
        lower[w.lower()] += n
    found = dict(MAP)
    for w, n in book.items():
        if n > 3 or len(w) < 4 or w in NOT_SLIPS or w in MAP:
            continue
        if lower[w.lower()] > n or w.lower() in names:
            continue                                   # a word or a name of its own somewhere on the site
        opts = collections.Counter()
        for r in set(readings(w)):
            if r in MAP:
                continue
            b, out = book.get(r, 0), site.get(r, 0) - book.get(r, 0)   # the reading must be common outside this book too
            if out >= 20 and ((b >= 10 and b >= 20 * n) or out >= 50 * n):
                opts[r] = max(b * 10, out)
        o = opts.most_common(2)
        if o and (len(o) == 1 or o[1][1] * 10 <= o[0][1]):
            found[w] = o[0][0]
    return found


def mend(t, tab):
    return WORD.sub(lambda m: tab.get(m.group(0), m.group(0)), t)


def main():
    site, names = site_counts()
    unit = json.loads((ROOT / 'website/public' / BRIGADE_CONFIGS[CODE]['json_file']).read_text(encoding='utf-8'))
    book = collections.Counter()
    for s in unit:
        book.update(WORD.findall(s.get('additional_info') or ''))
    tab = table(book, site, names)
    if '--list' in sys.argv:
        for w, r in sorted(tab.items(), key=lambda x: -book[x[1]]):
            print(w, '->', r, book[w], book[r], site.get(r, 0))
        print(len(tab), 'words')
    new = []
    for s in unit:
        fields = {}
        for f in ('additional_info', 'birth_place', 'death_place'):
            v = s.get(f) or ''
            m = mend(v, tab)
            if m != v:
                fields[f] = m
        if fields:
            slips = sorted({w for w in WORD.findall(s.get('additional_info') or '') + WORD.findall(s.get('birth_place') or '')
                            + WORD.findall(s.get('death_place') or '') if w in tab})
            new.append((s['soldier_id'], fields, slips))
    print(len(new), 'records')
    if '--write' in sys.argv:
        start = int(sys.argv[sys.argv.index('--write') + 1])
        cf = ROOT / 'corrections.json'
        raw = cf.read_text(encoding='utf-8')
        C = json.loads(raw)
        assert not any(start <= c['id'] < start + len(new) for c in C), 'ids taken'
        for i, (sid, fields, slips) in enumerate(new):
            what = ', '.join(f'"{w}" {tab[w]}' for w in slips)
            C.append({'id': start + i, 'action': 'edit', 'soldier_id': sid, 'fields': fields,
                      'reason': f"OCR error in the entry: {what} (the 4. srpska's scan reads li, il or i as š, i or n as gg, i as p or n; "
                                f"scripts/fix_4_srpska_text.py, 2026-12-04)"})
        cf.write_text(json.dumps(C, ensure_ascii=False, indent=2) + ('\n' if raw.endswith('\n') else ''), encoding='utf-8')
        print('written', start, start + len(new) - 1)


if __name__ == '__main__':
    main()
