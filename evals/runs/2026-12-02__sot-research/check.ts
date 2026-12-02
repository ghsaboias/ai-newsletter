// Checks a research file's primary_source entries with the platform's own validation.
// Usage: bun check.ts <research.json> <hf-path>
import { readFileSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import {
  PrimarySourceInputArraySchema,
  findUnsupportedFigures,
} from '/Users/guilherme/daily-journal-platform/lib/validation/primary-source'

const [file, hf] = process.argv.slice(2)
const research = JSON.parse(readFileSync(file, 'utf8'))

function artifactText(url: string): string | null {
  try {
    return execFileSync(hf, [url, '--text'], { encoding: 'utf8', timeout: 180_000, maxBuffer: 64 * 1024 * 1024, stdio: ['ignore', 'pipe', 'ignore'] })
  } catch {
    return null
  }
}

for (const story of research.stories) {
  const facts = story.key_facts ?? []
  const ps = story.primary_source ?? []
  console.log(`\n## ${story.id}\n   ${story.headline}`)
  console.log(`   sources: ${story.sources.length} · key_facts: ${facts.length}`)
  if (!ps.length) {
    console.log(`   primary_source: none — note: ${story.primary_source_note ?? '(no note)'}`)
    continue
  }
  const parsed = PrimarySourceInputArraySchema.safeParse(ps)
  console.log(`   schema: ${parsed.success ? 'ok' : 'FAIL ' + parsed.error.issues.map((i) => `${i.path.join('.')}: ${i.message}`).join('; ')}`)
  for (const p of ps) {
    const listed = story.sources.some((s: { url: string }) => s.url === p.url)
    const fromDoc = facts.filter((f: { source_url: string }) => f.source_url === p.url).length
    const text = artifactText(p.url)
    const unsupported = text ? findUnsupportedFigures(p.summary ?? '', text) : null
    console.log(`   - [${p.type}] ${p.publisher} · ${p.published_on} · ${p.url}`)
    console.log(`     title: ${p.title}`)
    console.log(`     in sources: ${listed ? 'yes' : 'NO'} · facts citing it: ${fromDoc}/${facts.length} · summary: ${(p.summary ?? '').length} chars`)
    console.log(`     document opened by check: ${text ? `yes (${text.length} chars)` : 'NO'} · figures in summary not found in document: ${unsupported === null ? 'n/a' : unsupported.length ? unsupported.join(', ') : 'none'}`)
  }
}
