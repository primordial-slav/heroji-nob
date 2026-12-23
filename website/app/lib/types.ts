// The same soldier's entry in another book of the unit (or another list in the same book): the name and text as
// printed there, and where it is (scripts/apply_corrections.py, action "merge")
export interface SoldierSource {
  soldier_id?: string     // the id the entry had before it was merged
  name?: string
  additional_info: string
  pdf_file?: string
  pdf_page?: number
  pdf_x?: number
  pdf_y?: number
  pdf_x_end?: number
  pdf_y_end?: number
  pdf_x_left?: number
  pdf_rects?: number[][]
  source_url?: string
  source_page?: number    // the book's page, for a source without a scan on the site (the Poreklo library's books)
  unit_file?: string      // set when the entry is another unit's: that unit's data file (the soldier served in both)
  unit_detail?: string    // on another unit's record: his sub-unit there
  rank?: string           // on another unit's record: his duty there
  since?: string          // on another unit's record: when he came to it, where it is printed ("1943-06")
  ref_book?: string       // set when the entry is a book across units' (a hero book, a regional list): its id
}

// A dated step of a soldier's life, read from his entries (scripts/extract_life_events.py): born, joined SKOJ or the
// KPJ, joined the NOB, came to the unit, a duty from a date, sent or transferred, wounded, ill, captured, exchanged,
// discharged, the death
export type LifeEventKind =
  | 'born' | 'skoj' | 'kpj' | 'nob' | 'unit' | 'duty' | 'moved' | 'wounded' | 'ill' | 'captured' | 'exchanged' | 'left'
  | 'death'
  // the war's events he was part of (WarEvent, scripts/make_war_events.py): Igman, Kozara, the Neretva, the Sutjeska,
  // Drvar, Belgrade, the Srem front, Trieste
  | 'igman' | 'kozara' | 'neretva' | 'sutjeska' | 'drvar' | 'beograd' | 'srem' | 'trst'

export interface LifeEvent {
  k: LifeEventKind
  d: string               // when: "1941", "1941-12" or "1941-12-22"
  e?: string              // the end of a period, in the same form
  at?: [number, number]   // where the entry prints it: start and end in its additional_info
  x?: string              // what it is about, as printed: a duty, a place, the unit he joined
  s?: number              // which entry (entriesOf): 0, left out, is the soldier's own
}

export interface Soldier {
  soldier_id: string
  last_name: string
  middle_name: string
  first_name: string
  additional_info: string
  fathers_name: string
  // the mother, where the book names her for an unknown father ("Ajduk (Ruža) Joze"; scripts/standardize_fields.py)
  mothers_name?: string
  full_name: string
  birth_year: string
  unit?: string
  // Structured fields extracted from additional_info (optional - not all records have these)
  birth_place?: string
  ethnicity?: string
  occupation?: string
  rank?: string
  unit_detail?: string    // sub-unit info: battalion, company, platoon, etc.
  death_date?: string
  death_place?: string
  death_type?: string     // e.g. "poginuo", "umro"
  death_after_war?: boolean // a survivor who has died since, with no year ("† po osvoboditvi"): "Umro posle rata"
  party?: string          // membership of SKOJ and the party, with the year each began: "SKOJ 1941, KPJ 1944"
  birth_date?: string     // the day of birth, or the month, where any of his entries prints it: "27.12.1915", "12.1915"
  // what the unit's other books, his records in other units, the census and the column books give otherwise
  // (scripts/record_sources.py): other birth years ("1918", or "05.03.1918" with the day), other deaths with the place
  // that book names (in the record's own spelling where it is the same place), another place in the same year too; a
  // column book may name the place alone, without its date ("ili Ostrog")
  variants?: { born?: string[]; death?: { date?: string; place?: string; family?: boolean }[] } // family: a family's account (Porodična arhiva), the row marked
  // the fields a family's report set (scripts/apply_corrections.py, from the corrections' and the overrides' reasons):
  // the card marks their rows (the user's choice of 2026-11-23)
  family_fields?: string[]
  // PDF source position metadata (optional - may not be available for all records)
  pdf_page?: number       // 1-indexed page number in the source PDF
  pdf_y?: number          // Y of the entry's first line, in PDF points from page top
  pdf_x?: number          // X of the entry's first line, in PDF points from left edge
  // The entry's box on its page (data-extraction/entry_boxes.py), for the viewer's highlight
  pdf_y_end?: number      // bottom of the entry's last line on the page
  pdf_x_end?: number      // right edge of the entry's text
  pdf_x_left?: number     // left edge, only where it isn't pdf_x (e.g. only the first line is indented)
  pdf_rects?: number[][]  // a name in a run-on list that takes two lines: [left, top, right, bottom] of each
  pdf_file?: string       // Which PDF file (e.g., "prva-proleterska-2.pdf")
  // A source without a scan (a list published as a web page, or a book in the Poreklo library): where the entry can be
  // read, and the book's page
  source_url?: string
  source_page?: number
  // The soldier's entries in the unit's other books (or lists); fields above that this entry leaves empty were
  // filled in from them
  other_sources?: SoldierSource[]
  // A man of Borci drugih jedinica whose entries name his unit, now its record: his old id there (old links still find
  // him through it: scripts/prepare-data.ts)
  former_ids?: string[]
  unit_name?: string // a unit a family's report names that isn't on the site: under the name, for "Borci drugih jedinica" (the user, 2026-11-23)
  // Set on the home page for a soldier linked across units: the other units he is listed in
  also_units?: string[]
  // The dated steps of his life, in order, where there are three or more (website/data/life-events/, merged in by
  // the records route)
  life_events?: LifeEvent[]
  // What his unit did that he was part of (website/data/events/, merged in by scripts/prepare-data.ts): the Igman
  // march of 27-28 January 1942 and the battle of the Sutjeska (scripts/make_war_events.py)
  events?: WarEvent[]
}

/**
 * An event of the war a soldier was part of. `sure`: his company was certainly there, or an entry of his names it;
 * else he most likely was (the Prva proleterska's Posavska četa on Igman). Where he stood: a company and battalion
 * (`c`, `b`), or a section (`s`): the brigade's staff, sanitet, sanitetsko odeljenje, surgical team, a battalion's
 * staff or sanitet, the Posavska četa of the 6. bataljon; neither where only an entry of his names the event.
 */
export interface WarEvent {
  /** igman: the Prva proleterska's column on Igman, 27-28 January 1942; sutjeska: the battle, May-June 1943 (every
   *  man Kučan's Borci Sutjeske lists, always sure, no company); neretva: the battle, February-March 1943 (an entry of
   *  his says he was in it: a book's or a family's, always sure); kozara, drvar, beograd, srem, trst: the same */
  e: 'igman' | 'kozara' | 'neretva' | 'sutjeska' | 'drvar' | 'beograd' | 'srem' | 'trst'
  sure: boolean
  b?: number
  c?: number
  s?: 'stab' | 'sanitet' | 'odeljenje' | 'hirurska' | 'bstab' | 'bsanitet' | 'posavska'
  /** sutjeska only: a small child who was with the brigade, the Centralna bolnica or the Vrhovni štab, not a fighter */
  child?: 'brigada' | 'bolnica' | 'stab'
}
