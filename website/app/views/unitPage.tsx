import type { Metadata } from 'next'
import Link from 'next/link'
import { units } from '@/app/data/units'
import { sources } from '@/app/data/sources'
import UnitPageClient from './UnitPageClient'
import { ArrowLeftIcon } from '@/app/components/Icons'
import { messagesFor } from '@/app/i18n'
import { pageMetadata } from '@/app/i18n/metadata'
import { unitDescription, unitName } from '@/app/i18n/units'
import { localePath, type Lang } from '@/app/i18n/config'
import { FIRST_PAGE, recordsPath } from '@/app/lib/searchIndex'
import { generatedFile, generatedPages } from '@/app/lib/generated'
import { readUnitFile } from '@/app/lib/unitFiles'
import type { Soldier } from '@/app/lib/types'

// A unit's page, /units/<id>, in every language. Only the units below exist: any other id is a 404
// (each route sets dynamicParams = false), not a page rendered (and stored) on request.

export function unitParams() {
  return units.map((unit) => ({ id: unit.id }))
}

// The unit's name and description become the tab title and the text of a shared link
export function unitMetadata(lang: Lang, id: string): Metadata {
  const unit = units.find((u) => u.id === id)
  if (!unit) return { title: messagesFor(lang).site.name }
  return pageMetadata(lang, `/units/${unit.id}`, { title: unitName(unit, lang), description: unitDescription(unit, lang) })
}

export default function UnitPage({ lang, id }: { lang: Lang; id: string }) {
  const unit = units.find((u) => u.id === id)

  if (!unit) {
    const t = messagesFor(lang).unit
    return (
      <div className="container page-content">
        <h1 className="page-title">{t.notFound}</h1>
        <Link href={localePath(lang, '/')} className="back-link"><ArrowLeftIcon size={16} /> {t.backHome}</Link>
      </div>
    )
  }

  // The first page of the list is in the page itself, so it shows before the list has loaded: from the unit's first
  // slice of records (scripts/prepare-data.ts), or its data file where that has not been written
  const first = generatedFile<Soldier[]>(recordsPath(unit.id, 0))
  const pages = generatedPages()
  const total = pages?.counts[unit.id]
  const faces = pages?.faces[unit.id]
  const letters = pages?.letters[unit.id] ?? []
  const books = sources.filter((book) => book.brigadeName === unit.name)
    .map(({ id, title, author, thumbnail }) => ({ id, title, author, thumbnail }))
  if (first && total !== undefined) {
    const firstPage = first.slice(0, FIRST_PAGE).map(({ life_events: _, ...record }) => record)
    return <UnitPageClient unit={unit} firstPage={firstPage} total={total} faces={faces} letters={letters} books={books} />
  }
  const soldiers = readUnitFile(unit.dataFile)
  return <UnitPageClient unit={unit} firstPage={soldiers.slice(0, FIRST_PAGE)} total={soldiers.length} faces={faces} letters={letters} books={books} />
}
