# Soldier lists outside znaci.org and the Poreklo library

A survey of 2026-10-13 (the unit structure worker, at the user's request): where else lists of the war's fighters can
be found. It sits beside `ZNACI_ORG_SOLDIER_LIST_CATALOG.md`. Searches covered the open web in Serbo-Croatian,
Slovene and Macedonian, archive.org, dLib.si, sistory.si, marxists.org, exyugenealogy.net and the Museum of Genocide
Victims. Search engines return znaci.org for nearly every query about these lists, so most finds came from opening
sites directly.

## 1. Top find: *Žrtve rata 1941–1945* (the 1964 census, as revised by the Museum of Genocide Victims)

The federal census of the war's dead (1964), published per republic and province, village by village. Each fighter
who fell is marked "poginuo / umro ... u NOBu". It is the only Yugoslavia-wide list of the fallen partisans by name.
The census itself counted 597,323 dead; the museum's revision holds about 660,000 names, about 27% of them partisans.

| Volume | Museum (current address) | Size | Statistical Office of Serbia copy |
|---|---|---|---|
| SR Slovenija | [Slo.pdf](https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Slo.pdf) | 6.8 MB | [G20096Slo.pdf](https://pod2.stat.gov.rs/ObjavljenePublikacije/G2009/pdf/G20096Slo.pdf) |
| SR Hrvatska | [Hrv.pdf](https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Hrv.pdf) | 32.6 MB | [G20096Hrv.pdf](https://pod2.stat.gov.rs/ObjavljenePublikacije/G2009/pdf/G20096Hrv.pdf) |
| SR Bosna i Hercegovina | [BiH.pdf](https://www.muzejgenocida.rs/wp-content/uploads/2024/03/BiH.pdf) | 32.3 MB | [G20096BiH.pdf](https://pod2.stat.gov.rs/ObjavljenePublikacije/G2009/pdf/G20096BiH.pdf) |
| SR Crna Gora | [Crg.pdf](https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Crg.pdf) | 2.9 MB | [G20096Crg.pdf](https://pod2.stat.gov.rs/ObjavljenePublikacije/G2009/pdf/G20096Crg.pdf) |
| SR Makedonija | [Mak.pdf](https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Mak.pdf) | 2.7 MB | [G20096Mak.pdf](https://pod2.stat.gov.rs/ObjavljenePublikacije/G2009/pdf/G20096Mak.pdf) |
| SR Srbija (without the provinces) | [Srb.pdf](https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Srb.pdf) | 16.9 MB | [G20096Srb.pdf](https://pod2.stat.gov.rs/ObjavljenePublikacije/G2009/pdf/G20096Srb.pdf) |
| Kosovo i Metohija | [Kos.pdf](https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Kos.pdf) | 1.6 MB | [G20096Kos.pdf](https://pod2.stat.gov.rs/ObjavljenePublikacije/G2009/pdf/G20096Kos.pdf) |
| Vojvodina | [Voj.pdf](https://www.muzejgenocida.rs/wp-content/uploads/2024/03/Voj.pdf) | 7.0 MB | [G20096Voj.pdf](https://pod2.stat.gov.rs/ObjavljenePublikacije/G2009/pdf/G20096Voj.pdf) |

The museum's old addresses (`/images/ZrtvePub/<X>.pdf`, linked from exyugenealogy.net) are dead. Each volume also
has a contents PDF of its villages (`CrgSadrzaj.pdf`, `MakSadrzaj.pdf`, ...). The museum's report of 1966, the table
after the incomplete revision and a sample census form are linked from
[exyugenealogy.net](https://exyugenealogy.net/podaci-ratnih-zrtava/1941-1948/popis-1964/).

**Layout** (read from Crg.pdf: born-digital, a clean text layer, 246 pages). Headings give the općina and the village
(naselje) of birth. Each entry is one person:

> Marković (Rade) Tomo, rođen 1888. Crnogorac, poginuo 1942. u NOBu, Zec Planina (2936007006)

That is surname, (father) given name, birth year (9999 = unknown), nationality, fate with the year, the
circumstance, the place of death and the census record number. A woman's entry has "rođena" and "poginula". The
circumstances in Montenegro's 16,909 entries:

| Circumstance | Entries |
|---|---|
| u NOBu (fell or died as a partisan) | 7,153 |
| u direktnom teroru | 5,100 |
| prilikom borbi ili bombardovanja | 1,307 |
| u logoru | 830 |
| kod kuće | 799 |
| u zatvoru | 743 |
| nepoznato | 400 |
| u aprilskom ratu 1941 god. | 161 |
| kao zarobljeni pripadnik VKJ | 78 |
| kao zarobljenik prip. NOV i POJ (a captured partisan) | 56 |

**Read (2026-10-13):** the user chose "match and add the rest". `data-extraction/parse_zrtve_rata_1964.py` reads
the eight volumes (cached in `data-extraction/.cache/zrtve_rata_1964/`) into
`data-extraction/zrtve-rata/zrtve-rata-1964-<vol>-entries.json`, one entry a line, IDs 9020–9027 by volume. It reads
fighters only: "u NOBu", "u NORu" and "kao zarobljenik prip. NOV i POJ". Matching, references and unit 122 are the
books session's (03-ADDING NEW BOOKS).

| Volume | Dead read | Fighters | Prefix | Entries file |
|---|---|---|---|---|
| Slovenija | 40,502 | 17,338 | 9020 | 9.3 MB |
| Hrvatska | 206,960 | 60,019 | 9021 | 31.8 MB |
| Bosna i Hercegovina | 209,219 | 37,192 | 9022 | 20.2 MB |
| Crna Gora | 17,047 | 7,256 | 9023 | 3.9 MB |
| Makedonija | 18,460 | 4,813 | 9024 | 2.6 MB |
| Srbija (without the provinces) | 99,625 | 39,957 | 9025 | 22.1 MB |
| Kosovo i Metohija | 8,063 | 2,768 | 9026 | 1.5 MB |
| Vojvodina | 44,811 | 11,276 | 9027 | 6.0 MB |
| **All** | **644,687** | **180,619** | | 96 MB |

Checks:
- 320 random entries were each found on the page their `source_page` names.
- About 250 entries the reader skips are all civilians ("od zaostale bombe", "od zaostale mine").
- A place of death the census cut at about 15 letters stays as printed ("Zrenjani", "Slane bare sutj").

**For the site:**
- Only the fighters go in: "u NOBu" and "kao zarobljenik prip. NOV i POJ". The civilians stay out, as in every
  book so far.
- There is no unit. Each entry is like a village chronicle's: village, father, birth year, year and place of death.
  That's enough for the reference matcher (sure = father plus birth year or village, plus the death year).
- A match confirms a record of the fallen and adds the place and year of death.
- The unmatched fighters would go to unit 122 (Ostali borci). By Montenegro's share that would be tens of
  thousands of records, so the user should decide that first.
- Every page notes that the list is incomplete; the census's own commission put it at 56–59% of the dead.

## 2. Slovenia

- **INZ database of the war's dead** (Inštitut za novejšo zgodovino, on [sistory.si](https://www.sistory.si)):
  about 97,700 dead of the war and after it, more than 28,000 of them partisans, searchable by name, place and date.
  The site answers scripts with 403 Forbidden, so it has to be looked at in the browser. Looked at 2026-12-01 (the
  lead, after Dr. T. Teropšič's mail of 11-29 recommended it): 101,568 people at `sistory.si/ww2/<GUID>`, 25 fields
  each: father, mother and her maiden name, birth date and place, address, old and new municipality, occupation,
  **vojni status** (NOV in POS, NOV in POJ, JA, ... beside every other side) and **voj. enota, čin** (the unit down to
  the company, and the duty), death date and place, burial, cause and perpetrator, then the sources (the unit books
  with their pages, the AS 1847 lists of the fallen) and notes. Example: Jože Abina (E4D233E0-...), "I. SNOUB Toneta
  Tomšiča, I.čet., II.bat., intendan", fell 25. 11. 1944 at Resnik: our 0070000001. Each record says CC BY-SA 4.0, but
  the portal's general terms (temporary, during its renovation) reserve all rights and ask for written consent, so a
  bulk copy needs INZ's consent. The list is loaded by an RPC the network log doesn't show; each record has XML and
  PDF exports. Layers: INZ (101,485), "Spomeniki NOB" (149), "INZ – Testni sloj" (12,157) and ten museums and
  archives. Our letter to INZ of 2026-11-20 (about the ~15,300 Slovene fallen of the census without a unit) has had no
  answer.
- **[partizanstvo.si](https://partizanstvo.si)** ("Partizanstvo na zemljevidu", volunteers under CTK, ZZB's moral
  support): 10,650 Slovene partisan memorials (plus 280 Croatian, 71 namings, 284 others) on a map, data CC 4.0,
  photos CC BY-SA 4.0 with the photographer named (sculptures excepted). A public JSON API: `/api/brief/partisanmemorial/`
  (all points), `/api/full/partisanmemorial/<id>` (name, description, location, **the inscription as carved**,
  type, municipality, cadastral data, entry author) and `/api/get_connected_external_entries/?model_name=partisanmemorial&object_id=<id>`
  (links to sistory records and Geneanet graves). A sample of 40 (2026-12-01): 22 inscriptions carry names, often
  with dates and split into BORCI and TALCI; 6 link to a sistory record; about 2,500 entries are single graves.
  Example: the Orehek memorial (4884) names "LENASSI JOŽEF 16.I.1912-28.IX.1943", our Gradnikova 0064001639.
- **dLib.si:** municipal books with lists of the fallen, for example Alojz Kos's book on Radovljica's monuments, with
  an alphabetical list of the NOV fallen and the victims of fascist violence (its record not found yet: the PDF link
  first given here for it was the Kamnik book's), and *Zbornik žrtev 2. svetovne vojne v občini Kamnik* (2nd ed.
  2004; every victim, both sides; [DOC-QOV8O1ZW](https://www.dlib.si/details/URN:NBN:SI:DOC-QOV8O1ZW), parsed
  2026-12-06: 9193). dLib's search by URL found nothing for "seznam padlih borcev"; it needs a search by hand,
  municipality by municipality.
- **dLib.si, a roster with survivors:** Mirko Fajdiga, *Pohorski partizani 1943* (Knjižnica NOV in POS 29/1, 1985):
  the fighters of the Pohorje units in 1943, 336 names, about 380 by the author's estimate
  ([PDF](https://www.dlib.si/stream/URN:NBN:SI:DOC-PP6NT9BC/1daab6d9-12b2-4dc3-85fc-8070dd724bca/PDF)). Not on znaci.
  Parsed 2026-12-04 as a book across units (9192, `data-extraction/parse_pohorski_partizani.py`).
- **Survivors in general:** outside znaci and Poreklo, the lists that name the war's survivors are the units'
  complete rosters. Online these are the Slovene "Knjižnica NOV in POS" volumes on sistory.si (see §7) and dLib.si,
  and *Banijski partizanski odredi 1941–45* (kupdf). The registers of the living (SUBNOR membership, the veterans'
  benefit records, the Vojni arhiv's personnel files) are in archives, not online. The 1964 census and the INZ
  database name the dead only.

## 3. Montenegro

- ***Spomenica crnogorskim antifašistima 1941–1945***, by municipality, 21 chapters from Andrijevica to Šavnik
  ([znaci 00001/193](https://www.znaci.org/00001/193.htm), `193_2.pdf` to `193_21.pdf`). It is on znaci, but our
  catalog doesn't list it. COBISS.CG also lists municipal volumes in print (Plav, 2012).

## 4. archive.org

- Danilo Damjanović, *Šesta dalmatinska brigada* (Beograd 1969;
  [sesta-dalmatinska-brigada](https://archive.org/details/sesta-dalmatinska-brigada), PDF with text, uploaded
  2025). The same book as unit 103's source on znaci, so nothing new. A search of archive.org's texts found no other
  partisan unit book.

## 5. marxists.org (Macedonian)

- [NOB collection](https://www.marxists.org/makedonski/istorija/makedonija/nob/index.htm): histories of the Kozjački
  and Karadački odredi (1979) and an article on a brigade (1944). These are texts, not lists; there may be names of
  the fallen in them. Low priority.

## 6. znaci chapters our catalog missed (found through exyugenealogy.net)

[exyugenealogy.net's list of partisan rosters](https://exyugenealogy.net/podaci-ratnih-zrtava/1941-1948/spiskovi-boraca-partizana/)
links 76 lists, all on znaci.net (znaci.org's mirror). These are not in `ZNACI_ORG_SOLDIER_LIST_CATALOG.md` and no
parser uses them. Each file was checked to be online (HTTP 200) and is described as exyugenealogy describes it:

| Unit | List | Chapter |
|---|---|---|
| 1. krajiška proleterska (not on the site) | fallen and missing | [00001/226_7](https://znaci.org/00001/226_7.pdf) |
| 13. krajiška (not on the site) | roster, 1943 | [00001/263_7](https://znaci.org/00001/263_7.pdf) |
| 18. srpska (not on the site) | roster | [00001/88_9](https://znaci.org/00001/88_9.pdf) |
| 5. srpska (not on the site) | "pregled boraca" (beside the catalog's fallen, p. 450) | [00001/86_13](https://znaci.org/00001/86_13.pdf) |
| Čačanski odred „Dr Dragiša Mišović“ (not on the site) | fallen | [00001/51_16](https://znaci.org/00001/51_16.pdf) |
| Mostarski bataljon (not on the site) | roster | [00001/182_6](https://znaci.org/00001/182_6.pdf) |
| 15. majevička (unit 49: only the Sutjeska) | roster | [00002/408_3](https://znaci.org/00002/408_3.pdf) |
| 6. istočnobosanska proleterska (unit 42: only the Sutjeska) | fighters not printed in the unit's history | [00001/140_14](https://znaci.org/00001/140_14.pdf) |
| 1. dalmatinska (unit 36) | commanders and a roster, from the monograph | [00001/108_21](https://znaci.org/00001/108_21.pdf) |
| 1st and 2nd squadrons (air force) | personnel | [00001/115_14](https://znaci.org/00001/115_14.pdf) |
| 42. vazduhoplovna divizija | personnel | [00001/238_16](https://znaci.org/00001/238_16.pdf) |

## 7. The team lead's finds (00-TEAM LEAD, the same day)

- **sistory.si** also has the full PDFs of the Slovene "Knjižnica NOV in POS" series (unit monographs with "Seznam
  borcev" and "Padli"), e.g. [publication 34873](https://sistory.si/eng/publication/34873). It sits behind a
  Cloudflare bot check: the user opens it in the browser pane, then it can be read.
- **NUB BiH digital collections** ([collection 190](https://kolekcije.nub.ba/items/browse?collection=190)): a few
  partisan documents (e.g. the formation of the 13. hercegovačka), no lists.
- **Document-sharing sites** (pdfcoffee, kupdf, dokumen.tips): mostly copies of znaci books. One isn't on znaci:
  *Banijski partizanski odredi 1941–45* (kupdf). Better got from a proper library.
- **Veterans' sites:** the 1. dolenjski bataljon book, 2nd edition (borci-trzisce.si); the Baranja monuments booklet
  with names of the fallen (mab.hr).
- **Poreklo, not yet used:** *Žrtve u Sremu 1941–1945*, vol. 1 А–Љ (Arhiv Vojvodine 2021). Srem's dead with
  father, birth year, village and death, fighters among them. It could fill part of the Srem, 16. and 36.
  vojvođanska gap as a book across units, fighters only.
- **Not yet probed:** dizbi.hazu.hr, digitalna.nsk.hr, digitalna.nb.rs and Google Books. Worth a probe for the
  Dalmatian, Istrian and Moslavina brigades.

## 8. Not online, or not lists of fighters

- **Mrakovica (Kozara):** the memorial wall's 9,921 names of fallen partisans, ordered by village. No list online;
  the Kozara national park holds it.
- **Gostivar:** *Загинаа во името на слободата: зборник на загинати борци и жртви на фашистички терор во Гостивар*
  (Sobranie na opština Gostivar 1980, 314 pp., photos and drawings; Macedonian with Albanian and Turkish
  translations; eds A. Ognjanoski, G. Fidanovski, T. Merdžanovski; COBISS.MK-ID 8727562). A visitor's suggestion,
  2026-11-19. Not online (searched the web, archive.org, znaci.org, Google Books, dCOBISS, Library Genesis), but the
  user knows of a scan that can be requested later. Copies: CK "ASNOM" Gostivar (3, lent out), NUB Skopje (reading
  room), UB Štip. Fighters and victims together, so fighters only; the
  1964 census already has ~270 fallen fighters born in the Gostivar area (part 135), and the book's photos would be
  a portrait source.
- **SUBNOR records:** lists of the fallen and the survivors in archives, not online (the Arhiv Čačak's SUBNOR fond;
  the srez committees of Beograd and Zemun on the EHRI portal).
- **Camp and civilian victims** (Jasenovac, Jadovno, CENDO's Holocaust database, the 1944 Serbian commission's
  "Otvorena knjiga"): not fighters, out of scope.
