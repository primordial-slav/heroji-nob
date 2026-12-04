import { familyContributions } from '@/app/data/family'

// The home page's portraits (the margins, PortraitRails, and the Galerija door, HomeDoors): the wartime portraits and
// the families' photos. The page is given only these portraits' index entries (lib/homePictures.ts), not the whole
// data/portrait-index.json.

// `same`: the id of the record whose portrait this one repeats (one person in several units' books)
export type PortraitEntry = { f: string; y?: number; h?: string; same?: string }
export type Portraits = Record<string, PortraitEntry>

// The soldiers with a family's photo (data/family.ts), each once: the Galerija shows every one of them, and so do the
// home page's margins, a wartime photo or not (the user, 2026-12-04)
export const FAMILY_PHOTO_IDS: string[] = [...new Set(familyContributions.filter((c) => c.photo).map((c) => c.soldierId))]

// A soldier's family photo, the first his family sent (as his record shows it)
export const familyPhotoOf = (id: string): string | undefined =>
  familyContributions.find((c) => c.soldierId === id && c.photo)?.photo

// A soldier's photo as his record shows it: a family's first (public/porodica/), else a book's (public/portreti/)
export function photoOf(id: string, index: Portraits): { src: string; focus: number } | null {
  const family = familyPhotoOf(id)
  if (family) return { src: `/porodica/${family}`, focus: 30 }
  return index[id] ? { src: `/portreti/${index[id].f}`, focus: index[id].y ?? 30 } : null
}

// Which picture an id shows, so one picture filed under two ids (a man in two units' lists, each record with
// its copy) shows once: a Commons file or a znaci gallery photo is one picture; a book page prints several
// people's photos, so there the file decides
export const ONE_PICTURE = /commons\.wikimedia\.org\/wiki\/File:|znaci\.org\/fotografija\.php\?br=/
export function pictureOf(id: string, index: Portraits): string {
  const family = familyPhotoOf(id)
  if (family) return `porodica/${family}`
  const entry = index[id]
  return entry?.h && ONE_PICTURE.test(entry.h) ? entry.h : `portreti/${entry?.f}`
}
