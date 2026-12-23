'use client'

import { useEffect, useMemo, useRef, useState } from 'react'
import Link from 'next/link'
import type { Soldier } from '@/app/lib/types'
import { units } from '@/app/data/units'
import { fullRecord, loadRows } from '@/app/lib/searchIndex'
import SoldierResults from '@/app/components/SoldierResults'
import SoldierModal from '@/app/components/LazySoldierModal'
import { ArrowLeftIcon } from '@/app/components/Icons'
import { useLocalePath, useT, useUnitText } from '@/app/i18n/LangContext'
import styles from '../mapa.module.css'
import igman from './igman.json'

type GroupKey = 'stab' | '1' | '2' | '5' | '3' | 'posavska' | 'kasnije'
type Group = { key: GroupKey; ids: string[] }
type Fate = 'rat' | 'posle' | 'ziv'
type Filter = 'svi' | 'mars' | 'umrli' | 'rat' | 'ziv'
const DATA = igman as unknown as { groups: Group[]; marks: Record<string, string[]>; fates: Record<string, Fate> }
const UNIT = units.find((u) => u.id === 'prva-proleterska-brigada')

// a filter's test of one man (scripts/make_igman_list.py gives the marks and what became of each)
const FILTERS: { key: Filter; test: (id: string) => boolean }[] = [
  { key: 'svi', test: () => true },
  { key: 'mars', test: (id) => DATA.marks[id]?.includes('igman') ?? false },
  { key: 'umrli', test: (id) => DATA.marks[id]?.includes('foca') ?? false },
  { key: 'rat', test: (id) => DATA.fates[id] === 'rat' },
  { key: 'ziv', test: (id) => DATA.fates[id] !== 'rat' },
]

type State = { status: 'loading' } | { status: 'failed' } | { status: 'ready'; byId: Map<string, Soldier> }

/**
 * The Prva proleterska's men in the column that crossed Igman on the night of 27-28 January 1942, as the brigade's
 * line-up at Rudo and its monograph give them (scripts/make_igman_list.py, igman.json): by battalion, with filters for
 * what the entries say of the march and what became of each.
 */
export default function IgmanList() {
  const t = useT()
  const p = t.igmanPage
  const to = useLocalePath()
  const unitText = useUnitText()
  const [state, setState] = useState<State>({ status: 'loading' })
  const [filter, setFilter] = useState<Filter>('svi')
  const [selected, setSelected] = useState<Soldier | null>(null)
  const opening = useRef<Soldier | null>(null)

  useEffect(() => {
    let live = true
    if (!UNIT) {
      setState({ status: 'failed' })
      return
    }
    loadRows(UNIT, DATA.groups.flatMap((g) => g.ids))
      .then((rows) => live && setState({ status: 'ready', byId: new Map(rows.map((s) => [s.soldier_id, s])) }))
      .catch(() => live && setState({ status: 'failed' }))
    return () => { live = false }
  }, [])

  const all = useMemo(() => DATA.groups.flatMap((g) => g.ids), [])
  const counts = useMemo(() => Object.fromEntries(FILTERS.map((f) => [f.key, all.filter(f.test).length])), [all])

  const openSoldier = async (soldier: Soldier) => {
    opening.current = soldier
    const record = await fullRecord(soldier).catch(() => soldier)
    if (opening.current === soldier) setSelected(record)
  }

  const test = FILTERS.find((f) => f.key === filter)!.test
  const collator = new Intl.Collator('sr-Latn')

  return (
    <>
      {UNIT && (
        <Link href={to(`/units/${UNIT.id}`)} className="back-link"><ArrowLeftIcon size={16} /> {unitText.name(UNIT)}</Link>
      )}
      <header className={styles.listHead}>
        <h1 className="page-title">{p.title}</h1>
        <p className={styles.listContext}>{p.lead}</p>
        <p className={styles.listNote}>{p.how}</p>
      </header>

      <div className="units-years" role="group" aria-label={p.show} style={{ marginBottom: 'var(--space-6)' }}>
        {FILTERS.map((f) => (
          <button key={f.key} type="button" aria-pressed={filter === f.key} onClick={() => setFilter(f.key)}>
            {p.filters[f.key]} <span className="units-year-count">{counts[f.key]}</span>
          </button>
        ))}
      </div>

      {state.status === 'loading' && (
        <ul className="loading-rows" aria-label={t.results.searching}>
          {Array.from({ length: 8 }, (_, i) => <li key={i} />)}
        </ul>
      )}
      {state.status === 'failed' && (
        <div className="empty">
          <h2>{t.unit.loadFailedTitle}</h2>
          <p>{t.unit.loadFailedText}</p>
        </div>
      )}
      {state.status === 'ready' && DATA.groups.map((g) => {
        const members = g.ids.filter(test).map((id) => state.byId.get(id)).filter((s): s is Soldier => !!s)
          .sort((a, b) => collator.compare(a.full_name, b.full_name))
        if (!members.length) return null
        const id = `grupa-${g.key}`
        return (
          <section key={g.key} id={id} style={{ marginBottom: 'var(--space-8)' }}>
            <h2 className={styles.listKicker} style={{ fontSize: 'var(--step-1)', marginBottom: 'var(--space-3)' }}>
              {p.groups[g.key]}
            </h2>
            <SoldierResults results={members} onSelect={openSoldier} scrollTargetId={id} />
          </section>
        )
      })}
      {selected && UNIT && (
        <SoldierModal
          key={selected.soldier_id}
          soldier={selected}
          unitName={selected.unit ?? UNIT.name}
          onOpen={openSoldier}
          onClose={() => setSelected(null)}
        />
      )}
    </>
  )
}
