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

ROOT = Path.cwd()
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
    # every unit's own words in one pass; the table per unit, with the 4. srpska's own map left out
    MAP.clear()
    books, names = {}, set()
    for code, cfg in sorted(BRIGADE_CONFIGS.items()):
        p = ROOT / 'website/public' / cfg['json_file']
        if not p.exists() or code == 122 or 131 <= code <= 138:
            continue
        c = collections.Counter()
        for s in json.loads(p.read_text(encoding='utf-8')):
            c.update(WORD.findall(s.get('additional_info') or ''))
            for f in ('last_name', 'first_name', 'middle_name', 'fathers_name', 'birth_place', 'death_place'):
                names.update(w.lower() for w in WORD.findall(s.get(f) or ''))
        books[code] = c
    site = collections.Counter()
    for c in books.values():
        site.update(c)
    lower = collections.Counter()
    for w, n in site.items():
        lower[w.lower()] += n
    out = {}
    for code, book in books.items():
        tab = table(book, site, names)
        only = [(w, n) for w, n in book.most_common() if n >= 4 and lower[w.lower()] == n and w.lower() not in names]
        out[code] = {'table': {w: [r, book[w], book.get(r, 0), site.get(r, 0) - book.get(r, 0)] for w, r in tab.items()}, 'only': only[:200]}
        print(code, BRIGADE_CONFIGS[code]['json_file'], len(tab), len(only))
    Path(sys.argv[1]).write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
