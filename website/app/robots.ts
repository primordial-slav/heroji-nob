import type { MetadataRoute } from 'next'
import { LANGS, localePath } from './i18n/config'
import { SITE_URL } from './i18n/metadata'
import { generatedPages } from './lib/generated'
import { recordPath } from './lib/records'

// /robots.txt, written while the site is built. A shared link's preview may read any card; other crawlers only the cards
// lib/searchEngines.ts lets in, each named here (the longest rule wins, so these win over "Disallow: /borac"), and no
// crawler the search. Google reads the first 500 KB of the file; these are about 90.
const PREVIEWS = [
  'facebookexternalhit', 'Twitterbot', 'LinkedInBot', 'Slackbot', 'Slackbot-LinkExpanding', 'Discordbot', 'TelegramBot',
  'WhatsApp', 'Viber',
]

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      { userAgent: PREVIEWS, disallow: '/api/' },
      {
        userAgent: '*',
        allow: (generatedPages()?.forSearchEngines ?? []).map((id) => recordPath(id, 'sr')),
        disallow: ['/api/', ...LANGS.map((lang) => localePath(lang, '/borac'))],
      },
    ],
    sitemap: new URL('/sitemap.xml', SITE_URL).href,
  }
}
