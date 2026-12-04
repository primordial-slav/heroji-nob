"""
*Sećanja učesnika NOR-a i NOP-a prijepoljskog kraja* (Prijepolje 1986, Opštinski odbor Saveza udruženja boraca NOR-a
Prijepolje; doc 00003164 of the Poreklo library), a book across units: its list "Poginuli borci narodnooslobodilačkog
rata" (scan pp. 441-447, book pp. 442-448), the fallen fighters of the municipality village by village, each a run of
names:

    "БРАЈЕВИЋ Косте РАЈКО, ВАСИЉЕВИЋ Гаја СТЕВАН, ..."     surname, the father in the genitive, the given name

A few give the father's initial ("ЛУЧИЋ В. РАДОЈКА") or none ("МАРИЋЕВИЋ БРАНКО"), one a nickname ("МИЛЕНА — МИША").
The list says nothing more of a man: no years, no unit, no place of death. The scan's text layer garbles a name in
four, so all 411 are typed here from the page images (fetched 2026-12-04, `E:/Projects/poreklo-crawl/images/
prijepolje2/`), in Latin, as printed; `PRINTED` mends the book's own slips for the fields, the text keeps them.

Many of these men are in *Mileševski kraj* (9113, Divac's list of the same municipality's fallen, a short biography
each, by the older municipalities): an entry here that is one of Divac's men gets `same_as` (his entry there), so that
the two make one record (`build_ostali_borci.py`, `SAME_AS`); `--pairs` prints them, and the names left unpaired.

Output: data-extraction/poreklo/secanja-prijepolje-entries.json (IDs 9187 + the village's place (2 digits) + the
name's place in it (4 digits)). Usage: python data-extraction/parse_secanja_prijepolje.py [--pairs]
"""
from __future__ import annotations

import json
import re
import sys
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))
from safe_write import write_text  # noqa: E402

OUT = HERE / 'poreklo' / 'secanja-prijepolje-entries.json'
MILESEVSKI = HERE / 'poreklo' / 'milesevski-entries.json'
PREFIX = '9187'
DOC = 'b6ed63f4-83a8-458b-80d7-1d3dff4a056f/00000001/00000001/00003164'
OFFSET = -1                                  # scan page minus the book's page (scan 442 is p. 443)
TITLE = 'Sećanja učesnika NOR-a i NOP-a prijepoljskog kraja'
LIST = 'Poginuli borci narodnooslobodilačkog rata'
MUNICIPALITY = 'Prijepolje'

# the village (its heading, in the nominative), the scan page it starts on, its names as printed (in Latin)
VILLAGES = [
    ('Aljinovići', 442, """Brajević Koste Rajko, Vasiljević Gaja Stevan, Joksimović Sretka Ilija, Matović Ivana Milun,
        Matović Radiše Vukomir, Pejović Ananija Petar, Pejović Milana Vojko, Pejović Radovana Rajko, Rvović Radiše
        Slavko, Trmčić Bogdana Blagoje, Čakarević Neša Nofit, Čakarević Sretka Dragomir"""),
    ('Babine', 442, """Ajduković Đorđa Novica, Despotović Filipa Pero, Žarković Gavra Lazar, Zejaković Jovana Vidoje,
        Irić Mirka Slobodan, Kuburović Sima Vasilije, Kuburović Rista Vojko, Kuburović Mika Mihajlo, Marićević Branko,
        Milošević Milinka Milan, Puzović Sveta Radenko, Puzović Jovana Sveto, Puzović Janja, Spajić-Pavlović Tana
        Ristan, Steljić Radovana Radenko, Tomašević Rista Marko, Tomašević Rista Vojin, Tomašević Rista Rade"""),
    ('Brodarevo', 442, """Adilović Nurka Zulfo, Bećirović Husa Munir, Brajević Vukomira Čedomir, Vlahović Nedeljka
        Andrija, Drpljanin Bahta Alija, Dautović Rešida Izet, Žigović Sefera Hamdija, Janković Radovana Budimir,
        Jarčević Stojana Rakić, Juković Saita Vehbija, Kukuljac Ćazima Arif, Lazović Nikole Todor, Lazović Nikole
        Danilo, Langović Radovana Sredoje, Peruničić Ivana Milovan, Pilavac Maša Sulejman, Pušija Jula Ramiz,
        Radulović Vuka Bogdan, Radulović Vuka Vidak, Rakonjac Vidoja Rade, Tomović Milete Stevan, Halilović Bejta
        Džafer, Hanić Hasa Remzo, Špirtović Husa Osmo"""),
    ('Velika Župa', 442, """Vlahović Jovana Vojislav, Vlahović Savka Budimir, Veruović Sava Dušan, Dragojlović Mila
        Radomir, Drobnjak Kosta Radojica, Duraković Murata Pašo, Kukuljac Alimana Tahir, Kujović Hajra Šaćir, Lučić
        Đura Ružica, Lučić V. Radojka, Malešić Lazara Živko, Marić Sreta Milka, Marić Sreta Milojica, Marić Sreta
        Radojica, Mehonić Gaza Nedžib, Mehonić Fajka Amir, Nestorović Gliše Milan, Pjanović Toda Nikola, Potežica
        Vladisava Drago, Potežica Gvozda Nikola, Potežica Vladisava Draginja, Potežica Vladisava Vasilije, Ratković
        Milana Rajko, Rovčanin Sinana Hakija, Sredojević Anđelka Miko, Sredojević Milana Milenko, Sredojević Sava
        Jovo, Sredojević Milovana Radojica, Stojadinović Milike Milosav, Tomašević Vladisava Dušan, Tomašević
        Vladisava Milan, Tomašević Todora Vladisav, Tomašević Gavra Ljubica, Tomašević Milinka Vuk, Hadžalić Kambera
        Ćamil, Hadžalić Muja Šećo, Špica Vukole Mihajlo, Špica Đerosima Milovan, Špica Rada Drago, Špica Mića
        Čedo"""),
    ('Drenova', 443, """Aksentijević Miloša Svetomir, Divac Marka Miloš, Divac Miloša Velisava, Divac Miloša Milan,
        Dumić Jaćima Radisav, Dumić Radisava Dragomir, Dumić Radisava Budimir, Dučić Petra Brane, Dučić Petra
        Radivoje, Dučić Milojice Radomir, Dučić Vlada Mile, Đerić Sreda Ljubomir, Lacmanović Vidoja Božo, Martinović
        Sava Nedeljko, Mustajbegović Murata Hasan, Nestorović Vladisava Rajko, Ninčić Stevana Slavenko, Petrić
        Radojice Sredoje, Puzović Jovana Dušan, Puzović Jovana Milena, Puzović Jovana Milica, Puzović Jovana Uroš,
        Radaković Đorđa Vojko, Radaković Nikole Đorđo, Reljić Miloša Jovan, Romandić Mihajla Nikodin, Tomašević Vasa
        Mihajlo, Špica Sretka Milenko"""),
    ('Ivanje', 443, """Babić Milana Radojica, Veruović Vojina Miodrag, Vulović Sretena Zdravko, Divac Borisava Rasko,
        Divac Vasilija Vitomir, Divac Vasilija Vojislav, Divac Krsta Simeun, Divac Lazara Rajko, Divac Miladina
        Dragomir, Divac Mihajla Milinko, Divac Milovana Rade, Divac Petka Vlade, Divac Petka Čedo, Divac Radojice
        Aleksandar, Divac Staniše Diko, Divac Simenuna Jovanka, Divac Staniše Nikola, Divac Simenuna Sreten, Divac
        Milike Ljubisav, Divac Vukole Mihajlo, Divac Kira Zdravka, Divac Simenuna Todosije, Divac Lazara Ilija, Divac
        Sava Vukola, Divac Sredoja Miladin, Divac Staniše Persa, Divac Marka Dragomir, Dragutinović Milana Dragomir,
        Dučić Đurđija Dušan, Drčelić Vula Milun, Đerić Mihajla Vukola, Đerić Milana Milosav, Đerić Milaana Rade,
        Đoković Vasa Milorad, Đoković Dimitrija Dragomir, Đoković Đura Dušan, Đoković Đura Mihajlo, Žugić Boža
        Anđelko, Janjušević Sima Milorad, Janjušević Đura Spasoje, Koković Vukole Đorđije, Koković Svetomira Vasilije,
        Lazović Lazara Ratko, Marušić Vuka Radoš, Marušić Đerasima Miloš, Marušić Milana Dojčilo, Marušić Milana
        Sretko, Marušić Nikole Savo, Memišahović Hasana Ramo, Parandilović Gavrila Milan, Parandilović Tola Nedeljko,
        Rondić Alije Ćamil, Rondić Paša Imšir, Rondić Muharema Huso, Rondić Ahma Ibro, Rondić Hama Jusuf, Sredojević
        Andrije Milutin, Sredojević Mika Radomir"""),
    ('Jabuka', 444, """Ajduković Jovana Uroš, Brašnjević Mikajla Dimitrije, Vujašević Obrada Čedo, Gačević Stanka
        Sredo, Grujičić Spasoja Obrad, Matović Jovana Cvijo, Petrić Milojice Ilija, Petrić Dika Radojica, Reljić
        Novaka Vučko"""),
    ('Kamena Gora', 444, """Gluščević Milinka Veselin, Gluščević Andrije Dmitra, Gluščević Vasa Čedo, Gluščević
        Milosava Ljubo, Dučić Milana Dušan, Kečić Obrada Perko, Kijanović Voja Spaso, Kijanović Ilije Radojica,
        Kijanović Milojice Milovan, Pejović Arsenija Čedo, Ćuković Jevta Vlade, Cmiljanović Vladisava Svetozar,
        Cmiljanović Petre Milun, Čović Vasilija Milorad, Čović Mijata Obrad, Čović Mijajla Radenko, Čović Petra
        Čedo"""),
    ('Kolovrat', 444, """Jezdović Novice Boško, Janković Vukadina Milan, Karača Milana Mihajlo, Minić Đerosima
        Slobodan, Miodragović Milinka Ljubiša, Ninčić Dika Ljubica, Stojadinović Milete Milena"""),
    ('Mijani', 444, """Bebarević Vasilija Čedo, Drobnjak Sredoja Milorad, Kijanović Radovana Vojin, Kajević Nasufa
        Šerif, Kijanović Radisava Živojin, Lujinović Kadra Bajro, Mašović Rašida Vehbija, Popadić Neško, Ćuković
        Boška Nedeljko, Cmiljanović Đorđa Petko"""),
    ('Mileševo', 444, """Alispahić Salka Suljo, Bakić Osmana Ibro, Kapidžić Maše Ahmet, Kapidžić Fejza Džanko,
        Matović Rada Dragomir, Matović Uroša Rade, Muranović Bejta Ramo, Mutabdžija Hasa Muharem, Mušanović Meda
        Bećir, Pantović Petra Rade, Pejović Staniše Krsto, Hurić Murata Mustafa, Kapidžić Osmana Mustafa"""),
    ('Orašac', 445, """Aljović Sulejmana Numan, Aljović Hula Bajro, Baković Borisava Radoje, Baković Vuka Krsto,
        Baković Stevana Rajko, Baković Rada Milan, Bjelak Bešira Agan, Zejak Todora Milija, Kepić Salka Nahod,
        Memović Selmana Ferah, Nuković Hazira Mustafa, Poturak Muja Ilijaz, Trmčić Naila Hanefija, Halilović Šeća
        Hanefija, Halilović Meha Šemso"""),
    ('Prijepolje', 445, """Andonović Đorđija Bore, Andonović Đorđija Branislava, Bajković Pavle, Bajković Sava Lepa,
        Bašović Alije Mahmut, Bašović Mahmuta Nazmija, Brašnjević Marka Fimka, Bećirbašić Salka Sulejman,
        Borisavljević Svetomira Zorica, Brbović Zifa Šahin, Bukušić Mara Dušan, Vesnih Muharema Ćamil, Veljović
        Mustafe Salko, Veljović Hasana Mustafa, Vukosavljević Sretena Dušan, Vukašinović Vukole Žarko, Velić Halil,
        Delić Mustafe Omer, Delić Omera Murat, Dumić Milosava Vaso, Jusufagić Salka Hasan, Kostadinović Sreta Lazar,
        Kugić Abdulaha Izulin, Milovanović Vlada Mile, Marković Nikole Dana, Melunović Ramiz, Melunović Ćazim,
        Melunović Aga Šemso, Minić Milan, Mitrović Vojina Radomir, Mujezinović Abida Adem, Musabegović Muja Nijazija,
        Muškić Ibra Huso, Nestorović Sima Ljubiša, Pavlović Mila Radomir, Pašanović Mehmeta Abdurahman, Pejović
        Milovana Svetomir, Perić Miloša Vladimir, Perić Miloša Spasoje, Pilav Avda Bećir, Purić Filiman, Pušonjić
        Sava Bosiljka, Radičević Špira Branko, Rizović Riza Hasib, Selmanović Mušana Sait, Selmanović Ćamila Muhamed,
        Sekulić Rada Drago, Sekulić Petra, Simić Jevđena Velisav, Skadrak Arifa Mahmut, Stanišić Mihajla Miodrag,
        Stanišić Mihajla Radoslav, Tomašević Vukosava Zora, Tomašević Vukosav, Tomašević Anđa, Terić Simo, Ćupović
        Većira Zajim, Hadžagić Derviša Tufo, Hašimbegović Ibrahima Sajit, Hašimbegović Mehmeda Muhamded, Cvijetić
        Mihajla Radojica, Cvijović Velimira Milena (Miša), Cvijović Velimira Olga, Cvijović Jakova Živko, Cvijović
        Mihajla Spasoje, Čavić Ešrefa Izet, Čarkilović Milorada Radovan, Čelebić Adema Ferko, Čović Nikole Miloš,
        Džidić Ajdina Šućro, Šećeragić Murata Ferid"""),
    ('Sedobro', 445, """Bojović Petra Radoš, Bojović Ljuba Pero, Bojović Petra Radenko, Varaklić Radovana Dragomir,
        Golubović Vukojice Radovan, Đerić Petra Rajko, Đerić Petra Milojica, Kuveljić Boža Rajko, Kuburović Jova
        Radovan, Kuburović Mihajla Radojica, Laušević Stojana Novica, Laušević Novice Milan, Laušević Novice Rajko,
        Mićević Miloša Milenko, Mićević Nedeljka Radojica, Mrdaković Milisava Milan, Ninčić Raka Dušan, Ninčić Dušana
        Mihajlo, Radulović Milorada Krsto, Pušonjić Gleda Milojica"""),
    ('Seljašnica', 446, """Agić Meha Ćazim, Agić Salka Džemajil, Baković Todora Mihajlo, Grujičić Petra Živko,
        Drobnjak Milosava Rade, Dumić Gavrila Vukola, Dučić Laza Milovan, Zildžović Abdurahmana Mujo, Zindović Mika
        Milovan, Jusović Halila Ahmet, Kraljević Miloša Branko, Knežević Sreda Miloš, Kuburović Đorđa Vojko, Morača
        Radisava Vukojica, Mušović Hasana Ragib, Ostojić Miluna Radenko, Pjanović Marka Radovan, Topalović Vukadina
        Milan, Topisirović Đorđa Đuka, Hrustemović Halila Alija, Cvijović Milosava Radenko, Cvijović Toša Božidar,
        Cvijović Jakova Tošo, Đurić Ranka Milojko, Šubarić Ignjata Vojin, Šubarić Đina Stevan, Škrbović Filipa
        Radmila, Škrbović Filipa Ratko, Škrbović Filipa Radojica"""),
    ('Slatina', 446, """Alomerović Rašida Huso, Brdar Arifa Rahmo, Bojović M. Miloš, Bojović Perka Rade, Bojović P.
        Božo, Vranić Perka Budimir, Vuković Nedeljka Vukić, Vuković Janka Vladimir, Vuković Nedeljka Janko, Vuković
        Pavića Vuko, Drašković Mijajla Svetozar, Đurđević Alije Mule, Đurović Vuka Rade, Zejak P. Radoje, Joković
        Baja Mihajlo, Joković Mijajla Miloš, Jovanović Milete Jagoda, Kriještorac Begana Vejsil, Medojević Mikajla
        Nikola, Medojević Miluna Mihajlo, Perišić Zaja Jagoš, Nodbićanin Šaćira Abid, Krgović Obrada Lale, Puletić
        Jovete Đorđije, Puletić Jovana Puleta, Rovčanin Milete Janko, Rovčanin M. Jagoš, Čabarkapa Spasoja Aksentije,
        Šćepanović Boža Bukić, Šćepanović Luke Zarije, Šćepanović Miluna Božo, Španjević J. Gojko"""),
    ('Stranjani', 446, """Adilović Saita Ramčo, Alađuz Miloša Jegdomir, Baković Krsta Dobrica, Baković Krsta Ivka,
        Baković Krsta Đorđije, Vranić Vukajla Anto, Zejak Krsta Risto, Janjušević Marinka Milija, Marinković Spasoja
        Žarko, Mandić Lazara Vojislav, Marinković Borisava Milojica, Novković Novaka Sreten, Novković Novaka Blagoje,
        Novosel Stevana Anđelko, Pušica Uroša Ratko, Sarić Milosava Radoje, Slović Radivoja Budimir, Trmčić Ignjata
        Ratomir, Trmčić Ognjena Živko, Trmčić Ognjena Milutin, Filipović Mila Miloje, Filipović Mila Dušan, Filipović
        Mila Pero, Čpajak Filipa Dragojle, Čpajak Milije Ratko"""),
    ('Toci', 447, """Bjelić Nikole Jovan, Dosković Milojice Radovan, Juruković Milana Mile, Puzović Jovana Uroš,
        Sofijanić Ljubisava Milorad, Stiković Mihajla Milosav, Stiković Mihajla Milan, Stikovih Mihajla Spasoje,
        Stiković Vulete Mihajlo, Stiković Vidoja Milorad, Stiković Steva Sava, Stiković Vulete Milja, Tomić Vasa
        Radojica, Tošović Sava Vukajlo, Tošović Vojina Miloš, Šalipurović Arsenija Milan"""),
    ('Džurovo', 447, """Baković Mika Milovan, Veruović Sima Rade, Veruović Sima Lazar, Vidaković Rista Miljko,
        Vidaković Gavra Milivoje, Derikonjić Radovana Dimitrije, Derikonjić Radovana Jevđo, Kolović Ilije Svetko,
        Ninčić Jovana Milenko, Ninčić Sreta Jovan, Radomirović Velimira Radovan, Radović Milića Radoš, Ratković Vukole
        Dušan, Ratković Krsta Milenka, Ratković Milorada Radomir, Ratković Milosava Radomir, Ratković Petka Milka,
        Radović Avrama Milan, Reković Rista Miloš, Ružić Simenuna Miloš, Čočović Mila Krsto"""),
]

# the book's own slips, mended in the fields (the text keeps them as printed)
PRINTED = {'Milaana': 'Milana', 'Stikovih': 'Stiković'}


def viewer_url(scan: int) -> str:
    return f'https://biblioteka.poreklo.rs/ResCarta/jsp/RcWebImageViewer.jsp?doc_id={DOC}&pg_seq={scan}'


def parse_name(text: str) -> dict:
    nick = ''
    m = re.fullmatch(r'(.+?) \((\w+)\)', text)
    if m:
        text, nick = m.groups()
    words = text.split()
    if len(words) == 3:
        last, father, first = words
    elif len(words) == 2:
        (last, first), father = words, ''
    else:
        raise ValueError(text)
    printed = text + (f' — {nick}' if nick else '')
    return {'printed': printed, 'last_name': PRINTED.get(last, last), 'fathers_name': PRINTED.get(father, father),
            'first_name': PRINTED.get(first, first), 'nick': nick}


def fold(s: str) -> str:
    s = s.replace('đ', 'dj').replace('Đ', 'Dj')
    return ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()


def like(a: str, b: str) -> float:
    a, b = fold(a), fold(b)
    return 1.0 if a == b else SequenceMatcher(None, a, b).ratio()


def fathers_fit(a: str, b: str) -> float | None:
    """How well two printed fathers agree (an initial, or none, agrees with any father of its letter), else None"""
    a, b = fold(a).rstrip('.'), fold(b).rstrip('.')
    if not a or not b:
        return 0.5
    if len(a) == 1 or len(b) == 1:
        return 0.6 if a[0] == b[0] else None
    r = SequenceMatcher(None, a, b).ratio()
    return r if r >= 0.6 else None


def milesevski_pairs(entries: list[dict]) -> dict[str, tuple[str, float]]:
    """Each entry here that is one of Divac's men. Divac's list is the scan's text layer, so a name there is often a
    letter or two off (Б read as Ђ: "Đaković" for Baković; Д as Л: "Lučić" for Dučić; "Stašššć" for Stanišić), and his
    given names are at times another form of the name (Mihailo, Spaso, Đorđo). A pair needs the surname alike, the
    given name alike, the fathers agreeing (an initial with its letter), and each the other's best fit; the village
    (Divac's older municipalities hold this list's villages, and his entry names the hamlet) adds to the score.
    `NOT_SAME` holds the fits read and found to be two men, `SAME` the pairs read and found to be one where the scan
    spoiled Divac's surname past the rule ("Hmmm Ššana Mihailo")."""
    div = json.loads(MILESEVSKI.read_text(encoding='utf-8'))
    div = [d for d in div if d['soldier_id'] not in SAME.values()]
    score = {}
    for e in entries:
        if e['soldier_id'] in SAME:
            continue
        for d in div:
            if (e['soldier_id'], d['soldier_id']) in NOT_SAME:
                continue
            s_last, s_first = like(e['last_name'], d['last_name']), like(e['first_name'], d['first_name'])
            if fold(d['first_name']).startswith(fold(e['first_name'])[:4]) or \
                    fold(e['first_name']).startswith(fold(d['first_name'])[:4]):
                s_first = max(s_first, 0.8)
            f = fathers_fit(e['fathers_name'], d['fathers_name'])
            if s_last < 0.7 or s_first < 0.6 or f is None or s_last + s_first < 1.6:
                continue
            here = fold(e['born_in'].split(',')[0])[:5] in fold(d['additional_info'] + ' ' + d['born_in'])
            score[e['soldier_id'], d['soldier_id']] = s_last + s_first + f + (0.5 if here else 0)
    best_e, best_d = {}, {}
    for (e, d), s in score.items():
        if s > best_e.get(e, ('', 0))[1]:
            best_e[e] = (d, s)
        if s > best_d.get(d, ('', 0))[1]:
            best_d[d] = (e, s)
    out = {e: (d, round(s, 2)) for e, (d, s) in best_e.items() if best_d[d][0] == e}
    out.update({e: (d, 9.0) for e, d in SAME.items()})
    return out


# fits of the rule read against both entries and found to be two men (this list's entry, Divac's)
NOT_SAME: set[tuple[str, str]] = set()
# one man where Divac's entry is past the rule (this list's entry: Divac's), read by hand on 2026-12-04: the scan
# spoiled his name, the two books print it otherwise, or his father's initial is a Cyrillic В read as B
SAME: dict[str, str] = {
    '9187020014': '9113000024',   # Spajić-Pavlović Tana Ristan, Babine: Spajić Tana Ristan, teacher, born in Babine
    '9187050013': '9113000226',   # Lacmanović Vidoja Božo, Drenova: Lojanica Vidoja Božo, born 1902 in Drenova
    '9187050016': '9113000229',   # Nestorović Vladisava Rajko, Drenova: Nestorović "B." (В.) Rajko, Drenova
    '9187060031': '9113000176',   # Đerić Mihajla Vukola, Ivanje: "Peti" Mihaila Vukola, born in Dučevo
    '9187060040': '9113000184',   # Janjušević Đura Spasoje, Ivanje: Janjušević Đura Pajo
    '9187060042': '9113000186',   # Koković Svetomira Vasilije, Ivanje: Koković "Stena" Vasilije
    '9187080005': '9113000135',   # Dučić Milana Dušan, Kamena Gora: "Mmm" Mila Dušan, born in Kamena Gora
    '9187110008': '9113000209',   # Mutabdžija Hasa Muharem, Mileševo: Mustajbegović Hasa Muharem, Hisardžik
    '9187130029': '9113000290',   # Minić Milan, Prijepolje: Minić Milan "Vrećar", born 1900 in Prijepolje
    '9187130032': '9113000293',   # Musabegović Muja Nijazija, Prijepolje: Musabegović Muse Nijazija
    '9187130049': '9113000309',   # Simić Jevđena Velisav, Prijepolje: Simić Jevđena Veselin
    '9187130051': '9113000311',   # Stanišić Mihajla Miodrag, Prijepolje: "Stašššć" Mihaila Miodrag
    '9187130052': '9113000312',   # Stanišić Mihajla Radoslav, Prijepolje: "Stašššć" Mihaila Radosav
    '9187140018': '9113000258',   # Ninčić Dušana Mihajlo, Sedobro: "Hmmm Ššana" Mihailo, born in Sedobro
    '9187150007': '9113000344',   # Dučić Laza Milovan, Seljašnica: "Dušć" Laza Milovan
    '9187160003': '9113000056',   # Bojović M. Miloš, Slatina: Bojović "B." Miloš, born 1920 in Slatina
}


def main():
    entries = []
    for v, (village, scan, text) in enumerate(VILLAGES, 1):
        names = [re.sub(r'\s+', ' ', n).strip() for n in text.split(',')]
        for i, name in enumerate(names, 1):
            p = parse_name(name)
            full = ' '.join(x for x in (p['last_name'], p['fathers_name'], p['first_name']) if x)
            entries.append({
                'soldier_id': f'{PREFIX}{v:02d}{i:04d}',
                'name': full,
                'last_name': p['last_name'],
                'also': [],
                'first_name': p['first_name'],
                'nick': p['nick'],
                'fathers_name': p['fathers_name'],
                'birth_year': '',
                'born_in': f'{village}, {MUNICIPALITY}',
                'death_year': '',
                'death_place': '',
                'survived': False,
                'units': [],
                'additional_info': f'{LIST}, {village}: {p["printed"]}',
                'list': LIST,
                'book_title': TITLE,
                'source_url': viewer_url(scan),
                'source_page': scan - OFFSET,
                '_village': village,
            })
    pairs = milesevski_pairs(entries)
    for e in entries:
        if e['soldier_id'] in pairs:
            e['same_as'] = pairs[e['soldier_id']][0]
        del e['_village']
    write_text(OUT, json.dumps(entries, ensure_ascii=False, indent=1) + '\n')
    print(len(entries), 'entries ->', OUT.name, f'({len(pairs)} paired with Mileševski kraj)')
    if '--pairs' in sys.argv:
        div = {d['soldier_id']: d for d in json.loads(MILESEVSKI.read_text(encoding='utf-8'))}
        for e in entries:
            if e.get('same_as'):
                d = div[e['same_as']]
                print(f"  {pairs[e['soldier_id']][1]:4} {e['soldier_id']} {e['additional_info'][len(LIST) + 2:]:<45}"
                      f" = {d['soldier_id']} {d['additional_info'][len(d['list']) + 2:][:110]}")
        taken = {e['same_as'] for e in entries if e.get('same_as')}
        print("Divac's men unpaired:")
        for d in div.values():
            if d['soldier_id'] not in taken:
                print(f"  {d['soldier_id']} {d['additional_info'][len(d['list']) + 2:][:120]}")
        print('unpaired:')
        for e in entries:
            if not e.get('same_as'):
                print(f"  {e['soldier_id']} {e['additional_info'][len(LIST) + 2:]}")


if __name__ == '__main__':
    main()
