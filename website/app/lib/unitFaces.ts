import { units, type Unit } from '@/app/data/units'
import portraitIndex from '@/app/data/portrait-index.json'
import { decorationsOf } from './records'
import { familyPhotoOf } from './railPhotos'
import type { UnitFace } from './faces'
import type { Soldier } from './types'

// The faces a unit's page opens with (the user, 2026-12-23: "build it for every unit with enough portraits"), worked
// out by scripts/prepare-data.ts: the first of them are in the page itself, the rest in a file of the unit's own
// (facesPath) that loads when they are asked for.

/** Fewer than this and the page goes straight to its list */
const LEAST = 6

const portraits = portraitIndex as Record<string, { f: string; same?: string }>
const isPart = (unit: Unit) => unit.id.startsWith('ostali-borci')

const COMMAND = /komandant|komesar|načelnik/i
const DEPUTY = /zamenik|zamjenik|pomoćnik/i
const WHOLE_UNIT = /brigad|odred|divizij|korpus|štab/i
const OFFICER = /komandant|komesar|načelnik|komandir/i

/** Those who led the unit first, then its national heroes, then its other officers, then everyone else */
function place(soldier: Soldier): number {
  const duty = soldier.rank ?? ''
  if (COMMAND.test(duty) && WHOLE_UNIT.test(duty) && !DEPUTY.test(duty)) return 0
  if (decorationsOf(soldier).heroj) return 1
  return OFFICER.test(duty) ? 2 : 3
}

export function facesOf(unit: Unit, soldiers: Soldier[]): UnitFace[] {
  if (isPart(unit)) return []
  // a man of two records in this unit (one in each of its books) is shown once: his portraits name one person
  // (`same`, the record they are all filed under), the family's photo first
  const shown = new Set<string>()
  const person = (id: string) => portraits[id]?.same ?? id
  soldiers.forEach((s) => familyPhotoOf(s.soldier_id) && shown.add(person(s.soldier_id)))
  const faces: { at: number; face: UnitFace }[] = []
  for (const s of soldiers) {
    const family = familyPhotoOf(s.soldier_id)
    const portrait = portraits[s.soldier_id]
    if (!family && (!portrait || shown.has(person(s.soldier_id)))) continue
    shown.add(person(s.soldier_id))
    const duty = s.rank && s.rank !== 'borac' && s.rank !== 'borkinja' ? s.rank : undefined
    faces.push({
      at: place(s),
      face: {
        id: s.soldier_id,
        last: s.last_name,
        rest: [s.middle_name, s.first_name].filter(Boolean).join(' '),
        src: family ? `/porodica/${family}` : `/portreti/${portrait.f}`,
        ...(duty ? { duty } : {}),
      },
    })
  }
  if (faces.length < LEAST) return []
  // each group in the order of the unit's list
  return faces.sort((a, b) => a.at - b.at).map(({ face }) => face)
}

export const allFaces = (files: Soldier[][]): Map<string, UnitFace[]> =>
  new Map(units.map((unit, u) => [unit.id, facesOf(unit, files[u])] as const).filter(([, faces]) => faces.length))
