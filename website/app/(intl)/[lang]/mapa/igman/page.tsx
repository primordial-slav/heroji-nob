import IgmanPage, { igmanMetadata } from '../../../../views/IgmanPage'
import type { Lang } from '../../../../i18n/config'

export async function generateMetadata({ params }: { params: Promise<{ lang: string }> }) {
  return igmanMetadata((await params).lang as Lang)
}

export default IgmanPage
