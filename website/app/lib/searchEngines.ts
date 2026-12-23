import { familyContributions } from '@/app/data/family'
import portraitIndex from '@/app/data/portrait-index.json'
import type { Soldier } from './types'

// Which soldiers' cards search engines may show: those with a portrait or with something a family or a visitor sent
// (the user, 2026-12-23). The other half a million stay out, since each would be loaded again and again. Every crawler
// is kept off them by app/robots.ts, which names the cards it lets in, and lib/recordAnswer.ts says the same in each
// card's header. Only the Serbo-Croatian address of a card: the other languages show the same names and entries.

// `same`: the portrait repeats another record's (one man in two units' books), so only that record is let in
const LET_IN = new Set([
  ...familyContributions.map((c) => c.soldierId),
  ...Object.entries(portraitIndex as Record<string, { same?: string }>).filter(([, p]) => !p.same).map(([id]) => id),
])

/** A portrait or a note is filed under his record's id or under one merged into it or referred to by it, not under his
 *  linked record in another unit, which has a card of its own */
export function forSearchEngines(soldier: Soldier): boolean {
  return LET_IN.has(soldier.soldier_id)
    || (soldier.other_sources ?? []).some((o) => !o.unit_file && !!o.soldier_id && LET_IN.has(o.soldier_id))
}
