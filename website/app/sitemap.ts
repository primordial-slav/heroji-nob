import type { MetadataRoute } from 'next'
import { units } from './data/units'
import { SITE_URL } from './i18n/metadata'
import { generatedPages } from './lib/generated'
import { recordPath } from './lib/records'

// /sitemap.xml, written while the site is built: the pages, the units and the cards search engines may show
// (lib/searchEngines.ts). A page's own head names its other languages.
export default function sitemap(): MetadataRoute.Sitemap {
  const paths = [
    '/', '/jedinice', '/galerija', '/izvori', '/mapa/igman',
    ...units.map((unit) => `/units/${unit.id}`),
    ...(generatedPages()?.forSearchEngines ?? []).map((id) => recordPath(id, 'sr')),
  ]
  return paths.map((path) => ({ url: new URL(path, SITE_URL).href }))
}
