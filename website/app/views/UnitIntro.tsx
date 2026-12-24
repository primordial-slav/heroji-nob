'use client'

import { useState } from 'react'
import Link from 'next/link'
import type { Unit } from '@/app/data/units'
import type { Soldier } from '@/app/lib/types'
import { FACES_FIRST, FACES_ON_PHONE, type UnitFace } from '@/app/lib/faces'
import { facesPath } from '@/app/lib/dataFiles'
import RecordLink from '@/app/components/RecordLink'
import { useLocalePath, useT } from '@/app/i18n/LangContext'
import s from './UnitIntro.module.css'

/** A book or a web page the unit's list comes from (data/sources.ts), as its page names it */
export interface UnitBook {
  id: string
  title: string
  author: string
  thumbnail: string
}

// What a unit's page shows between its search and its list (the user, 2026-12-23): the unit's own men and women first,
// a row of photos, all of them on a click, then the books its list comes from, each a link to its card on Izvori.
// While the visitor searches, the results take their place.
export default function UnitIntro({ unit, faces, books, onOpen }: {
  unit: Unit
  faces?: { total: number; first: UnitFace[] }
  books: UnitBook[]
  onOpen: (soldier: Soldier) => void
}) {
  const t = useT().unit
  const to = useLocalePath()
  const [all, setAll] = useState<UnitFace[] | null>(null)
  const [open, setOpen] = useState(false)

  const showAll = async () => {
    if (!all) {
      try {
        const response = await fetch(facesPath(unit.id))
        if (!response.ok) return
        setAll(await response.json())
      } catch {
        return // the row stays as it is, and so does the button
      }
    }
    setOpen(true)
  }

  return (
    <>
      {faces && (
        <section className={s.part} aria-labelledby="unit-faces">
          <h2 id="unit-faces" className={s.title}>{t.faces}</h2>
          <ul className={open ? s.faces : `${s.faces} ${s.row}`}>
            {(open && all ? all : faces.first).map((face) => (
              <li key={face.id}>
                <RecordLink
                  // the dialog gets his full record; until then, his name (openSoldier)
                  soldier={{ soldier_id: face.id, last_name: face.last, first_name: face.rest, full_name: `${face.last} ${face.rest}`, unit: unit.name } as Soldier}
                  onOpen={onOpen}
                  className={s.face}
                >
                  <img src={face.src} alt="" loading="lazy" />
                  <span className={s.name}><b>{face.last}</b> {face.rest}</span>
                  {face.duty && <span className={s.duty}>{face.duty}</span>}
                </RecordLink>
              </li>
            ))}
          </ul>
          {faces.total > FACES_ON_PHONE && (
            <button
              type="button"
              className={faces.total > FACES_FIRST ? `link-button ${s.more}` : `link-button ${s.more} ${s.phoneOnly}`}
              aria-expanded={open}
              onClick={open ? () => setOpen(false) : showAll}
            >
              {open ? t.fewerFaces : t.allFaces(faces.total)}
            </button>
          )}
        </section>
      )}

      {books.length > 0 && (
        <section className={s.part} aria-labelledby="unit-books">
          <h2 id="unit-books" className={s.title}>{t.books}</h2>
          <ul className={s.books}>
            {books.map((book) => (
              <li key={book.id}>
                <img src={book.thumbnail} alt="" loading="lazy" />
                <div>
                  <Link href={`${to('/izvori')}#${book.id}`} className={s.book}>{book.title}</Link>
                  <p className={s.author}>{book.author}</p>
                </div>
              </li>
            ))}
          </ul>
        </section>
      )}
    </>
  )
}

/** The unit's surnames by letter, over its list; `null` lists everyone, in the order of the books */
export function UnitLetters({ letters, chosen, onChoose }: { letters: string[]; chosen: string; onChoose: (letter: string) => void }) {
  const t = useT().unit
  if (letters.length < 2) return null
  return (
    <nav className={s.letters} aria-label={t.letters}>
      {['', ...letters].map((letter) => (
        <button
          key={letter || 'all'}
          type="button"
          className={letter === chosen ? s.chosen : undefined}
          aria-current={letter === chosen ? 'true' : undefined}
          onClick={() => onChoose(letter)}
        >
          {letter || t.everyone}
        </button>
      ))}
    </nav>
  )
}
