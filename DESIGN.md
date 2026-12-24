---
name: Knjiga boraca
description: Spiskovi boraca partizanskih jedinica, pretraživi po imenu, sa stranom iz knjige uz svaki zapis.
colors:
  partisan-red: "#9a2226"
  partisan-red-deep: "#7b1a1d"
  red-ink: "#8e1f20"
  on-red: "#ffffff"
  on-red-muted: "#f3d9d6"
  ground: "#f0eeea"
  surface: "#fbfaf8"
  surface-sunk: "#e4e1db"
  ink: "#1c1a18"
  ink-muted: "#58534d"
  rule: "#d8d4cd"
  rule-strong: "#b6b0a8"
  highlight: "#fff0a8"
  highlight-edge: "#c79a00"
  dark-ground: "#1f1e1c"
  dark-surface: "#292826"
  dark-ink: "#ebe8e3"
  dark-ink-muted: "#a8a29a"
  dark-partisan-red: "#7a1c1f"
  dark-red-ink: "#eb8a80"
typography:
  name:
    fontFamily: "PT Serif, Georgia, Times New Roman, serif"
    fontSize: "1.0625rem"
    fontWeight: 700
    lineHeight: 1.3
  heading:
    fontFamily: "PT Serif, Georgia, Times New Roman, serif"
    fontSize: "1.5rem"
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  page-title:
    fontFamily: "PT Serif, Georgia, Times New Roman, serif"
    fontSize: "1.875rem"
    fontWeight: 400
    lineHeight: 1.2
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Golos Text, Segoe UI, Roboto, Arial, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.55
  small:
    fontFamily: "Golos Text, Segoe UI, Roboto, Arial, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 400
    lineHeight: 1.45
rounded:
  control: "2px"
  none: "0"
spacing:
  "1": "4px"
  "2": "8px"
  "3": "12px"
  "4": "16px"
  "5": "24px"
  "6": "32px"
  "7": "40px"
  "8": "56px"
components:
  button-primary:
    backgroundColor: "{colors.partisan-red}"
    textColor: "{colors.on-red}"
    rounded: "{rounded.control}"
    height: "36px"
    padding: "0 12px"
  button-primary-hover:
    backgroundColor: "{colors.partisan-red-deep}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    height: "36px"
    padding: "0 12px"
  search-input:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    rounded: "{rounded.control}"
    height: "44px"
    padding: "0 16px 0 40px"
  unit-card:
    backgroundColor: "{colors.surface}"
    rounded: "{rounded.none}"
    padding: "12px 16px 16px"
  masthead:
    backgroundColor: "{colors.partisan-red}"
    textColor: "{colors.on-red}"
---

# Design System: Knjiga boraca

## Overview

**Creative North Star: "Red cloth and brigade photographs"**

Knjiga boraca is where a family member types a remembered name and finds one person in the printed rosters of Partisan units. The design keeps that job in front: a solid Partisan red band holds the search, the brigades' own black-and-white photographs carry the feeling, and every record ends with the scanned line from the book. Everything else stays quiet: neutral ground, ink text, 1px rules, square corners, small restrained type.

The photographs are the only emotional material. They are real, black and white, and shown large: behind the red band on the home page (multiplied into the red), as the whole top of each unit card, full width on a unit page, and as a strip above a person's record. On wide screens the soldiers' own wartime portraits drift slowly up the margins beside the home page column, and the margins of the home band hold the Partisans' own wartime posters, very faint, tilted and overlapping like a pasted wall. There is no decoration beyond them.

**Key Characteristics:**
- A solid red band (header, and on the home page the search) with one brigade photograph multiplied into it. The band's red ends in a stitched hem 5px deep: a row of satin stitches with lozenges hanging from it, a large and a small one by turns, in the portrait frames' counted-thread stitch (`public/ornament/rub.svg` from `scripts/make_band_edge.py`; on the home page cut from the band itself, photograph and all, elsewhere the header's red going on below it; the user's choice of 2026-11-08 among the mockups of `/predlog/rub`, after trims beside the line and larger edges were turned down). It is the band's own edge, not a border.
- Black-and-white brigade photographs, large, never thumbnails.
- Names in PT Serif, surname first and bold, as the books print them; everything else in Golos Text.
- Neutral ground, ink text, hairline rules, square corners, no shadows except the record popup.
- Small, calm type scale; nothing shouts.

## Colors

A restrained palette: warm neutrals do almost all the work, one Partisan red owns the band and the primary action, and a highlighter yellow exists only on the scanned page.

### Primary
- **Partisan red** (partisan-red): the header band, the home search band, primary buttons, the 3px rule under a record's photo strip. In dark mode it deepens (dark-partisan-red) so the band does not glare.
- **Red ink** (red-ink): links, soldier counts on unit cards, hover state of names. Lighter in dark mode (dark-red-ink) to hold contrast.

### Neutral
- **Ground** (ground): the page background, a warm light grey, never cream.
- **Surface** (surface): unit cards, the search field, the record popup's scan viewer frame.
- **Sunk surface** (surface-sunk): image placeholders, hover fills on small controls.
- **Ink / Muted ink** (ink, ink-muted): text; muted for bios, descriptions and labels.
- **Rules** (rule, rule-strong): 1px dividers between results, around the scan viewer, under the results count.

### Tertiary
- **Highlighter** (highlight, highlight-edge): only the box that marks a soldier's entry on the scanned page, with a 2px darker bottom edge.

### Named Rules
**The One Red Rule.** Red is for the band, the primary action and links. It never fills cards, never tints text blocks, and never appears as a decorative border.

**The Photograph Carries the Feeling Rule.** Emotion comes from the real brigade photographs, shown in black and white. Do not add colour washes, textures, stars or symbols to supply feeling instead.

## Typography

**Name Font:** PT Serif (with Georgia, Times New Roman)
**UI Font:** Golos Text (with Segoe UI, Roboto, Arial)

Both are self-hosted through next/font with Latin, Latin Extended and Cyrillic subsets, so č ć đ š ž and Cyrillic names render in the real faces.

### Hierarchy
- **Page title** (400, 1.875rem, PT Serif): unit page and Izvori titles; the home band's heading ("Pretraga boraca") uses the heading size.
- **Heading** (400, 1.5rem, PT Serif): section heads such as "Jedinice", the record name in the popup (1.25rem there).
- **Name** (700 surname + 400 given names, 1.0625rem, PT Serif): result rows and unit card names. The surname is always bold and first.
- **Body** (400, 0.9375rem / 15px, Golos Text, line-height 1.55): bios, descriptions, UI text.
- **Small** (400, 0.8125rem / 13px, Golos Text): labels, counts, captions, the photo credit.

### Named Rules
**The Surname First Rule.** Names are written as the books print them: surname (bold), then father's name and given name (regular). Never reorder to "First Last" in lists.

**The Quiet Scale Rule.** The largest text on any page is 1.875rem, with one exception: the year markers over the units on the home page (PT Serif regular, up to 4rem). Headings are regular weight; bold is reserved for surnames and counts.

## Layout

One centred column (max 72rem) with a 24px side gutter (16px on phones). Content that runs full width (the home band photograph, the unit page photograph) aligns its text with the column edge.

- **Home:** red band with a short heading, the search field (max 34rem), which says what to type ("Prezime, ime ili mesto"), and under it a quiet line with the total ("110.430 imena"), no example searches; under it "Na današnji dan" (its heading names the day: "Poginuli, umrli ili nestali dana 28. oktobra", no note beside it), then the photo cards grouped by the year the unit was formed, oldest first. Each year is a large PT Serif number, right-aligned, sitting on a thin red rule with a small oak sprig in its middle (three English oak leaves and two acorns, 44 by 14 px, `public/ornament/hrast.svg` from `scripts/make_rule_sprig.py`, a mask in `--section-rule`: the red in the light theme, a soft white (#cbc5bc, not the ink's full white) in the dark; the same rule under "Šta je novo" and "Istražite"; the user's choice of 2026-10-28), with that year's cards below (three per row on desktop, min 20rem per card; one per row on phones). Formation dates live in `website/app/data/formation.ts`. Units without a date follow under "Ostale jedinice"; last comes "Bez jedinice": the Borci drugih jedinica card (Ostali borci, code 122, until 2026-10-28), and beside it one panel for the 1964 census ("Popis žrtava rata 1964", a sentence, then each region with its count on a rule, two columns where the panel spans two of the grid's three; the total at its foot, level with the card's count). The census's parts are never cards of their own: they would be eight cards of the same scanned page. When the visitor searches, results replace all of this in place.
- **Results:** one row per person, 1px rule between rows: name, a bio line (up to 2 lines), unit name in muted small text. Pagination below.
- **Unit page:** full-width photograph (about 11–21rem tall), then back link, unit name and description, then the unit search. Under it (the user, 2026-12-23), until something is searched for: the unit's own people, one row of eight 3:4 black-and-white prints with the name and the duty (two lines at most) under each, those who led the unit first ("Prikaži sve (37)" opens the rest in place; four to a row under 50rem, three on a phone); "Odakle je spisak", the books its list comes from as small rows, each a link to its card on Izvori; and the letters its surnames start with, "Svi" first, the chosen one white on red, over the list. A unit with fewer than six photos has no row of faces. A search takes the place of all three, as on the home page.
- **Record popup:** 52rem wide for every record, with a life line or without; unit photo strip, name, unit, three fact lines, the life line beside the page on a computer, the entry and the scanned page (under "Reference"), then Saborci and Zemljaci folded at the end.
- **Izvori:** the books as a grid of cards, as many as fit (min 12.5rem; four on a desktop): the cover or first page at 3:4 with a hairline rule, the title (PT Serif bold), the author in muted small text, the description in small text, its first four lines where it is longer, the rest opening under "Ceo opis" (a chevron that turns), and at the card's foot "Otvori PDF" with an icon-only download beside it (or "Otvori spisak" for a web page). A book whose scan is not on the site has no buttons and names no other library. A record's link to its book (/izvori#<id>) shows that card with its whole description on the surface colour. On phones a book is a row, its cover 4.5rem wide beside the text. (2026-10-27, the user: a grid, since the books are many.)
- **Footer:** on every page, quiet and small under a 1px rule: the site's name on the left (no description: the band and the page say what the site is), "Kontakt" with the site's address (the forms' `NEXT_PUBLIC_REPORT_EMAIL`) and a line saying a record's corrections can be sent from the record itself on the right. It names no source or library: those are on Izvori alone, which the menu links. One column on phones; hidden when the memorial card is printed. No navigation, logos or counts.
- **Spacing:** a 4px-based scale (4, 8, 12, 16, 24, 32, 40, 56px); more space above a group than inside it.
- **Breakpoint:** 640px. Below it the nav drops to its own row, cards stack, the popup fills the screen.

## Elevation & Depth

Flat. Structure comes from the red band, photographs and 1px rules, not shadows.

### Shadow Vocabulary
- **Popup lift** (0 24px 48px -12px rgba(0,0,0,0.45)): only the record popup, over a dark overlay.
- **Search field** (0 1px 2px rgba(0,0,0,0.18)): a hairline lift so the white field sits on the photograph in the band.

### Named Rules
**The Flat Page Rule.** Cards, rows and panels have no shadow and never lift on hover. Hover changes colour or border, never position.

## Shapes

Square. Cards and photographs have no radius. Inputs and buttons have a barely-there 2px radius so they read as controls. No pills, no rounded cards.

## Components

### Buttons
- **Primary** (partisan-red, white text, 2px radius, 36px tall): "Otvori PDF", "Pošalji prijavu". Hover darkens to partisan-red-deep.
- **Secondary** (transparent, ink text, 1px rule-strong border): "Preuzmi", "Otkaži". Hover darkens the border to ink.
- Icons are line icons from the site's own set (1.75 stroke, 24px grid), never unicode glyphs or emoji.

### Cards / Containers
- **Unit card:** the photograph is the card: a 4:3 black-and-white photo (slightly enlarged so scan edges stay out of frame, a gentle 1.04→1.06 zoom on hover), then name, description and the soldier count in red ink on the surface colour. No border, no shadow, no radius. A book-page image that stands in for a missing photograph is shown whole (contained), not cropped, and not greyscaled. On the Jedinice page a line in small muted text comes between the description and the count: what the unit belonged to, with the years ("U sastavu: 37. sandžačka divizija (1944), 1. proleterska divizija (1944–1945)"; a division's corps), from `data/unitFormations.ts`. A division that is on the site is a red-ink link there; the card's name is the link to the unit, stretched over the whole card.

- **Na današnji dan:** the name, then a small line candle (14px, muted ink) before the year and place of death, and the age in bold: "23 godine", or "22/23 godine" when only the birth year is known. No crosses or other religious marks.
- **Portraits in the margins (home):** where the screen is at least 84rem wide, each margin beside the column holds a window the height of the screen in which wartime portraits drift slowly upward (about 10px a second, the two sides at different speeds), fading out at the top and bottom. Each is a small 3:4 black-and-white print (at most 6.5rem wide) at 60% opacity with the name under it in small PT Serif. Pointing at a face brings it to full strength and stops the drift, and a click opens the record. The order is new on every visit. With reduced motion the faces stand still. Only wartime photographs, never ones taken after the war. Each print sits in an embroidered frame at 80% (full on hover), sewn as counted-thread satin work like the record dialog's cloth (since 2026-10-28): a grid of cells round the print, each cell one short horizontal stitch, about 1.5px here and the cloth's 1.1px in the record dialog. The frame comes from where the soldier was born: each part of a land has three or four of its own needlework, all its peoples' and none named (Lika's cap and aprons in red and black, Pag's lace, Konavle's silk with its green, Slavonia's and Montenegro's gold work, Zmijanje's one blue thread, the stećci's vine, rope and rosette, Sarajevo's towels with tulips and carnations, the Sjenica-Pešter and Pirot kilims, the kolo's linked rings, Idrija's lace and the Gorenjska carnation, Vojvodina's šling, the xhubleta); a minority's or a foreigner's record has its own nationality's (the pomegranate for Jews, Čičmany, modrotisk, Assisi work, Matyó roses, the oya lace and the Ottoman garden of tulips and carnations for Turks, basket weave and the plait for Roma; no Roma flag's wheel); a soldier whose birthplace we don't know wears one of the neutral frames (lozenges, the running stitch, the wolf's teeth). No symbol of a nation, faith or cause: no lily, crescent, eagle, cap emblems or pleter. A frame has one thread or two, each in its ink (the red, Zmijanje's deep blue, gold, Konavle's green, the text's dark), so it follows the theme; where it has two, the second works in the border too. Every edge carries a band, no edge is a bare line, and nothing reads as a cross, an X, a star or a hook: the stitched frames turned crosses into stepped lozenges, stars into stepped octagons, hooks into battlements and the turtles into kilim medallions. It never crosses the print. The frames are written by `scripts/make_vez_stitch.py` (the stitches and the eleven frames charted one by one in `scripts/vez_stitch_charts.py`; `make_vez_frames.py` holds the sets and each frame's parts, and runs it). The soldier wears the same frame in his record, round the print or the grey stand-in, and on his Spomen-kartica, where the frame sits on a white mount in the light theme's inks whatever the page's theme, and prints.

### Inputs / Fields
- **Search field:** white surface, 44px tall, 2px radius, search icon inside on the left, placeholder "Prezime, ime ili mesto". Inside the red band it has no border; on the unit page it has a 1px rule-strong border. Focus: 2px ink border.
- **Filters:** "Filteri" at the end of the search field (with a small red count when any are set) opens a row of small labelled fields under it: birth year with ±, place, unit (home only), fate, and "Samo cele reči". Fields are 2.25rem tall, 2px radius; in the band, white with no border.

### Navigation
- Site name in PT Serif bold, links "Jedinice", "Fotografije boraca" and "Izvori" in white on the band with a 2px white underline for the current page, the language menu, and a three-way light/dark/system toggle (segmented, white on red). On phones the links take a row of their own and the toggle moves to the footer, under the site name.
- **Language menu:** a globe with the page language's code (SH, СХ, SL, MK, EN) and a small chevron, framed like the theme toggle and set just before it. It opens a list under it on the surface colour, each language named in its own language, the current one in bold with a 2px red inset on its left. On phones it sits beside the site name. There is no language bar above the header.

- **Searching on a phone:** the band shrinks to the field alone, so the first results show without scrolling; the links and the hint come back when the search is cleared.
- **A soldier in a list** is a plain link to his record's own address (long press, new tab); a plain click opens the record in place, and Back closes it.

### Record popup
- **A man of several units** has one row "Jedinice", a line for each unit: "Prva proleterska, 6. bataljon · komandant brigade", the record open here first; never a block of rows for each unit (the user's choice of 2026-11-04).
- **On trial at /predlog/zapis (20):** under the facts and the life line, the printed entry cut from the scan, one to a book, in the middle with an arrow on each side (on a phone, on each side under it), or swiped. The window is as tall as the entry, at most 160 px, and the print the same scale from book to book; a longer entry fades at its foot and opens whole over the record ("Ceo zapis", or a click on it). While one is being cut, lines of print come up under a thin red scanner's line going back and forth; for a visitor who asks for reduced motion the lines only fade in and out. The source page folds under "Cela strana izvora", like "Saborci i zemljaci".
- A unit's name in the "Jedinice" row opens the unit in a new tab, so the record stays open. No count links beside the birthplace or the sub-unit (the user's choice of 2026-11-04); "Saborci" and "Zemljaci" at the foot hold them.

- A strip of the unit's photograph (about 6.5rem tall, black and white) with a 3px red rule under it, then the person. The scan viewer opens at the zoom where the whole highlighted entry fits the width (140% minimum on phones), scrolled to the entry, with page and zoom controls.
- **Reference:** a record printed in several books shows its own entry (from its unit's book) with the book and page above it; the other books fold under it, closed, as "Još 6 zapisa u drugim knjigama" with their titles in two muted lines. Open, each entry gives its book, page, the name as printed there and the text, and "Prikaži stranu u knjizi" where the book is scanned here. A book whose scan is not on the site is named with its page, never linked; the site never says which library holds it (the user, 2026-10-27).
- **The viewer's book:** the top line of the scan viewer's frame names the book and page shown ("Prva proleterska brigada — tom 3, str. 214"), the list's name in the page's language. With more than one scanned book it is a menu (the name in bold and a small chevron, a native select lying unseen over it) that switches the page to another book; no row of buttons above the viewer.
- At its foot, a bar held at the window's edge names the previous and next entries of the unit's list ("Prethodni" / "Sledeći", the name in PT Serif); the arrow keys do the same.
- **Three fact lines** in place of a table of every field: born (date, place), in the unit (sub-unit, duty), the death (date, place), as a label/value list on hairline rules. Each ends in a small red-ink link to the people it shares with others, with their count: "još 8 iz tog mesta", "1.581 borac", "istog dana još 1"; the link opens the fold at the end on that group and flashes its row. Fields the entry already prints (father, ethnicity, occupation) are read in the entry.
- **Životni put** (the life line): the dated steps of the soldier's life read from his entries (`life_events`), one per row: the year in PT Serif on the left (a repeated year muted), its day or month under it in small muted text, a 1px rule-strong line with a small square mark per step, and the step on the right (500 weight, a muted detail under it). The death ends the line with the line candle in place of the mark; birth and death name only the year and the word, the places being in the facts. A step is a button: it shows the entry it was read from on its book's page, and flashes the entry's box. Shown from three steps on. On a computer (56rem and wider) the line is a 15rem column beside the facts and the page, held in view while the page scrolls; on phones it comes between the facts and the page.
- **Folds** at the end: Saborci and Zemljaci, each a row with its name in PT Serif and what is in it in muted small text ("4. bataljon, 1.581 · istog dana 2", "Užička Požega, 9"), a chevron that turns when it opens; the tree inside as before. A fold with nothing in it is left out.
- **A flash** is the only motion: what a fact or a step points at (the entry's box on the page, a group's row) lights up in the highlighter yellow and fades over about a second.

## Do's and Don'ts

### Do:
- **Do** show real brigade photographs large and in black and white.
- **Do** write names surname first, surname bold, in PT Serif.
- **Do** keep every record one click from its scanned line in the book.
- **Do** use Serbo-Croatian typography: „…“ quotes, dates like 29. 12. 1924, dot thousands (9.814).
- **Do** keep both themes working; the dark theme is a warm charcoal (not near-black) with a deepened red.

### Don't:
- **Don't** add statistics blocks, totals tiles or charts.
- **Don't** order units any other way than by formation date, oldest first.
- **Don't** add stars, glow, fake paper or scanline textures, or other wartime costume.
- **Don't** add eyebrow labels above headings, coloured side borders on cards, gradient text, or hover lift.
- **Don't** set text larger than 1.875rem (except the home page year markers) or make headings bold.
