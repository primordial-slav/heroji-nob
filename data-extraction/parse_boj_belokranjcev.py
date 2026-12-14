"""
The partisans and the assembly members of Bela krajina named in Rudi Vogrič, Boj Belokranjcev (Ljubljana, Partizanska knjiga,
1973; znaci.org 00003/2866-2868.pdf, three files of one book; website/public/pdfs/boj-belokranjcev.pdf holds the title page,
the colophon and the four pages of names): a book across units.

  list 0, p. 342   a photographed typescript of autumn 1943, the platoon of the partisan guard of Dragatuš: 20 men, each with
                   his day of birth, village and house number, some with a duty: fighters;
  list 1, p. 535   the members of the first district liberation assembly of Bela krajina, which met on 18 June 1944: 54, most
                   with a village ("Jože Bahorič iz Pribincev"); two of them are soldiers (a deputy commissar of a VDV company,
                   one of the Belokranjski odred);
  lists 2 and 3,   the members of the county assemblies of Metlika and Črnomelj of autumn 1944, 65 and 83, each after the
  pp. 536-537      villages that elected him; where he is from the book doesn't say, so no birthplace.
The assembly members are the movement's people (`role` activist, as the committee members of other books). Eight sat in the
first assembly and in one of the later: one entry each. Two of one name from other villages stay two (Anton Škof, Anton Plut,
Jože Miketič, Alojz Cvitkovič, Ivan Žalec). The book's own OCR is clean; the names are typed here with the pages open.

Output: data-extraction/znaci/boj-belokranjcev-entries.json (IDs 9210 + the list, three digits, and the place in it, three).
Usage: python data-extraction/parse_boj_belokranjcev.py
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pdfplumber  # noqa: E402
from pdf_coords import viewer_words  # noqa: E402

BOOK = 'boj-belokranjcev'
PDF = HERE.parent / 'website' / 'public' / 'pdfs' / f'{BOOK}.pdf'
OUT = HERE / 'znaci' / f'{BOOK}-entries.json'
PREFIX = '9210'

# surname|given name|day of birth|village and house|duty|the row's middle on the page (points)
GUARD = """
Macarol|Rudolf|1902-04-10|Dragatuš 29|vodnik|96.2
Pelko|Rudolf|1913-04-16|Novo mesto|vodnik-telefonist|109.6
Marolt|Franc|1910-10-07|Dragatuš 29|vodni delegat|122.3
Henigman|Franc|1909-11-18|Breznik 6|telefonist|135.4
Brodarič|Jože|1906-02-21|Dragatuš 13||148.1
Kump|Jože|1902-07-21|Obrh 37||160.8
Tomc|Miha|1914-09-13|Dragatuš 9||173.5
Grabrijan|Tone|1914-01-14|Knežina 22||185.8
Matkovič|Janko|1906-06-17|Golek 2||198.1
Adam|Peter|1914-04-14|Dragatuš 1||210.8
Bohte|Janez|1904-07-17|Obrh 10||223.1
Mavrin|Franc|1907-09-04|Sela 8||236.5
Kump|Franc|1906|Obrh 28|desetar|249.6
Barič|Franc|1926-12-04|Dragatuš 26||262.3
Mušič|Janez|1923-12-01|Dragatuš 2|kurir|275.4
Henigman|Ferdo|1913-10-04|Breznik 6||288.8
Mavrin|Janez|1899-10-29|Veliki Nerajec 13||302.7
Metež|Jože|1920-12-09|Sela 16||315.4
Simonič|Ivan|1912-08-21|Dragatuš 56||328.1
Klobučar|Tone|1908-01-01|Knežina 7||341.9
"""
# as printed, then his village's own form and its municipality
DISTRICT = (
    'Jože Bahorič iz Pribincev=Pribinci, Črnomelj; Jože Bajuk iz Drašičev=Drašiči, Metlika; Stanka Bajuk-Peterin iz '
    'Čuril=Čurile, Metlika; Niko Belopavlovič iz Dolnjega Suhorja=Dolnji Suhor, Metlika; Matija Brodarič iz '
    'Gribelj=Griblje, Črnomelj; Martin Brodarič, namestnik politkomisarja čete VDV brigade; Ivan Bukovec iz Kota=Kot, '
    'Semič; Franc Cerar iz frontnega gledališča; Jože Černe iz Črnomlja=Črnomelj; Anton Črnugelj iz Grabrovca=Grabrovec, '
    'Metlika; dr. De Gleria iz Metlike=Metlika; Francka Dolenc iz Gornjih Laz pri Rožnem dolu=Gornje Laze, Semič; Peter '
    'Drakulič iz Perudin=Perudina, Črnomelj; Jure Fortun iz Krasinca=Krasinec, Metlika; Tone Grahek iz Mavrlena=Mavrlen, '
    'Črnomelj; Ivan Gusič s Stražnjega vrha=Stražnji Vrh, Črnomelj; Franc Jakljevič iz Dolnje Lokvice=Dolnja Lokvica, '
    'Metlika; Niko Jakofčič iz Cerkvišča=Cerkvišče, Črnomelj; Mica Jančar iz Kašče=Kašča, Semič; Jože Jankovič iz Velikih '
    'sel pri Adlešičih=Velika Sela, Črnomelj; Aleksander Javornik iz Črnomlja=Črnomelj; Franc Jesih z Belčjega vrha=Belčji '
    'Vrh, Črnomelj; Stanko Klemenčič iz Sel pri Suhorju=Sela, Metlika; Franc Kocjan iz Butoraja=Butoraj, Črnomelj; Peter '
    'Koren iz Črnomlja=Črnomelj; Anton Kosec iz Podrebre=Podreber, Semič; Jože Kozjan iz Božakovega=Božakovo, Metlika; Tone '
    'Križan z Otoka=Otok, Metlika; Ivan Malešič iz Metlike=Metlika; Jurij Matkovič s Tanče gore=Tanča Gora, Črnomelj; Jurij '
    'Muhič iz Drežnika=Drežnik, Črnomelj; Janez Pečarič iz belokranjskega odreda; Matija Peteh iz Velikih sel pri '
    'Adlešičih=Velika Sela, Črnomelj; Lojze Petrič iz Radovice=Radovica, Metlika; Matija Petric iz Tuševega dola=Tušev Dol, '
    'Črnomelj; Jože Plut s Starihovega vrha=Starihov Vrh, Semič; Anton Puhek iz Obrha=Obrh, Črnomelj; Tone dr. Ravnikar iz '
    'Kanižarice=Kanižarica, Črnomelj; Peter Romanič iz Podgore=Podgora, Črnomelj; Ivan Stegne iz Goleka pri Vinici=Golek, '
    'Črnomelj; Slavko Sašek iz Metlike=Metlika; Janez Škof iz Bereče vasi=Bereča vas, Metlika; Žan Škrinjar iz '
    'Črešnjevca=Črešnjevec, Semič; Stanko Šmid iz Gradca=Gradac, Metlika; Jure Špehar iz Damelj=Damelj, Črnomelj; Franc '
    'Šprajcar iz Lokev=Lokve, Črnomelj; Karel Šterk iz Kočevja=Kočevje, Črnomelj; Anton Šuštaršič iz Semiča=Semič; Janez '
    'Vitkovič iz Črnomlja=Črnomelj; Anton Vraničar iz Slamne vasi=Slamna vas, Metlika; Ivan Žalec s Hriba pri Vinici=Hrib, '
    'Črnomelj; Martin Žugelj z Gornjih Dobravic=Gornje Dobravice, Metlika; Jože Železnik iz Črnomlja=Črnomelj; Janez Žunič '
    'iz Grma=Grm, Metlika')
# the villages that elected him, then his name (";" between two of one place)
METLIKA = (
    'Cerkvišče — Peter Starešinič, Dobravice — Martin Žugelj, Grm — Janez Tomc, Geršiči-Krivoglavice — Jože Milavec, '
    'Gradac-Klošter — Julij Malešič, Krasinc — Janez Jakofčič, Mlake-Boršt-Boginja vas-Prilozje-Kapljišče-Škrilje — Janez '
    'Šegina, Otok — Anton Križan, Podzemelj — Božidar Žugelj, Vranoviči-Okljuka — Jože Petrovič, Zemelj — Anton Rus, '
    'Metlika-mesto — Ivan Malešič; Zvonko Grbec; Marko Fuks; Julij Kopinič; Slavko Sašek, Križevska vas — Anton Vukšinič, '
    'Bojanja vas — Anton Rajk, Boldraž in Božakovo-Rakovec — Anton Mavretič, Čurile-Svržaki — Janez Govednik, '
    'Drašiči-Krmačina — Anton Pavlovič, Krašnji vrh — Matija Vukšinič, Radovica-Radoši — Anton Mazi, Radoviči — Anton '
    'Kočevar, Rosalnice — Jože Matjašič, Slamna vas — Anton Vraničar, Vidošiči — Ivan Rus, Želebej — Jože Vukšinič, '
    'Železniki — Jože Plesec, Bereča vas — Martin Videtič, Bušinja vas — Marija Nemanič, Dole — Ana Cimermanič, Dolnja '
    'Lokvica — Franc Jenič, Dolnji Suhor — Neža Fink, Dragomlja vas — Anton Plut, Gornja Lokvica — Anton Škof, Gornji Suhor '
    '— Marija Klemenčič, Grabrovec — Jože Stojnič, Hrast — Danica Rudman, Malo Lešče — Ignac Dravinc, Ravnace — Katarina '
    'Stepan, Sela-Luže — Anton Škof, Škemljevec — Niko Reba, Trnovec — Ivan Nemanič, Jugorje-Božič vrh-Mačkovec — Matija '
    'Kolar, Brezova reber — Jaka Plut, Cerovec-Hrib — Adalbert Božič, Coklovca-Kašča-Sela pri Sv. Duhu — Ivan Sever, '
    'Črešnjevec — Anton Plut, Gornje Laze-Pribišje — Tina Golobič, Grabreče-Sodnji vrh — Janez Kambič, Kal — Janez Pašič, '
    'Krvavčji vrh — Anton Nemanič, Maline — Janko Predovič, Omota — Anton Strniša, Osojnik — Jože Ramuta, Podreber — Žan '
    'Simonič, Potoki-Prelogi-Brezje pri Rožnem dolu — Štefan Kapš, Rožni dol-Hrib — Franc Hutar, Semič — Julij Hočevar, '
    'Štrekljevec — Jože Golobič, Vavpča vas-Mladica-Trata — Milka Mihelčič, Vrtača-Stara gora — Matija Vidmar, naselje nad '
    'postajo Semič-Gaber-Sela — Edvard Štefan, Primostek — Jože Muc')
CRNOMELJ = (
    'Črnomelj — Peter Koren; Martin Plut; Josip Fabjan; Etbin Černe; Janko Cimerman; Niko Balkovec, Loka — Janko Mišica, '
    'Vojna vas-Dolenja vas-Žagarci — Jože Bohte, Dobliče-Blatnik — J. Štrbenc, Doblička gora-Grič-Mavrlen — Franc Radovič, '
    'Jelševnik-Snečji vrh — Matija Banovec, Jerneja vas-Angeli — Jože Tomc, Kočevje-Kanižarica — Ferdo Prebil, Otovec-Sela '
    'pri Otovcu — Jakob Suhorepec, Rožič vrh-Naklo-Sredgora-Rodine-Planina — Jože Erjavec, Stražnji vrh — Pepca Vrščaj, '
    'Svibnik-Dolenja Paka-Zajčji vrh — Anton Špehar, Tušev dol-Talčji vrh — Leopold Jerman, Belčji vrh — Peter Kuzma, '
    'Butoraj-Zorenci — Janko Ilenič, Dragatuš-Breznik-Pustigradec-Podlog — Alojz Žvab, Golek pri Dragatušu-Sela pri '
    'Dragatušu — Jože Gašparič, Knežina — Jože Dragoš, Kvasica-Dragovanja vas — Janez Bahor, Mala Lahinja-Črešnjevec pri '
    'Dragatušu — Franc Kunič, Veliki Nerajec — Janez Mušič, Mali Nerajec — Štefan Snedec, Obrh — Janez Radovič, '
    'Šipek-Brdarci — Miha Ivanič, Tanča Gora — Jurij Matkovič, Velika Lahinja — Jože Gregorič, Zapudje — Franc Žalec, '
    'Adlešiči — Jože Milek, Bedenj — Matija Črnič, Čudno selo — Jože Mišica, Desinc — Jože Sedlar, Dolenjci — Alojz '
    'Cvitkovič, Fučkovci-Rim — Jože Kralj, Griblje-Dragoši — M. Šterk; Miha Štravs, Pavičiči-Zastava — Franc Bohte, '
    'Pribinci — Jože Terdič, Purga-Pobrežje — Alojz Cvitkovič, Velika in Mala sela — Nikolaj Mušič, Tribuče — Stanko Šmit, '
    'Vrhovci-Gorenjci — Jože Miketič, Čeplje — Rudolf Ferjan, Deskova vas-Kovača vas-Paka — Miha Majerle, Dol-Prelesje — '
    'Peter Madrenič, Predgrad-Jelenja vas — Jure Mihelič, Radenci-Dečina — Jože Rade, Sodevci-Kot — Jurij Mašič, Stari '
    'trg-Močile — Franc Blažon, Vimolj-Kralji-Brezovica — Marko Majerle, Zagozdac-Podgora — Peter Romanič, Gorence-Sodinja '
    'vas — Ivan Golobič, Kot — Franc Šercelj ml., Lipovec-Brezje pri Vinjem vrhu-Nestoplja vas-Pugled-Starihov vrh-Trebnji '
    'vrh — Anton Štubler, Lokve-Gorenja Paka-Rožanc — A. Kočevar, Mihelja vas-Ručetna vas-Petrova vas — Jože Kukar, '
    'Stranska vas-Moverna vas-Krupa-Praprot — Alojz Stariha, Vinji vrh-Brstovec — Francka Novak, '
    'Žuniči-Škavrini-Paunoviči-Vukobrati — Jože Mržljak, Zilje-Balkovci-Dejani-Paulini-Grduni — Mirko Cvetaš, '
    'Vukovci-Otok-Kovačji grad — Blaž Flajnik, Vinica-Ogulin-Sečje selo — Jože Miketič, Učakovci — Franc Kalčevič, '
    'Špeharji-Breg-Hrib-Selce — Ivan Švegelj, Gornji in Dolnji Suhor — Anton Dražumerič, Stara Lipa — Ivan Brajdič, Sinji '
    'vrh-Daljne njive — Ivan Špehar, Preloka — Janko Radovič, Gornji Podklanec — Vince Vitkovič, Dolnji Podklanec — Ivan '
    'Benc, Perudine — Jože Špehar, Nova Lipa-Drežnik — Ivan Frankovič, Milič selo — Nikola Milič, Marindol — Maks '
    'Stipanovič, Golek pri Vinici — Franc Prekselj, Drenovec — Ivan Tomc, Damelj-Drage-Kot — Jože Fortun, Bojanci — Rade '
    'Kordič, Hrast — Ivan Žalec')
PAGES = {0: 3, 1: 4, 2: 5, 3: 5}                                    # the site PDF's page (Črnomelj runs on to page 6)
PRINTED = {3: 342, 4: 535, 5: 536, 6: 537}
# of the first assembly, also in a later one: (list, place) there -> his place in the first
BOTH = {(2, 2): 'Martin Žugelj', (2, 8): 'Anton Križan', (2, 12): 'Ivan Malešič', (2, 16): 'Slavko Sašek', (2, 26): 'Anton Vraničar',
        (3, 1): 'Peter Koren', (3, 30): 'Jurij Matkovič', (3, 55): 'Peter Romanič'}
AS_FIRST = {'Anton Križan': 'Tone Križan'}
SOLDIERS = {'Martin Brodarič', 'Janez Pečarič'}
WOMEN = {'Stanka', 'Francka', 'Mica', 'Marija', 'Ana', 'Neža', 'Danica', 'Katarina', 'Tina', 'Milka', 'Pepca'}


def fold(s: str) -> str:
    # (the scan's text has "čeme" for Černe)
    return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode()).replace('rn', 'm')


class Page:
    """A page's letters in reading order, each with its word: a name is found after the one before it"""
    def __init__(self, page):
        self.words = viewer_words(page)
        self.letters = [(c, i) for i, w in enumerate(self.words) for c in fold(w['text'])]
        self.text = ''.join(c for c, _ in self.letters)
        self.at = 0

    def find(self, name: str, whole: bool = False) -> list[tuple] | None:
        name = {'Ivan Benc': 'Ivan Bene', 'Peter Kuzma': 'Kuzma Peter'}.get(name, name)             # (the scan's text)
        for words in (name.split(),) if whole else (name.split(), name.split()[1:]):              # (the scan spoiled "Anton" before Vukšinič)
            i = self.text.find(''.join(map(fold, words)), self.at)
            if 0 <= i < self.at + (260 if self.at else 600):
                break
        else:
            return None
        self.at = i + len(''.join(map(fold, words)))
        return self.boxes(i, self.at)

    def anywhere(self, name: str) -> list[tuple] | None:
        """The name's first place on the page that opens a word (a book whose names stand in running text in no order)"""
        s = ''.join(map(fold, name.split()))
        i = self.text.find(s)
        while i > 0 and self.letters[i - 1][1] == self.letters[i][1]:
            i = self.text.find(s, i + 1)
        return self.boxes(i, i + len(s)) if i >= 0 else None

    def boxes(self, start: int, end: int) -> list[tuple]:
        """The boxes of the words that hold these letters, one a line"""
        hit = [self.words[k] for k in sorted({k for _, k in self.letters[start:end]})]
        lines = [[hit[0]]]
        for w in hit[1:]:
            (lines[-1].append(w) if abs(w['bottom'] - lines[-1][-1]['bottom']) < 4 else lines.append([w]))
        return [(min(w['x0'] for w in l) - 1, min(w['top'] for w in l) - 1, max(w['x1'] for w in l) + 1, max(w['bottom'] for w in l) + 1)
                for l in lines]


def boxed(e: dict, page: int, rects: list) -> dict:
    r = [[round(v, 1) for v in x] for x in rects]
    e.update(pdf_file=f'{BOOK}.pdf', pdf_page=page, pdf_x=r[0][0], pdf_y=r[0][1], pdf_x_end=max(x[2] for x in r), pdf_y_end=r[-1][3])
    if len(r) > 1:
        e['pdf_rects'] = r
    return e


def elected(text: str) -> list[tuple[str, str]]:
    return [(where, n) for part in text.split(', ') for where, names in [part.split(' — ')] for n in names.split('; ')]


def member(raw: str) -> tuple[str, str]:
    """(surname, given name): "Tone dr. Ravnikar", "Franc Šercelj ml.", "dr. De Gleria" """
    words = re.sub(r'\b(?:dr|ml)\. ?', '', raw).strip()
    if words == 'De Gleria':
        return words, ''
    given, _, last = words.partition(' ')
    return last, given


def entry(no: int, k: int, last: str, given: str, text: str, **more) -> dict:
    return {'soldier_id': f'{PREFIX}{no:03d}{k:03d}', 'name': f'{last} {given}'.strip(), 'last_name': last, 'also': [], 'first_name': given,
            'nick': '', 'fathers_name': '', 'birth_year': '', 'born_in': '', 'death_year': '', 'units': [], 'additional_info': text, **more}


def main() -> None:
    out, first = [], {}
    with pdfplumber.open(PDF) as pdf:
        pages = {n: Page(pdf.pages[n - 1]) for n in (4, 5, 6)}
    for k, row in enumerate(GUARD.strip().split('\n'), 1):
        last, given, day, home, duty, y = row.split('|')
        village = re.sub(r' \d+$', '', home)
        born = '. '.join(str(int(x)) for x in reversed(day.split('-')[1:])) + f'. {day[:4]}' if '-' in day else day
        e = entry(0, k, last, given, f"rojen {born}, {home}{', ' + duty if duty else ''}. Vod partizanske straže Dragatuš, jesen 1943.",
                  birth_year=day[:4], born_in=village if village == 'Novo mesto' else f'{village}, Črnomelj', list='vod partizanske straže Dragatuš')
        if '-' in day:
            e['birth_date'] = day
        out.append(boxed(e, 3, [(38, float(y) - 5.5, 312, float(y) + 5.5)]))
    for k, raw in enumerate(DISTRICT.split('; '), 1):
        shown, _, home = raw.partition('=')
        m = re.match(r'(.+?)(?:,| iz | s | z )(.*)$', shown)
        name, rest = m[1], shown[len(m[1]):].strip(' ,')
        last, given = member(name)
        who = 'Odposlanka' if given in WOMEN else 'Odposlanec'
        rest = rest[0].upper() + rest[1:]
        text = f'{"Dr., " + rest[0].lower() + rest[1:] if "dr." in name else rest}. {who} prve okrožne narodnoosvobodilne skupščine Bele krajine, 18. junija 1944.'
        e = entry(1, k, last, given, text, born_in=home, list='odposlanci prve okrožne narodnoosvobodilne skupščine Bele krajine')
        if name not in SOLDIERS:
            e['role'] = 'activist'
        rects = pages[4].find(name)
        assert rects, name
        first[name] = e
        out.append(boxed(e, 4, rects))
    for no, text, county in ((2, METLIKA, 'Metlika'), (3, CRNOMELJ, 'Črnomelj')):
        page = 5
        for k, (where, name) in enumerate(elected(text), 1):
            last, given = member(name)
            rects = pages[page].find(name)
            if not rects and page == 5:
                page, rects = 6, pages[6].find(name)
            assert rects, name
            said = (f'okrajne narodnoosvobodilne skupščine {county}, jeseni 1944, za volilno enoto {where}'
                    f'{" (mlajši)" if "ml." in name else ""}.')
            if (no, k) in BOTH:
                assert BOTH[no, k] == name, (name, BOTH[no, k])
                e = first[AS_FIRST.get(name, name)]
                e['additional_info'] = e['additional_info'][:-1] + f', in {said}'
                continue
            out.append(boxed(entry(no, k, last, given, f'{"Odposlanka" if given in WOMEN else "Odposlanec"} {said}', role='activist',
                                   list=f'odposlanci okrajne narodnoosvobodilne skupščine {county}'), page, rects))
    ids = [e['soldier_id'] for e in out]
    assert len(ids) == len(set(ids))
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"{len(out)} people: {sum('role' not in e for e in out)} fighters, {sum('role' in e for e in out)} assembly members")


if __name__ == '__main__':
    main()
