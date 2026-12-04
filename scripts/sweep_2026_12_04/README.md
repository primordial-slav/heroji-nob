# The sweep of 2026-12-04: how the entries' slips were found

05-ENTRY FIXES ran this sweep over every unit's records on 2026-12-04, through the user's "find more" (eight times), "do the
whole 4. srpska book too" and "write the rules how you find all of these things today". These are its rules, so the next
sweep can run them again on new books. The scripts here are the ones that wrote the corrections, kept as they ran: each
takes the project root and writes nothing without `--write`.

## The rules every method keeps

1. **What counts as a slip.** The scan misread what the book printed: a letter, a caron, a digit for a letter, two words
   run together. The book's own spelling stays: dialect ("pogino" in the 1. dalmatinska and two other books), ijekavica
   and ekavica, Slovene forms ("bolnico", "fronti"), the old names of places, nicknames, abbreviations, and a spelling a
   book prints the same way hundreds of times ("(opština Žepce)" 249 times in the 14. srednjobosanska).
2. **Evidence comes from outside the slip.** The right reading must be common somewhere the slip isn't: in the site's
   other records, in the 1964 census (`data-extraction/zrtve-rata/zrtve-rata-1964-*-entries.json`: its villages and its
   men, with the same name, village, birth year ±1 and death year), in GeoNames (`quality/places/gazetteer.py`), or in the
   same book printed right. A reading only the slip's own book supports is a guess.
3. **One reading only.** A candidate is kept where exactly one reading gives a known word, or the first is at least five
   to ten times as common as the second (each method says which). Two plausible readings: left as printed.
4. **Rare against common.** The slip is rare (a handful of times on the whole site), and the right form common (hundreds
   or thousands of times). A rare form that is itself a word, a place or a name somewhere is no slip.
5. **Read every candidate in context before writing.** Each scanner prints the word, its count, its units and a context.
   Then the writer's `HOLD` list takes out what the context shows is right as printed:
   - real words: "Borac", "Vodenica", "bombama", "upućeni", "Cijelo vrijeme", "Zbornika";
   - other villages with that spelling: "Velino Selo", "Subotinac", "Pakovo Selo", "D. Badanja", "Đakovcu";
   - surnames, names, nicknames and maiden names: "zvani Skale", "Tine Zeleznik", "Veljkom Lukićem", "rođena Janski";
   - endings that belong to another place: "u Mitrovici" is Mitrovica, not Mitrovići, so every "-ici" for "-ići" is held
     unless it was read one by one;
   - and anything garbled past a sure reading ("boracd", "poginuob", "Ju1čh:loven").
6. **Never onto 122 or 131-138, never a reference onto a 900001+ record** (edits on those are fine); a renamed record
   changes `link_name` and `merge_name` where corrections name it.
7. **One batch builds on the ones before.** Every writer reads the texts the pending corrections from 319000 on already
   give (the `pending` map) before it changes a word, so a later batch never undoes an earlier one. Run the writers in the
   order below, after any chain that takes correction ids, with `scripts/safe_write.write_text`.
8. **Ids**: 05's block below 322000 filled on 2026-12-04; the writers' `--hi` takes 340001-344999 (322001 on belongs to 03
   and 08, a worktree reached 334076). Check every worktree's highest id before taking a new block.
9. **A village needs its place.** A census village with the caron is evidence only where it lies in the općina or region the entry names after it (or the old srez that held it); the form without one may be a real village the census misses (Radosin in Babušnica is not Svilajnac's Radošin, Maglenca in the 3. makedonska is not Maglenča near Bjelovar, Brezice by Doboj is not Brežice). The Cyrillic books' text layers are OCR too (they read ж ш ђ as з с ћ), so a page set in Cyrillic proves nothing by itself. Batch A missed this; `cyrillic_revert.py` and `geo_revert.py` undid 68 of its edits (343995-344063).
10. **After the batch:** `apply_corrections.py --apply --brigade <the units touched>` under the watchdog (:3000
   stopped), then `quality/sanity_release.py HEAD` before the lead gets the hash.

## The methods, in the order they ran

| Method | Signal | Scripts | Corrections |
|---|---|---|---|
| Census names | A given name rare on the site, and the 1964 census's entry of the same man (surname, village, birth year ±1, death year) giving a common name two edits away ("Poazka" Poljka) | `census_names.py`, `census_names_write.py` | 319497-319564 |
| Census surnames | The same the other way round: same given name, village, years; the surname one OCR confusion away (Boldinovtć, Podgomik, Petemelj) | `census_surnames.py`, `census_surnames_write.py` | 319565-319583 |
| Signs in names | `scan_chars.py` lists words no name or place can hold: Cyrillic and Latin mixed, a digit inside a word, signs (® » \| ~ ^ { }), "ii"/"jj" in a name, "fl" opening a place | `scan_chars.py` | (the list) |
| "ii" names | Each "ii" tried as l, u, n, ć, lj or i; kept where one reading gives a name the site bears often (given names and fathers 20+, surnames 5+) | `ii_names.py`, `ii_write.py` | 319584-319633 |
| Signs in places | Signs left inside a place (Ž\gaanja, S\rčin), read on the page crops | `signs_write.py` | 319634-319659 |
| One book's own slips | A retyped book's OCR misread its Cyrillic its own way: the 4. srpska's š for li/il/i, gg for i/n, p/n for i, Mnt for Mil. Its letters tried in each word, the reading common outside the book (out ≥ 20) and unique | `scripts/fix_4_srpska_text.py`, `u21_names.py`, `u21_names_write.py` | 319660-320823 |
| The user's reading | Šeiić = Šehić (ШЕИИИ) | `sehic_write.py` | 320824 |
| The reader over all books | `fix_4_srpska_text`'s slot reader run over every unit, its map cleared: a word printed ≤ 3 times that no record bears, one confusion (c/e, n/r, rn/m, p/i) from a word common outside the book | `text_all.py`, `text_all_write.py` | 320825-320942 |
| Slips one book repeats | A slip a single book prints four times or more and no other book prints ("NOVod", "pogknuo", "š. lotoru"), read in context | `bio_words.py`, `only_write.py`, `only_write2.py` | 320943-321437 |
| Ć villages | A retyped book prints Ћ as Н, К, Е, Б, Rg or Gg: Nuprija/Kuprija Ćuprija, Novdin Ćovdin, Bićevac Ćićevac, Busine Ćusine, Nićina Ćićina, Nelije Ćelije, Eatićima Ćatići. Each a census village, the rule bound to its district where the bare form is a word ("Busine, Jajce") | `c_write.py` | 321503-321730 |
| Lost carons | A word that is a census village with one or more carons missing ("Sabac", "Sipovo", "Zabalj", "Cačak", "Sentrupert"): the bare form no census place, the census reading it one way (5+ men, the next reading under a fifth); the word's own carons all the place's. And common words: "roden" rođen (531, most in Druga lička), "clan", "cete", "domacica", each bare form 20 times rarer than the right one | `caron_scan.py`, `lower_scan.py`, `caron_write.py` | 340001-342733 |
| A digit or a sign for a letter | g0dine, k0d, Omolj1ca, Sr5in, ja1\|uara, Cp6iHH (Србин read as Latin), read by hand; the bracketed completions of one unit's entries ("Pa[lanka]") are the book's | `digit_write.py` | 321731-321821 |
| Words run together | A preposition glued to the capital after it (kodLaćarka, uNOB, naSuvoj), a verb or "od" glued to a date (Ranjen20., od23.), and pairs where both halves are common words (boracbolničarka, poginuojula). A stray "i" before a place (iMladenovac) is held: it may be a speck | `glue_scan.py`, `glue_write.py` | 342734-342993 |
| One letter off a common word | A lowercase word ≤ 5 times on the site, one edit (a letter changed, dropped or added) from exactly one word printed 1,500+ times (pogiuo, zemljoradnmik, bolnnci, oktoba) | `common_scan.py`, `common_write.py` | 342994-343392 |
| One letter off a common place | A capitalized word ≤ 5 times, one edit from exactly one word printed 400+ times, and no census place, no GeoNames name in any case, no case ending of the common word (Vlasotipce, Sremska Mitrovipa, Smederevska Palaika, Ćentralnoj, Mosoirskog) | `cap_scan.py`, `cap_write.py` | 343393-343994 |
| The Zidanškova's Ž section | 03's note: the book's Ž names after Zupanič Alojz, every Ž dropped by the text layer; the alphabetical order is the evidence | `zidanskova_z.py` | 321822-321841 |
| The census village where the entry says | 00's check: each caron edit's census općina against the place the entry names after the word; back to the scan's form where the village lies elsewhere and no source decides | `cyrillic_revert.py`, `geo_revert.py` | 343995-344063 |

## Running it again

The scanners print candidates; read them all, extend the writer's `HOLD` (and `TARGET` where the common word the scan
found is the wrong one: "Bctina" is Betina, "Stubotica" Stubica, "Pljevaja" Pljevalja), dry-run the writer, check a
sample of its records, then `--write`. A new book adds new slips of its own kind: run `scan_chars.py` and `bio_words.py`
on it first, and look for its letters the way the 4. srpska's were found (the same wrong letter in many common words).
