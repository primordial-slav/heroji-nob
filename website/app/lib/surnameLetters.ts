import type { Soldier } from './types'
import { unitLands } from '@/app/data/unitKinds'

// The letters a unit's page offers its names by (views/UnitPageClient.tsx). "Lj", "Nj" and "Dž" are letters of their
// own, as in the books' order, but not in a Slovene list, where Ljubič stands under L.

const TWO = /^(lj|nj|dž)/i

/** Slovene lists: the units that came from Slovenia alone, and the census's Slovene part */
export function slovene(unitId: string): boolean {
  const lands = unitLands(unitId)
  return unitId === 'ostali-borci-slovenija' || (lands.length === 1 && lands[0] === 'slovenija')
}

/** "Lj" for Ljubojević, "" for a name whose first letter the book doesn't give ("… Janja", "(...)kolić", none) */
export function letterOf(surname: string | undefined, inSlovene = false): string {
  const name = (surname ?? '').trim()
  const first = !inSlovene && TWO.test(name) ? name.slice(0, 2) : name.slice(0, 1)
  return /^\p{L}/u.test(first) ? first.charAt(0).toUpperCase() + first.slice(1).toLowerCase() : ''
}

const collator = new Intl.Collator('hr')

/** A, B, C, Č, Ć, D, Dž, Đ … Ž: the order the books list names in */
export const compareNames = (a: string, b: string) => collator.compare(a, b)

/** The letters a unit's surnames start with, in order */
export function lettersOf(soldiers: Soldier[], unitId: string): string[] {
  const inSlovene = slovene(unitId)
  return [...new Set(soldiers.map((s) => letterOf(s.last_name, inSlovene)))].filter(Boolean).sort(compareNames)
}

/** A letter as a page address gives it, or "" for anything else */
export const readLetter = (text: string | null): string => (text && /^\p{Lu}\p{Ll}?$/u.test(text) ? text : '')
