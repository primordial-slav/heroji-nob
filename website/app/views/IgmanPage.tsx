import { messagesFor } from '@/app/i18n'
import { pageMetadata } from '@/app/i18n/metadata'
import type { Lang } from '@/app/i18n/config'
import IgmanList from '@/app/(sr)/mapa/igman/IgmanList'

export function igmanMetadata(lang: Lang) {
  const t = messagesFor(lang).igmanPage
  return pageMetadata(lang, '/mapa/igman', { title: t.title, description: t.description })
}

// The Prva proleterska's men on the Igman march, /mapa/igman, in every language: linked from the brigade's page since
// 2026-12-23 (the user), after two months of being checked
export default function IgmanPage() {
  return (
    <div className="container page-content">
      <IgmanList />
    </div>
  )
}
