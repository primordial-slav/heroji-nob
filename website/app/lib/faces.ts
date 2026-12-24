/** A soldier whose photo a unit's page opens with (lib/unitFaces.ts) */
export interface UnitFace {
  id: string
  /** Surname, then the father's name and his own, as the lists write a name */
  last: string
  rest: string
  /** The photo's address */
  src: string
  /** His duty in the unit, where his entry gives one ("komandant bataljona") */
  duty?: string
}

/** How many of them the page shows at first: a row on a computer, two on a tablet; a phone shows FACES_ON_PHONE */
export const FACES_FIRST = 8
export const FACES_ON_PHONE = 6
