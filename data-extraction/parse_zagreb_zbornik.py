"""
The first Zagreb partisans, the city's saboteurs of 1941 and its Party committee, from Zagreb 1941-1945, Zbornik sjećanja 1
(Gradska konferencija SSRNH, Institut za historiju radničkog pokreta Hrvatske and Školska knjiga, Zagreb 1982; znaci.org
00001/126.pdf; website/public/pdfs/zagreb-zbornik-sjecanja-1982.pdf holds the title page, the imprint and the seven pages of
the lists): a book across units. The rest of the book is recollections, which name people only in passing.

  list 1, pp. 306-307   Ante Dobrila's roll of the First Zagreb detachment „Silvestar Pelcl“ (July-August 1941): sixteen
                        fighters, each with trade and fate. The seventeenth, "Jožica", has no surname and has no entry;
  list 2, pp. 98-99     those who took part in the sabotage of 1941: 97 bare names (the strike groups: activists, as in the
                        book of Dotršćina; three are a surname alone: Civin, Margetić, Vrabec);
  list 3, pp. 101-104   the members of the local committee of the KPH in 1941: 24 short lives, the fallen and the survivors.
One person in two of the lists is one entry, under the list with more about them. The scan cut the first letters of the lines
on the left-hand pages: they are restored from the alphabet, the sentence and the same names elsewhere in the book.
(The scan's text has "Pelei" for Pelcl, "Šibi" for Šibl and "Tibor Zelinka" among the surnames.)

Who is in another book of the site, or in a unit (read by hand, 2026-12-14), is in SAME and in the corrections.

Output: data-extraction/znaci/zagreb-zbornik-sjecanja-1982-entries.json (IDs 9211 + the list, three digits, and the place in
it, three).
Usage: python data-extraction/parse_zagreb_zbornik.py
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pdfplumber  # noqa: E402
from parse_boj_belokranjcev import Page, boxed, fold  # noqa: E402

BOOK = 'zagreb-zbornik-sjecanja-1982'
PDF = HERE.parent / 'website' / 'public' / 'pdfs' / f'{BOOK}.pdf'
OUT = HERE / 'znaci' / f'{BOOK}-entries.json'
PREFIX = '9211'

# page of the site's PDF | surname, given name, nickname | role | born: year, place | death: type, day or year, place | as printed
DETACHMENT = """
8|Pelcl, Silvestar, ||,|streljan, 1942-02-11, Zagreb|komandir odreda, elektromehaničarski radnik. Aktivni sudionik u sindikalnom revolucionarnom pokretu. Predratni član SKOJ-a i KPJ. Zbog svoje revolucionarne djelatnosti izveden pred Sud za zaštitu države 1936, s drugaricom Raušević, Markom Bećem i drugima. Uhvaćen kao komandir odreda sa Zvonimirom Komaricom u selu Prgomelju. Osuđen je na smrt strijeljanjem i ustaški su ga krvnici 11. veljače 1942. pogubili u Maksimiru kraj Zagreba.
8|Čorković, Jandrija, ||,|streljan, 1941, Zagreb|borac, student filozofije. Kao skojevac izbačen je iz učiteljske škole u Banjoj Luci. Školovanje nastavlja u Zagrebu, gdje završava učiteljsku školu i nastavlja revolucionarni rad u SKOJ-u i kao član KPH. Poslije izvršene akcije na žandare probija se u Zagreb. Na relaciji Sesvete–Dubrava uhapšen je od ustaša i strijeljan u rujnu 1941. u Zagrebu.
8|Fürst, Zvonko, ||,|streljan, 1941, Zagreb|borac, učenik III razreda srednjotehničke škole u Zagrebu, član SKOJ-a od 1941, kandidat za prijem u KPH. Uhvaćen na ilegalnom radu u Zagrebu. Strijeljan u jesen 1941. u Zagrebu.
8|Fürst, Josip, ||,|poginuo, 1941, Žumberak|borac, učenik, član SKOJ-a od 1940. Poginuo u Žumberku u jesen 1941.
8|Špalj, Branko, ||,|streljan, 1942-03-13,|borac, student veterine. Predratni član SKOJ-a i KPH. Uhvaćen od domobrana kad je išao na izviđanje u jednom selu kod Bjelovara. U Bjelovaru je osuđen na smrt. Pomilovan je na deset godina robije. Nakon uspješnog bijega iz bjelovarskog zatvora, uhvaćen i strijeljan od ustaša 13. ožujka 1942.
8|Rajman, Rudolf, ||,|ubijen, 1942-05-16, Jasenovac|borac, električar. Rezervni avijatičar. Uhvaćen 12. rujna 1941. interniran u Jasenovac gdje je 16. svibnja 1942. ubijen.
8|Mirković, Đuro, Čiča||,|poginuo, 1943, Senj|borac, soboslikar, u partizanima diverzant. Poginuo u Senju 1943.
8|Fistrić, Josip, ||,|streljan, 1941, Dotršćina (Zagreb)|borac, soboslikar, predratni član SKOJ-a. Uhvaćen u listopadu 1941. Strijeljan u Dotrščini u studenome 1941.
9|Šragaj, Branko, ||,|poginuo, 1942-04-25,|borac, učenik, predratni skojevac, poginuo kao borac Prvog zagorskog partizanskog odreda 25. travnja 1942.
9|Švagelj, Branko, ||,||borac, dalji podaci nepoznati.
9|Biškup, Petar, Veno||,|poginuo, 1945,|borac, soboslikar. U SKOJ-u i Partiji od prije rata. Poginuo kao komandant 32. divizije X korpusa zagrebačkog u činu potpukovnika u veljači 1945. Proglašen narodnim herojem.
9|Grozaj, Marijan, ||,|umro, 1945,|borac, učenik III razreda srednjotehničke škole u Zagrebu. Politkomesar 18. brigade XII divizije. Umro od tifusa 1945.
9|Kuzmiak, Ivan, ||,||borac, zidarski radnik. Predratni član Partije. U toku NOB-a nalazio se na raznim dužnostima. Umro.
9|Pećar, Zdravko, Marijan||,||borac, učenik, predratni skojevac.
9|Komarica, Zvonimir, ||,||borac, učenik srednjotehničke škole. Predratni skojevac. Aktivist među srednjoškolskom omladinom. Član KPH. Bio zatvoren u Kerestincu. Uhvaćen sa Silvestrom Pelclom. Osuđen na 10 godina robije, zatočen u Lepoglavi do srpnja 1943, kada slavonske jedinice NOV oslobađaju zatočenike. U NOB-u na raznim vojnim dužnostima. Živi u Zagrebu.
9|Dobrila, Ante, ||,||sekretar — politkomesar odreda. Privatni namještenik. Predratni član SKOJ-a i Partije. U toku rata nalazi se na partijskim i vojnim dužnostima. Živi u Opatiji.
"""
SABOTEURS = (
    'Augustinović Albin, Bahorić Joža, Blažina Slavko, Bronzin Ognjeslav, Belić Braco, Budak Gvozden, Borošak Milan, '
    'Berislavić Anđelko, Brumnić Adam, Brumen Ivan, Butković Milan, Biber Antun, Borja Ivan, Cazi Josip, Civin, Curi Ivan, '
    'Cvitaš Nikola, Češnjak Antun, Čuklić Zvonko, Čuljat Josip, Dvorščak Dragica, Dvorščak Milan, Dumbović Kata, Đaković Joco, '
    'Durašković Đuro, Gržinčić Juraj, Gluhak Ivan, Gluhak Vlado, Galjer Vilim, Galjer Nada, Goljački Dragutin / '
    'Gredelj Janko, Horvat Arnold, Horvat Ivan, Ilak Josip, Jutriša Janko, Jurinac Marija, Korošec Karlo, Kroflin Rudolf, '
    'Komar Slavko, Kovačević Vojo, Kovačić Albin, Korošec Miha, Kranjc Štefica, Kolar Valent, Lajner Božo, Lončar Vilim, '
    'Megla Vinko, Milković Ante, Margetić, Martin Mojmir, Mlinarić Stjepan, Marković Ljubo, Milišić Vinko, Markon Slavko, '
    'Mesarić Blaž, Milčinović Olga, Malek Stjepan, Malešević Branko, Milišić Branko, Majer Boris, Perković Nikola, Pap Pavle, '
    'Poslek Ivan, Pikunić Mijo, Rakić Krešo, Rukavina Pero, Rukavina Ivo, Rubčić Nikola, Rupčić Fanika, Rubinić Duško, '
    'Rogan Zvonko, Seljan Tvrtko, Seljan Drago, Stanišak Franjo, Sabol Ivan, Savić Ljubo, Slak Josip, Šarić Ljubo, Šibl Ivan, '
    'Šakić Nikola, Špalj Milan, Špalj Branko, Špalj Luka, Triglavčan Boris, Zelinka Tibor, Tenjer Stjepan, Tkalčec Regina, '
    'Ugarković Stipe, Vrabec, Vragotuk Stjepan, Vidaković Dušan, Vračarić Lazo, Vidan Josip, Vezić Berislav, Vili Josip, '
    'Zlatić Savo')
COMMITTEE = """
5|Božac, Antun, Cinci-Pinci|activist|1910, Putin, Istra|poginuo, 1941-07-14, Obrež|zvan Cinci-Pinci, rođen 1910. god. u Putinu, Istra. Slastičarski radnik. Član KP od 1936. god. Uhapšen 6. V 1941. Poginuo 14. VII 1941. kod sela Obrež prilikom bijega zatvorenika iz logora u Kerestincu.
5|Benceković, Stjepan, |activist|1919, Horvati|ubijen, , Stara Gradiška|rođen 1919. god. u Horvatima. Učenik. Član SKOJ-a od 1937. god. i član KP od 1941. Sekretar MK SKOJ-a Zagreb i član PK SKOJ-a 1941. god. Uhapšen 22. VIII 1941. i odveden u Jasenovac, a zatim u Staru Gradišku, gdje je ubijen prilikom pokušaja bijega.
5|Češnjak, Antun, |activist|1909, Tkalec|ubijen, 1941, Zagreb|rođen 1909. god. u Tkalcu. Stolarski radnik. Član KP od 1929. god. Uhapšen 8. VIII 1941. i uskoro ubijen u zatvoru.
5|Dakić, Božidar, |activist|1909, Klipino Brdo, Karlovac|streljan, , Zagreb|rođen 1909. god. u selu Klipino Brdo, kotar Karlovac. Pekarski radnik. Član KP od 1936. god. Španski borac. Uhapšen 9. XI 1941. U Enciklopediji Jugoslavije stoji da je strijeljan dva dana nakon hapšenja, a u knjizi Ivana Šibla Zagreb 1941. da je strijeljan u veljači 1942. godine.
5|Đaković, Joco, |activist|,|ubijen, ,|metalski radnik, uhapšen 11. XI 1941. Ubijen u logoru.
6|Heiligstein, Nada, |activist|1911, Zagreb|umro, 1941-08-07, Zagreb|rođena 1911. u Zagrebu. Službenik. Uhapšena 28. VI. Izvršila samoubojstvo u zatvoru 7. VIII 1941.
6|Han, Josip, ||1914, Stari Grad|poginuo, 1942, Korenica|rođen 1914. god. u Starigradu. Krojački radnik. Član KP od 1939. god. Otišao u partizane 10. III 1942. Poginuo u Korenici kao komesar čete.
6|Kovačević, Vojo, |activist|1913, Dolovi|ubijen, 1941-09-02, Zagreb|rođen 1913. god. u Dolovima. Službenik. Član KP od 1937. god. Uhapšen 2. IX 1941. i istog dana ubijen na policiji.
6|Marković, Jovica, |activist|1903, Pakrac|ubijen, 1941, Jadovno|rođen 1903. god. u Pakracu. Metalski radnik. Uhapšen 18. IV 1941. Iste godine u julu ubijen u Jadovnu.
6|Simenić, Marko, |activist|,|ubijen, ,|metalski radnik. Uhapšen 15. XI 1941. Ubijen u logoru.
6|Šakić, Nikola, |activist|1916, Brnjeuška, Glina|streljan, 1941-09-11, Rakov Potok|rođen 1916. god. u Brnjeuški, Glina. Radnik. Član KP od 1939. god. Uhapšen 8. IX 1941. i strijeljan u Rakovu potoku 11. IX 1941.
6|Turković, Josip, ||1907, Sombor|poginuo, 1941-09-07, Pribić|rođen 1907. god. u Somboru. Službenik. Član KP mnogo godina prije rata. Uhapšen 17. III 1941. Uspio je pobjeći prilikom općeg bijega zatvorenika iz logora u Kerestincu noću od 13. na 14. VII 1941. i dolazi u Zagreb. U augustu odlazi u novoformiranu partizansku četu u Žumberak i tamo pogine 7. IX 1941. kod sela Pribića.
6|Ahmetović, Lutvo, |activist|1914, Trebinje||rođen 1914. god. u Trebinju. Ekonomist. Član SKOJ-a od 1934. god., a KP od 1935. god. Otišao iz Zagreba u novembru 1942. Bio sekretar OK Pokuplje i OK Cazin. Po oslobođenju bio član Izvršnog vijeća Sabora, poslanik Savezne skupštine i član CK SKH.
6|Belinić, Marko, ||1911, Jakovlje||rođen 1911. god. u Jakovlju, Hrvatsko zagorje. Krznarski radnik. Član KP od 1934. god. Vijećnik ZAVNOH-a i AVNOJ-a, komesar II operativne zone, general-major u rezervi. Po oslobođenju predsjednik Saveza sindikata i SUBNOR-a za Hrvatsku, poslanik Sabora i Savezne skupštine, član Izvršnog komiteta KPH i član CK KPJ.
6|Biber, Antun, ||1910, Podturen, Čakovec||rođen 1910. god. u Podturenu, Međimurje. Obućarski radnik. Član KP od 1939. Sekretar Oblasnog komiteta Zagrebačke oblasti, vijećnik ZAVNOH-a i AVNOJ-a. Po oslobođenju ministar u vladi Hrvatske i u Saveznoj vladi. Organizacioni sekretar CK KPH i član CK KPJ.
6|Božičević, Ivan, ||1909, Križ||rođen 1909. u Križu. Krojački radnik. Član KP od 1934. god. Sekretar Oblasnog komiteta Zagrebačke oblasti, vijećnik ZAVNOH-a i AVNOJ-a. Po oslobođenju generalni sekretar CV Saveza sindikata i SO SUBNOR-a, poslanik u Saveznoj skupštini, član CK KPH i CK KPJ.
6|Gržetić-Kovačić, Marija, Maca||1910, Zagreb||rođena 1910. god. u Zagrebu. Tekstilna radnica, član KP od 1935. god. Član MK Zagreb od 1938. god. Uhapšena 30. III 1941. Pobjegla iz logora „Danica“ kod Koprivnice 26. XII 1941. i odlazi u partizane. Godine 1943. bila izabrana za predsjednicu Glavnog odbora AFŽ Hrvatske. Po oslobođenju član CK SKH i narodni poslanik.
6|Mesarić, Blaž, ||1910, Goričan, Čakovec||rođen 1910. god. u Goričanu, Međimurje. Građevinski radnik. Član KP od 1934. god. Uhapšen 17. X 1941. Uz pomoć osoblja bolnice Sveti Duh, gdje se nalazio kao uhapšenik na liječenju od posljedica mučenja, pobjegao 1. IV 1942. U partizane odlazi X 1942. Bio je komesar Moslavačkog područja i u OZN-i za Moslavinu. Po oslobođenju u OZN-i za Zagreb i u raznim organima vlasti grada Zagreba.
6|Milković, Ante, |activist|1917, Smiljan, Gospić||rođen 1917. god. u Smiljanu, Gospić. Metalski radnik. Član KP. Uhapšen 8. IX 1941. Zamijenjen. Bio je član Oblasnog komiteta Zagrebačke oblasti. Poslije oslobođenja član CK KPH, poslanik Sabora i Savezne skupštine.
7|Puklek, Stjepan, ||1916, Zagreb||rođen 1916. god. u Zagrebu. Limarski radnik. Član KP od 1939. god. Otišao iz Zagreba 14. III 1942. Bio je organizacioni sekretar OK Varaždin i pomoćnik komesara 32. divizije. Poslije oslobođenja organizacioni sekretar Gradskog komiteta u Zagrebu i član CK SKH.
7|Rob, Antun, |activist|1909, Mursko Središće|umro, 1965, Beograd|rođen 1909. god. u Murskom Središču. Metalski radnik. Član KP od 1937. god. U drugoj polovici augusta 1941. odlazi u Međimurje, a zatim u Budimpeštu, gdje se uključuje u mađarski pokret otpora. U Jugoslaviju se vraća 1948. god. Predsjednik CU Saveza radnika mjesne industrije i zanatstva, zatim glavni savezni inspektor u Ministarstvu rada. Umro 1965. godine u Beogradu.
7|Slatković, Nikola, ||1909, Zdenci, Zaprešić||rođen 1909. u selu Zdenci, Zaprešić. Obućarski radnik. Član KP od 1940. god. U partizane odlazi 17. V 1942. Bio je sekretar Kotarskog komiteta Dvor na Uni, član OK Banije i sekretar OK Zagreb. Poslije oslobođenja sekretar OK Zagreb i poslanik Sabora.
7|Turković, Ružica, |activist|1913, Zagreb||rođena 1913. god. u Zagrebu. Tekstilna radnica. Član KP od 1933. god. Član MK Zagreb od 1940. god. Sekretar Pokrajinskog odbora Narodne pomoći u 1941. god. Odlazi iz Zagreba u martu 1942. god. Bila je član OK KPH za Hrvatsko primorje, OK Pokuplje i OK Zagreb. Poslije oslobođenja član Gradskog komiteta Zagreb, član Sekretarijata Republičkog vijeća SSH, poslanik u Saboru.
7|Vanić, Mirko, ||1908, Sisak|umro, 1973, Zagreb|rođen 1908. u Sisku. Bravarski radnik. Godine 1936. osuđen po Zakonu o zaštiti države na tri godine robije. U kaznionici u Sremskoj Mitrovici primljen u KP. Član MK Zagreb od 1940. god. U partizane odlazi početkom decembra 1941. Bio je komesar bataljona u Drugoj dalmatinskoj i Četvrtoj proleterskoj brigadi. Po oslobođenju predsjednik CO Sindikata metalskih radnika i na raznim drugim funkcijama u rukovodstvima sindikata u federaciji i SR Hrvatskoj. Umro je 1973. godine u Zagrebu.
"""
# the same person's entry in another book; a list where that entry is tied to no third one
SAME = {
    'Pelcl Silvestar': ['9209000494', '9208050125'], 'Fürst Zvonko': '9209000196', 'Rajman Rudolf': '9061003486',
    'Fistrić Josip': '9209000184', 'Biškup Petar': '9002000084',
    'Benceković Stjepan': '9208049002', 'Dakić Božidar': '9209000123', 'Heiligstein Nada': '9208087024', 'Han Josip': '9061001669',
    'Kovačević Vojo': '9208076005', 'Marković Jovica': '9124000025', 'Šakić Nikola': '9002001111', 'Turković Josip': '9208051015',
    'Belinić Marko': '9002000065', 'Biber Antun': '9002000077', 'Milković Ante': '9007001892',
    'Bronzin Ognjeslav': '9209000075', 'Budak Gvozden': '9007000197', 'Borošak Milan': '9208038005',
    'Berislavić Anđelko': '9209000048', 'Čuklić Zvonko': '9209000118', 'Dvorščak Dragica': '9208096002',
    'Dvorščak Milan': '9208096001', 'Dumbović Kata': '9208030001', 'Gluhak Vlado': '9036000395', 'Galjer Vilim': '9002000330',
    'Gredelj Janko': '9002000349', 'Korošec Karlo': '9208052001', 'Kroflin Rudolf': '9002000571', 'Komar Slavko': '9002000520',
    'Kovačić Albin': '9209000355', 'Lajner Božo': '9208047018', 'Megla Vinko': '9002000710', 'Milišić Vinko': '9209000452',
    'Malek Stjepan': '9209000423', 'Malešević Branko': '9208064025', 'Perković Nikola': '9209000500', 'Pap Pavle': '9002000862',
    'Rakić Krešo': '9209000554', 'Rukavina Pero': '9209000575', 'Seljan Tvrtko': '9209000589', 'Seljan Drago': '9209000588',
    'Šibl Ivan': '9002001128', 'Špalj Milan': '9002001143', 'Špalj Luka': '9208058014',
}
WOMEN = {'Dragica', 'Kata', 'Nada', 'Marija', 'Štefica', 'Olga', 'Fanika', 'Regina'}
SABOTEURS_AT = (3, 4)
AFTER = {5: 'poginuli u NOB', 8: 'SILVESTAR PELCL'}                     # the heading a list starts under
IN_SCAN = {'Borošak Milan': 'Borošak lilan', 'Zelinka Tibor': 'Tibor Zelinka', 'Šibl Ivan': 'Šibi Ivan', 'Kranjc Štefica': 'Kranjc Stefica'}


def paragraphs(page: Page) -> list[tuple[float, float, float, float, str]]:
    """The page's paragraphs (a wider gap parts them): box and text"""
    lines: list[list[dict]] = []
    for w in sorted(page.words, key=lambda w: (w['bottom'], w['x0'])):
        if lines and abs(w['bottom'] - lines[-1][0]['bottom']) < 4:
            lines[-1].append(w)
        else:
            lines.append([w])
    out: list[list[list[dict]]] = []
    for ln in lines:
        if out and ln[0]['bottom'] - out[-1][-1][0]['bottom'] < 13.6:
            out[-1].append(ln)
        else:
            out.append([ln])
    return [(min(w['x0'] for l in p for w in l) - 1, min(w['top'] for l in p for w in l) - 1,
             max(w['x1'] for l in p for w in l) + 1, max(w['bottom'] for l in p for w in l) + 1,
             ' '.join(w['text'] for l in p for w in sorted(l, key=lambda w: w['x0']))) for p in out]


def entry(no: int, k: int, last: str, given: str, text: str, **more) -> dict:
    e = {'soldier_id': f'{PREFIX}{no:03d}{k:03d}', 'name': f'{last} {given}'.strip(), 'last_name': last, 'also': [], 'first_name': given,
         'nick': '', 'fathers_name': '', 'birth_year': '', 'born_in': '', 'death_year': '', 'units': [], 'additional_info': text, **more}
    if e['name'] in SAME:
        e['same_as'] = SAME[e['name']]
    return e


def lives(no: int, rows: str, what: str, blocks: dict) -> list[dict]:
    out, at = [], {}
    for k, row in enumerate(rows.strip().split('\n'), 1):
        page, who, role, born, died, text = row.split('|')
        last, given, nick = (x.strip() for x in who.split(','))
        year, _, place = (x.strip() for x in born.partition(','))
        # the paragraph: the next one on its page, after the list's heading, that opens with the given name
        n = int(page)
        if n not in at:
            at[n] = next((i + 1 for i, b in enumerate(blocks[n]) if AFTER.get(n) and AFTER[n] in b[4]), 0)
        i = next(i for i in range(at[n], len(blocks[n])) if fold(given) in fold(blocks[n][i][4][:45]))
        at[n] = i + 1
        e = entry(no, k, last, given, f'{what}: {text}', nick=nick, birth_year=year, born_in=place, list=what)
        if role:
            e['role'] = role
        if died:
            kind, when, where = (x.strip() for x in died.split(',', 2))
            e.update(death_type=kind, death_year=when[:4], **({'death_date': when} if '-' in when else {}), death_place=where)
        out.append(boxed(e, n, [blocks[n][i][:4]]))
        out[-1]['pdf_file'] = f'{BOOK}.pdf'
    return out


def main() -> None:
    with pdfplumber.open(PDF) as pdf:
        pages = {n: Page(pdf.pages[n - 1]) for n in range(3, 10)}
    blocks = {n: paragraphs(p) for n, p in pages.items()}
    out = lives(1, DETACHMENT, 'Proziv boraca Prvog zagrebačkog partizanskog odreda „Silvestar Pelcl“', blocks)
    committee = lives(3, COMMITTEE, 'Članovi Mjesnog komiteta KPH za Zagreb 1941', blocks)
    known = {e['name']: e for e in out + committee}
    pages[3].at = pages[3].text.index(fold('cupljeni podaci'))
    k = 0
    for n, part in zip(SABOTEURS_AT, SABOTEURS.split(' / ')):
        for name in part.split(', '):
            k += 1
            last, _, given = name.partition(' ')
            shown = IN_SCAN.get(name, name)
            # a name whose first letter the scan cut is looked up without it
            rects = next((r for cut in (0, 1, 2) if (r := pages[n].find(shown[cut:], whole=True))), None)
            assert rects, name
            said = f"{'sudionica' if given in WOMEN else 'sudionik'} u diverzantskim akcijama u Zagrebu 1941."
            if name in known:
                known[name]['additional_info'] += ' ' + said[0].upper() + said[1:]
                continue
            e = entry(2, k, last, given, said[0].upper() + said[1:], role='activist', list='sudionici u diverzantskim akcijama u Zagrebu 1941')
            out.append(boxed(e, n, rects))
            out[-1]['pdf_file'] = f'{BOOK}.pdf'
    out += committee
    ids, names = [e['soldier_id'] for e in out], {e['name'] for e in out}
    assert len(ids) == len(set(ids)) and not set(SAME) - names, set(SAME) - names
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"{len(out)} people, {k} names in the sabotage list: {sum('role' not in e for e in out)} fighters, "
          f"{sum('role' in e for e in out)} activists, {sum('same_as' in e for e in out)} in another book")


if __name__ == '__main__':
    main()
