# Regional digital libraries: Slovenia, Croatia, Bosnia and Herzegovina, Macedonia

A survey of 2026-12-04, done for the team lead (00): which digital libraries and online collections, like the
Poreklo library, hold WWII books with lists of partisan fighters for these four republics. It continues
`OTHER_SOURCES_CATALOG.md` (2026-10-13 and later), `ZNACI_ORG_SOLDIER_LIST_CATALOG.md` and board tasks 63
(Macedonian sources) and 64 (Poreklo's Obrovac/Stanišić book). Anything those already describe is only named here, with
a pointer.

**Method.** Every site was opened by hand or through its own search. Requests went one at a time, with 2.5–3 s between
them; nothing was crawled. No site was signed in to, and no bot check was passed: three sites stopped at one and were
left for the user (see §6). SIstory was then read in the user's own browser, where its check passed by itself. Only OCR text files were downloaded, each into a folder of its own, to see whether a book
holds a list. Nothing was parsed and the site's data are unchanged. WWII only: the 1990s, WWI and the civilian victims
are out of scope.

**Short answer.** Only Slovenia has an open digital library with WWII lists in any number (dLib.si). Croatia and BiH
have no digitised local NOB books with lists online beyond znaci, Poreklo and a few archive.org uploads, and Macedonia
has none (board 63's finding stands). SIstory, once opened (§1, SI-2), holds only the same few volumes of the Knjižnica
NOV in POS as dLib, not the whole series. Poreklo's Obrovac/Stanišić book, the largest Croatian list online, was read
whole the same day (§2, HR-1). The best unread sources are in print: NUB Skopje's town books, and the Croatian and
Bosnian books HathiTrust found (§5).

## Overview

Ranked within each country by the usable lists found that the site doesn't have yet.

| # | Library | Owner | Access | Text | WWII holdings | New usable lists |
|---|---|---|---|---|---|---|
| SI-1 | [dLib.si](https://www.dlib.si) | NUK (Narodna in univerzitetna knjižnica), Ljubljana | open, no account | PDF + OCR text for most items | hundreds of NOB books, local zborniki and periodicals; part of the Knjižnica NOV in POS series since 2024 | 4 found and parsed 2026-12-04 (Pohorje 1943, Šentjur, Škofja Loka, Gabrovica: 9189-9192), more likely |
| SI-2 | [SIstory.si](https://www.sistory.si) | INZ (Inštitut za novejšo zgodovino) | open in an ordinary browser (Brave); a Cloudflare loop in the app's pane | PDF | 27 NOB books: 6 volumes of the Knjižnica NOV in POS (the same as dLib's, plus Zidanškova), the rest general histories; the INZ war-dead database | none new (1 small lead: Šmartno ob Paki's memorials) |
| SI-3 | [partizanstvo.si](https://partizanstvo.si) | volunteers (CTK) | open, JSON API | inscriptions as text | 10,650 memorials | names on memorials: `OTHER_SOURCES_CATALOG.md` §2 |
| SI-4 | [Kamra.si](https://www.kamra.si) | Slovene public libraries | open | web pages | local heritage pages | none (2 exhibitions) |
| HR-1 | [Poreklo library](https://biblioteka.poreklo.rs) | Poreklo | free account (the user's) | OCR text | — | 1 large book (board 64): read 2026-12-04, ~132 survivors of the 19. divizija and others, for 03 |
| HR-2 | archive.org, the "Vojna biblioteka" uploads | Internet Archive (an uploader's scans) | open | PDF + OCR text | 334 items of Yugoslav war history (Croatian and Bosnian titles alike) | none new among the 8 checked |
| HR-3 | [Hrčak](https://hrcak.srce.hr) | Srce (journals) | a "not a robot" check a person must pass (done in Brave) | PDF; the search reads titles and abstracts only | local history journals | none |
| HR-4 | [DiZbi.HAZU](https://dizbi.hazu.hr) | HAZU | open | catalogue; scans only of the Academy's own editions | 27 records for "narodnooslobodilačka borba", catalogue only | none |
| HR-5 | [Digitalna zbirka NSK](https://digitalna.nsk.hr) | NSK, Zagreb | open | scans | 0 for "partizan"; 68 for "1941-1945", mostly maps | none |
| BA-1 | archive.org, the Bosnian uploads | Internet Archive (an uploader's scans) | open | PDF + OCR text | 915 items | none new |
| BA-2 | [kolekcije.nub.ba](https://kolekcije.nub.ba) | NUB BiH, Sarajevo | open | scans | ~1,400 items, mostly prewar periodicals | none |
| BA-3 | [spomenicinob.info](https://spomenicinob.info) | private | open | web tables | monuments by municipality | none (no names) |
| MK-1 | archive.org, the Trajkovski uploads | Internet Archive | open | PDF + OCR text | 127 items | none beyond board 73's book |
| MK-2 | [marxists.org, Macedonian NOB](https://www.marxists.org/makedonski/istorija/makedonija/nob/index.htm) | marxists.org | open | HTML | INI source volumes, articles | none (`OTHER_SOURCES_CATALOG.md` §5) |
| — | [HathiTrust](https://babel.hathitrust.org) | HathiTrust (US libraries) | open in Brave; search-only for these books | full-text search, page numbers only | large | none online; 12 printed books not on the site carry "spisak/popis poginulih boraca", and Skopje 1969 is there (§5) |
| — | Google Books | Google | API rate limit (429) | full-text search | large | not opened |

## 1. Slovenia

### SI-1. dLib.si (Digitalna knjižnica Slovenije)

- **Owner:** NUK, with the regional libraries, museums and the INZ as contributors ("Izvor" on each record).
- **Access:** open, no account. Each record has a PDF and, for most items, a plain OCR text file
  (`/stream/URN:NBN:SI:DOC-…/<guid>/TEXT`). Rights vary by record: the INZ's uploads of the Knjižnica NOV in POS are
  CC BY-NC-ND 4.0; the local zborniki mostly name no licence.
- **Size:** 5,066 books (theses included) and 206,139 periodical issues in all. The INZ's own book uploads under the
  keyword "NOB" are 10.
- **Search:** the metadata search (`query='keywords=X'`) misses most local books; the full-text search
  (`query='fts="phrase"'`, one phrase, no AND) finds them. Filters: `&ftype=knjige`, `&flocation=<source>`,
  `&flanguage=slv`. Searching municipality by municipality is what works.

**Books with lists** (✚ = not on the site and not in an earlier catalogue):

| Book | Author / editor, year, place | List | Size | Record |
|---|---|---|---|---|
| ✚ *Šentjur skozi borbo v svobodo* | ed. Marjan Žagar, 1956, Šentjur (from the Osrednja knjižnica Celje) | "Za svobodo so dali svoja življenja": the fallen of the Šentjur area, numbered, with birth date and place, occupation, and where and in which unit each fell | 84 pp.; ~129 entries, nearly all partisans ("padel" 66×, "partizan" 88×), some civilians | [DOC-DGPTPYGN](https://www.dlib.si/details/URN:NBN:SI:DOC-DGPTPYGN); parsed 2026-12-04: 9189 |
| ✚ Franc Vidmar, "Nosilci »Partizanskega znaka 1941« v škofjeloški občini" | *Loški razgledi* 21, 1974, Škofja Loka | the living Spomenica 1941 holders born in or living in the municipality: a short biography each (birth date and village, when and where they joined: Cankarjev bataljon, Loška četa…, wartime duties) | ~20 people; text 19 kB | [DOC-KUBC4DEE](https://www.dlib.si/details/URN:NBN:SI:DOC-KUBC4DEE); parsed 2026-12-04: 9190 |
| ✚ *Ko so v Gabrovici zorele češnje* | 2023 | "Seznam žrtev iz Gabrovice" (p. 108), with "Padli borci in aktivisti v NOB" | 122 pp.; a short list | [DOC-SFFO3BY5](https://www.dlib.si/details/URN:NBN:SI:DOC-SFFO3BY5); parsed 2026-12-04: 9191 |
| Mirko Fajdiga, *Pohorski partizani 1943* | Knjižnica NOV in POS 29/1, Obzorja / Partizanska knjiga 1985 | "Seznam borcev pohorskih enot od 5. aprila 1943 do 8. januarja 1944" (book p. 442), survivors included | 499 pp.; 336 names | [DOC-PP6NT9BC](https://www.dlib.si/details/URN:NBN:SI:DOC-PP6NT9BC); parsed 2026-12-04: 9192 |
| ✚ *Zbornik žrtev 2. svetovne vojne v občini Kamnik* | ed. Milan Šuštar, Občina Kamnik, 2nd ed. 2004 | every victim by parish and village, both sides; fighters marked | 174 pp.; 1,135 dead, 386 of them partisans and the movement's | [DOC-QOV8O1ZW](https://www.dlib.si/details/URN:NBN:SI:DOC-QOV8O1ZW); parsed 2026-12-06: 9193 |
| Tone Teropšič, *Kozjanski odred II* | 1993 | "Seznam borcev in bork" | 3,495 people | [DOC-0SQ5PCQ4](https://www.dlib.si/details/URN:NBN:SI:DOC-0SQ5PCQ4); already unit 164 |
| Mirko Fajdiga, *Bračičeva brigada* | 1994, two volumes | the fallen and the survivors | 2,223 | [DOC-HHBEM106](https://www.dlib.si/details/URN:NBN:SI:DOC-HHBEM106); already on the site |
| *Spominska obeležja pripovedujejo* | the Pomurje veterans' associations, 2022–2025 | memorials with their inscriptions (names of the fallen on some) | 7 volumes | DOC-97XW6GD2, DOC-WUKSIKCH, DOC-1YPUP8VD, DOC-67WXIWBX, DOC-9H3N981D, DOC-ONA9FWJX, DOC-QO24W8Z6 |
| "Kratka kronika VII. SNOUB Franceta Prešerna" | *Loški razgledi* 1958 | not checked: a unit chronicle, maybe with the fallen | article | [DOC-X2I0L9E2](https://www.dlib.si/details/URN:NBN:SI:DOC-X2I0L9E2) |
| Kikelj, Polič, *Pomniki NOB v občini Grosuplje* | 1987 | memorials and their names | 304 pp.; **no OCR** (the text file is 875 characters) | [DOC-85GKF834](https://www.dlib.si/details/URN:NBN:SI:DOC-85GKF834) |
| "Seznam žrtev fašističnega nasilja v Loški občini" | *Loški razgledi* 1969 | civilian categories (expellees, internees) for the 1964 reparations claim | out of scope | [DOC-KW12ZRRN](https://www.dlib.si/details/URN:NBN:SI:DOC-KW12ZRRN) |

**Opened, no list:** *Litijski zbornik NOB* (1969, DOC-PH3JFEAH), *Gorenjska v borbi za svobodo* (1960), *Tih spomin
vsem žrtvam boja* (2016), *Uporni svet pod Snežnikom* (1966), *Za svobodo padli umetniki* (1945), *Ormož skozi
stoletja*, the Vransko and Ljutomer books.

**Leads not yet followed:**
- Vidmar's article promises a sequel in the next volume of *Loški razgledi* (1975) with the Spomenica 1941 holders
  who were no longer living. Worth a full-text search of the 1975 and 1976 volumes.
- The local papers on dLib (*Glas*, *Gorenjski glas*, *Naša komuna*, *Naša skupnost*, *Loški razgledi*, *Svobodna
  beseda*): 3,270 full-text hits for "nosilci partizanske spomenice". Anniversary lists and obituaries of Spomenica
  holders: a scattered vein, useful one man at a time, not as a book.

**What it would add:** the Šentjur list gives exact birth dates and the unit in which each man fell, which the 1964
census lacks (most of them should be in part 9020 already); the Škofja Loka list marks ~20 survivors as Spomenica 1941
holders and names their first units (the Škofjeloški odred is on the site); *Pohorski partizani 1943* is a roster with
survivors for units the site doesn't have.

### SI-2. SIstory.si

- **Owner:** INZ. **Access:** Cloudflare guards every page. In the user's own browser (Brave) the check passes by
  itself; in the app's browser pane it loops even after the user ticks it, and scripts get 403. Read 2026-12-04 in
  Brave, through the Claude extension, one page at a time.
- **Holdings:** the site does **not** have the whole Knjižnica NOV in POS series, as earlier notes supposed. Its books
  with the keyword "NOB" are 27; the series' volumes among them are six, all PDFs under CC BY-NC-ND 4.0:
  - Fajdiga, *Pohorski partizani 1943* (29/1, Obzorja 1985): also on dLib, parsed from there (9192; §1 above).
  - Teropšič, *Kozjanski odred* I and II (29/3, Obzorja 1993; publications 26855, 26856): unit 164.
  - Fajdiga, *Bračičeva brigada* 2/1 and 2/2 (17/2, Obzorja 1994; publications 34872,
    [34873](https://www.sistory.si/publication/34873)): on the site.
  - Fajdiga, *Zidanškova brigada* (15, Partizanska knjiga 1975): on the site.

  The rest are general histories (Mikuž's *Pregled zgodovine NOB v Sloveniji*, *Pregled razvoja NOB u Sloveniji* I,
  Ferenc's *Dies irae* and *Fašisti brez krinke*, *Slovenski odpor*, *OF v Ljubljani*) and *Pohod 30. divizije NOV in
  POJ v Beneško Slovenijo* (Partizanska knjiga 1984; not checked for a list). Obzorja's publisher page (publication
  4885) lists the same five Obzorja volumes. The keyword "partizanski odredi" finds only *Kozjanski odred* among the
  books, and "partizanske brigade" only Zidanškova and Bračičeva.
- **One small lead:** Pina Špegel, "Spominska obeležja NOB v občini Šmartno ob Paki", in *Šmartno ob Paki: 770.
  obletnica…* (Muzej Velenje 2026, CC BY-NC-SA 4.0; publication 221617): the municipality's NOB memorials, probably
  with the names on them. Not opened.
- The INZ database of 101,568 war dead with unit and duty is described in `OTHER_SOURCES_CATALOG.md` §2 (a bulk copy
  needs the INZ's consent).
- **What it adds:** nothing that dLib and znaci don't already give. The Slovene unit monographs that have no scan on
  znaci, dLib or SIstory are in print only.

### SI-3. partizanstvo.si and SI-4. Kamra.si

partizanstvo.si is described in `OTHER_SOURCES_CATALOG.md` §2 (inscriptions as text through a public API) and was not
probed again. Kamra.si (the public libraries' local heritage portal) gave two exhibitions and no lists.

## 2. Croatia

### HR-1. Poreklo library: the Obrovac/Stanišić book (board 64)

Not a new library, but still the largest Croatian list known online: *Borci 19. severnodalmatinske udarne divizije i
učesnici NOR-a sa područja SO Obrovac nastanjeni u Stanišiću* (1982, 447 scan pages, document 433a0cb0…/00009191).
**Read 2026-12-04** (the user was signed in; one request every 2.5 s, no errors): the whole OCR is in
`E:\Projects\poreklo-crawl\text\00009191-stanisic-19-sdud.json`, its page index in that folder's README. Parsed by
03 the same day: 9188, `data-extraction/parse_stanisic_19_sdud.py` ("The Stanišić book" in
docs/claude/books-across-units.md).

The veterans' association of Stanišić (a Bačka village settled from the Obrovac area after the war) made it in
1982–1984 for its 19. divizija section. About 132 people, each with a numbered SUBNOR questionnaire and most with a
typed first-person biography; survivors, alive in 1982:
- nos. 1–69: the 19. divizija's 5., 6., 7. and 14. brigada and its staff units, with the memorial board's captions
  (birth date, date joined, battalion, brigade, duty) and tables with fathers' names;
- nos. 70–91: people of the Obrovac municipality in the rear and the komande mesta;
- nos. 93–96: Spomenica 1941 holders of the Sinjska krajina; nos. 97–120: the 2. dalmatinska proleterska's fighters;
  nos. 121–132: the women of the Sinjska krajina in the NOB.

What it adds: survivors for unit 79 (19. Sjevernodalmatinska divizija, which has only its fallen and commanders) and
for unit 7 (2. dalmatinska), with birth dates, the date each joined and the duties. Fighters only; the rear's
activists as `role: 'activist'`.

### HR-2. archive.org: the "Vojna biblioteka" uploads

- An uploader with 334 items of Yugoslav war history (the series "Vojna biblioteka – Iz ratne prošlosti naših naroda"
  and others), PDF with OCR text, uploaded 2023–2025.
- **Checked, no list of names:**
  - Ignjatije Perić, *Petnaesta kordunaška NOU brigada* (Beograd 1969;
    [petnaesta-kordunaska-nou-brigada](https://archive.org/details/petnaesta-kordunaska-nou-brigada)): Prilog 1 is a
    table of the commanders and a "pregled partijaca", no roster.
  - *Lika u NOB 1941*, zbornik radova (1963;
    [lika-u-nob-1941-zbornik-radova](https://archive.org/details/lika-u-nob-1941-zbornik-radova)).
  - *Partizanski odredi naroda Dalmacije 1941–1942* (1960;
    [partizanski-odredi-naroda-dalmacije-1941-1942](https://archive.org/details/partizanski-odredi-naroda-dalmacije-1941-1942)).
  - *Jeka planina – U Bosanskoj krajini 1942–1943* (1969;
    [jeka-planina-u-bosanskoj-krajini-1942-1943](https://archive.org/details/jeka-planina-u-bosanskoj-krajini-1942-1943)).
  - *Drvar u ustanku četrdeset prve* (1963;
    [drvar-u-ustanku-cetrdeset-prve](https://archive.org/details/drvar-u-ustanku-cetrdeset-prve)).
  - *Ustanak i borbe na Kozari 1941–1942* (1957;
    [ustanak-i-borbe-na-kozari-1941-1942](https://archive.org/details/ustanak-i-borbe-na-kozari-1941-1942)).
  - *Srem u NOB* (1963; [srem-u-nob](https://archive.org/details/srem-u-nob)): a table of the numbers of fighters,
    fallen and victims by place, no names.
- **Already on the site:** Danilo Damjanović, *Šesta dalmatinska brigada* (1969), unit 103's source
  (`OTHER_SOURCES_CATALOG.md` §4); Đuro Ćurin, *Mosorski partizanski odred*
  ([794_20250609](https://archive.org/details/794_20250609)).
- **Not checked:** *Neka iskustva iz borbi u Hrvatskom primorju i Gorskom kotaru* (1955; no OCR text), *Sutjeska* 1–6
  ([sutjeska-knjiga-1](https://archive.org/details/sutjeska-knjiga-1) …), and the Serbian titles (*Prvi šumadijski
  odred*, *Partizanski odredi istočne Srbije*), which are outside this survey.
- The zborniki of memoirs, it turns out, carry no lists; only the unit monographs do, and those found here are on
  the site or on znaci already.

### HR-3. Hrčak (Croatian journals)

A "confirm you're not a robot" page (HTTP 418) asks a person to move the mouse and press "Continue to Hrčak"; the user
passed it in Brave on 2026-12-04 and the search was read there. Hrčak searches titles, abstracts and keywords, not the
articles' text, so lists inside articles stay hidden:
- "poginulih boraca": 2 articles: Samobor's rituals for the fallen (1992, the 1990s war) and the SUBNOR municipal
  committee of Labin (*Časopis za suvremenu povijest* 53/1, 2021; a history of the veterans' organisation).
- "palih boraca": none. "popis poginulih": 4, all out of scope (a 1990s brigade, Stari Grad's WWI dead, Catholic
  victims' testimonies).
- "žrtve rata" 1941: 3 articles about the 1964 census (Sobolevski 1993 and the replies), which the site already uses.

No WWII fighter lists. A web search earlier showed scattered items (a 1946 "Pali, umrli i nestali drugovi", a paper on
Malo Nabrđe's victims), found only through outside search engines.

### HR-4. DiZbi.HAZU

HAZU's catalogue and digital collection. A search for "narodnooslobodilačka borba" gives 27 records, all catalogue
entries of books in HAZU's libraries (Gizdić's *Dalmacija 1941* and *1943*, the 1976 ZAVNOH symposium, Banja Luka's
1981 zbornik sjećanja, Strčić's bibliography of Istria and the Kvarner). Scans exist only for the Academy's own
editions. Useful as a catalogue, not as a source.

### HR-5. Digitalna zbirka NSK

"partizan" gives 0 results; "1941-1945" gives 68 records, mostly maps. Nothing for the site.

### Not online

- **SUBNOR fonds** in the state archives (e.g. Državni arhiv u Bjelovaru, the Daruvar fond HR-DABJ-277, inventory
  44–45, on the [EHRI portal](https://portal.ehri-project.eu)): lists of the fallen and of members, not digitised.
- **Herzegovina municipal "popis žrtava"** (Ljubuški, Tomislavgrad, Široki Brijeg, Čitluk): the other side's dead,
  out of scope.

## 3. Bosnia and Herzegovina

### BA-1. archive.org: the Bosnian uploads

- An uploader with 915 items (local history, periodicals, WWII memoirs).
- **Checked:**
  - Todor Vujasinović, *Ozrenski partizanski odred* (Sarajevo 1979;
    [vujasinovic-todor-ozrenski-partizanski-odred-sarajevo-1979](https://archive.org/details/vujasinovic-todor-ozrenski-partizanski-odred-sarajevo-1979)):
    no list in its text.
  - "Doboj – Spiskovi poginulih boraca, civila, narodnih heroja i spomenika revolucije u dobojskom kraju": an extract
    of *Od ustanka do pobjede* III, already on the site.
  - Duško Tomić, *Putevima smrti kozarske djece* (1990;
    [tomic-dusko-putevima-srmti-kozarske-djece-1990](https://archive.org/details/tomic-dusko-putevima-srmti-kozarske-djece-1990)):
    civilians, out of scope.
  - *Pred vratima Sarajeva* (memoirs of the Visoko-Fojnica NOP; Google's scan, mislabelled
    [aguerraeodireit00pachgoog](https://archive.org/details/aguerraeodireit00pachgoog), 104 pp.): no list.

### BA-2. kolekcije.nub.ba

NUB BiH's collections (~1,400 items): mostly prewar periodicals; *Narodni heroji* III (biographies only); collection
190's few partisan documents (`OTHER_SOURCES_CATALOG.md` §7). No lists.

### BA-3. spomenicinob.info, and the rest

spomenicinob.info lists monuments by municipality (kind, year, burials), with no names. No digital book library of NUB
RS (Banja Luka) could be found, and the Historijski arhiv Sarajevo and the Arhiv BiH show no digitised NOB lists
online; their SUBNOR-type fonds would be in the reading rooms.

## 4. Macedonia

Board 63 (`research/macedonian-sources.md` in the ops repo) stands: the town books and brigade histories with lists are
in print, NUB "Sv. Kliment Ohridski" sells copies, and dlib.mk and makedonskadrzava.com hold nothing. This survey added:

- **archive.org, the Trajkovski uploads** (127 items): besides the 1986 book already parsed (board 73), no other list;
  Ivanoski's *Makedonija vo borbata protiv fašizmot* (1995) is a general history. archive.org's Macedonian items with
  the subject НОБ are all Trajkovski's.
- **marxists.org:** INI source volumes and articles, no lists (`OTHER_SOURCES_CATALOG.md` §5).
- **Gostivar** (*Загинаа во името на слободата*, 1980): not online; the user knows of a scan
  (`OTHER_SOURCES_CATALOG.md` §8).

The 1964 census's Macedonian volume (part 9024, 4,813 fighters) remains the only list of Macedonian fighters online.

## 5. Cross-cutting

- **HathiTrust** ([full-text search](https://babel.hathitrust.org/cgi/ls)), read 2026-12-04 in Brave (the app's
  pane stops at Cloudflare). Nearly all Yugoslav books there are "Limited (search-only)": no reading, but a search
  inside a book gives the pages where a word stands, so it can tell whether a man is in a book and which pages to ask
  a library for. Three phrase searches:
  - "spisak poginulih boraca": 99 volumes. "popis poginulih boraca": 15. Most are the *Zbornik dokumenata* volumes,
    bibliographies and journals; the books, with what the site has:

    | Book | Year | Country | On the site? |
    |---|---|---|---|
    | *Ratna hronika Bugojna 1941–1945* | 1969 | BiH | no |
    | *Laktaši u narodnooslobodilačkoj borbi i revoluciji 1941–1945* | 1981 | BiH | no |
    | *Ljubinje i Popovo polje 1941–1945* | 1969 | BiH | yes (Poreklo) |
    | Jovan Kljajić, *Sedma krajiška brigada* | 1990 | BiH | yes (unit 48) |
    | *Revolucionarni omladinski pokret u Bosni i Hercegovini* | 1984 | BiH | no (a youth-movement history) |
    | Rade Bulat, *Svjedočanstva iz Petrove gore* | 1980, 1981 | Croatia | no |
    | *Slavonija se budi* | 1970 | Croatia | no |
    | *Borbeni put 43. istarske divizije* | 1969 | Croatia | no |
    | *Trinaesta primorsko-goranska udarna divizija* | 1968 | Croatia | no |
    | *Hrvatsko Zagorje u narodnooslobodilačkoj borbi* | 1959 | Croatia | no (the 1981 *Hrvatsko zagorje u revoluciji* is) |
    | *Dubrovnik u narodnooslobodilačkoj borbi i socijalističkoj revoluciji* | 1985 | Croatia | no |
    | *Povijest i tradicije otoka Zlarina* | 1982 | Croatia | no |
    | Nikola Božić, *Batinska bitka* | 1978 | Vojvodina/Croatia | yes (unit 111) |
    | *Ratni dnevnik II proleterske dalmatinske brigade* | 1967 | Croatia | the unit is (2. dalmatinska) |
    | Damjanović, *Šesta dalmatinska brigada* | 1969 | Croatia | yes (unit 103) |

    A hit means the phrase stands somewhere in the book, not that a list follows it: each needs a look at its pages
    in print. None of the "no" rows is in the znaci catalogue.
  - "загинати борци" (Macedonian): bibliographies and INI periodicals, and one book of the fallen: ***Bea, zaginaa,
    ostanaa. Spomen kniga na zaginatite borci vo NOV i žrtvite na fašizmot — Skopje*** (1969, materials by Boro
    Kralevski; [catalogue record 000595376](https://catalog.hathitrust.org/Record/000595376)), the Skopje book of board
    63. Search-only, so names can be checked one at a time and the list's pages found before NUB is asked for copies.
- **Google Books:** the API answered 429 (rate limit) on the first request; not retried.
- **spomenikdatabase.org:** a library of monument catalogues and guides, no names.

## 6. Blocked: for the user to open

The app's browser pane can't get past Cloudflare: its check loops even after the user ticks it. The user's own browser
(Brave, with the Claude extension) passed SIstory's check by itself, so the other sites behind Cloudflare are best
tried there.

| Site | What stopped it | What to look at once it's open |
|---|---|---|
| sistory.si | Cloudflare | **done** 2026-12-04 in Brave (§1, SI-2): nothing new |
| hrcak.srce.hr | "not a robot" page, HTTP 418: a person must move the mouse and press "Continue" | **done** 2026-12-04, the user passed it in Brave (§2, HR-3): nothing |
| babel.hathitrust.org | Cloudflare | **done** 2026-12-04 in Brave (§5) |
| biblioteka.poreklo.rs | needs the user's sign-in | **done** 2026-12-04: the Stanišić book read whole (§2, HR-1) |

## 7. Recommendation: the next sources

1. **dLib.si's Slovene local lists.** *Pohorski partizani 1943* (336 fighters, survivors included: a book across
   units or a roster of the Pohorje units, which the site lacks); *Šentjur skozi borbo v svobodo* (~129 fallen with
   exact birth dates and the unit each fell in: references for the census's 9020 entries); Vidmar's Škofja Loka
   Spomenica 1941 holders (~20, with their first units, many of them in the Škofjeloški odred) and its 1975 sequel.
   Open, with a text layer, no sign-in: the cheapest next step. Approved by the user 2026-12-04 and parsed by 03 the
   same day with Gabrovica (9189-9192; "The dLib books" in docs/claude/books-across-units.md).
2. **Poreklo's Obrovac/Stanišić book (board 64):** the only large Croatian list found online, ~132 survivors (the 19.
   divizija's brigades, the 2. dalmatinska, Spomenica 1941 holders, women). Read whole 2026-12-04 and parsed by 03 the
   same day (9188; §2, HR-1).
3. **Macedonia, in print:** NUB Skopje's paid copies (board 63) and the Gostivar scan the user knows of. Nothing
   Macedonian is online beyond the census and Trajkovski. HathiTrust's search inside the Skopje 1969 book (§5) can find
   the list's pages first, so the letter asks for exactly those. The user approved asking NUB for a price on
   2026-12-04 (board 63; the lead routes the draft to 13).
4. **Croatia and BiH, in print:** the HathiTrust hits not on the site (§5): Bugojno 1969, Laktaši 1981, Petrova gora,
   *Slavonija se budi*, the 43. istarska and 13. primorsko-goranska divizija, Hrvatsko Zagorje 1959, Dubrovnik 1985,
   Zlarin. Each needs its pages looked at in a library (NSK Zagreb, NUB BiH) or a scan bought. Hrčak (searched) has no
   lists. The digital libraries of Zagreb, Sarajevo and Banja Luka have no digitised NOB books
   with lists.

SIstory, the second recommendation of the first version of this file, was read in Brave the same day and holds
nothing that dLib and znaci don't (§1, SI-2).
