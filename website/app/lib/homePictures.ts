import index from '@/app/data/portrait-index.json'
import { sources } from '@/app/data/sources'
import { WARTIME_PORTRAITS } from '@/app/data/wartimePortraits'
import { FAMILY_PHOTO_IDS, ONE_PICTURE, photoOf, type PortraitEntry, type Portraits } from './railPhotos'

// Server only: what the home page shows of the portraits and books, worked out when the page is built, so that its
// script doesn't carry the portraits' index and the list of books

// The faces of the home page's margins: the wartime portraits (data/wartimePortraits.ts), then the soldiers with a
// family's photo who are not among them, a wartime photo or not (the user, 2026-12-04). Also the soldiers whose
// records the page loads for the margins (scripts/prepare-data.ts, writePortraitPeople)
export const RAIL_IDS: string[] = [...new Set([...WARTIME_PORTRAITS, ...FAMILY_PHOTO_IDS])]

// How many people the Galerija shows: one per person with a book's portrait, and the family photos' people
export function galleryPeople(all: Portraits): Set<string> {
  const people = new Set(Object.keys(all).filter((id) => !all[id].same))
  for (const id of FAMILY_PHOTO_IDS) people.add(all[id]?.same ?? id)
  return people
}

export interface HomePictures {
  /** The margins' faces that have a photo, in RAIL_IDS's order */
  faces: string[]
  /** Their index entries */
  portraits: Portraits
  /** How many portraits the Galerija shows (one per person) */
  photoCount: number
  /** The books with a picture of their cover, for the Izvori door */
  books: { id: string; thumbnail: string }[]
  bookCount: number
}

export function homePictures(): HomePictures {
  const all = index as Portraits
  const portraits: Portraits = {}
  for (const id of RAIL_IDS) {
    if (!all[id]) continue
    const { f, y, h, same }: PortraitEntry = all[id]
    // the source's address only where it tells one picture (pictureOf)
    portraits[id] = { f, ...(y != null && { y }), ...(h && ONE_PICTURE.test(h) && { h }), ...(same && { same }) }
  }
  return {
    faces: RAIL_IDS.filter((id) => photoOf(id, portraits)),
    portraits,
    photoCount: galleryPeople(all).size,
    books: sources.filter((s) => s.thumbnail).map(({ id, thumbnail }) => ({ id, thumbnail })),
    bookCount: sources.length,
  }
}
