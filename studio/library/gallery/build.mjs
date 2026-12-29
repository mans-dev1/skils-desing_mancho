// Build the offline gallery from the same files `effects.py get` gives to projects.
// node build.mjs <project-with-tailwind-v4> <empty-work-folder>
// The project only lends its node_modules (Tailwind, lucide-react, clsx…). Nothing is written there.
import { execFileSync } from 'node:child_process'
import { cpSync, existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import { rolldown } from '../../lab/node_modules/rolldown/dist/index.mjs'

const here = import.meta.dirname, library = resolve(here, '..')
const donor = resolve(process.argv[2], 'node_modules'), work = resolve(process.argv[3])
const lab = resolve(library, '../lab/node_modules')
const effects = JSON.parse(readFileSync(join(library, 'effects.json'), 'utf8'))
mkdirSync(work, { recursive: true })
const names = ['motion', 'clsx', 'tailwind-merge', 'class-variance-authority', 'lucide-react', 'react-use-measure', '@radix-ui/react-use-controllable-state', 'next']
writeFileSync(join(work, 'package.json'), JSON.stringify({ private: true, dependencies: Object.fromEntries(names.map((n) => [n, '*'])) }))
const missing = {}
for (const { id } of effects) {
  const out = JSON.parse(execFileSync('python', ['-B', join(library, 'effects.py'), 'get', id, '--to', 'effects'], { cwd: work, encoding: 'utf8', env: { ...process.env, PYTHONUTF8: '1' } }))
  if (out.missing_packages.length || out.shadcn_components.length) missing[id] = [...out.missing_packages, ...out.shadcn_components]
}
if (Object.keys(missing).length) console.log('Needs more than the usual packages:', missing)
for (const f of ['demos.tsx', 'main.tsx']) cpSync(join(here, f), join(work, f))

const find = createRequire(join(donor, 'x.js'))
const { compile } = await import(pathToFileURL(find.resolve('@tailwindcss/node')).href)
const { Scanner } = find('@tailwindcss/oxide')
const css = [
  '@import "tailwindcss";', '@custom-variant dark (&:is(.dark *));',
  '@theme inline{--color-background:var(--background);--color-foreground:var(--foreground);--color-card:var(--card);--color-card-foreground:var(--foreground);--color-primary:var(--foreground);--color-primary-foreground:var(--background);--color-muted:var(--muted);--color-muted-foreground:var(--muted-foreground);--color-border:var(--border);--color-accent:var(--muted);--color-popover:var(--card)}',
  ':root{--background:#faf7ef;--foreground:#16201c;--card:#fffdf8;--muted:#ebe5d6;--muted-foreground:#5b675f;--border:#d9d3c3}',
  '.dark{--background:#101a17;--foreground:#f3ead7;--card:#1a2824;--muted:#22332d;--muted-foreground:#a4b3aa;--border:#31443d}',
  'html{overflow-x:clip}body{background:var(--background);color:var(--foreground);font-family:"Segoe UI Variable Display","Segoe UI",system-ui,sans-serif}button{cursor:pointer}:focus-visible{outline:3px solid #b9502f;outline-offset:3px}',
  ...effects.filter((e) => e.css).map((e) => readFileSync(join(work, 'effects', e.id + '.css'), 'utf8')),
].join('\n')
const tw = await compile(css, { base: donor, onDependency() {} })
const sheet = tw.build(new Scanner({ sources: [{ base: work, pattern: '**/*.tsx', negated: false }] }).scan())

const bundle = await rolldown({
  input: join(work, 'main.tsx'), platform: 'browser',
  transform: { jsx: 'react-jsx', define: { 'process.env.NODE_ENV': '"production"' } },
  resolve: { modules: [lab, donor] },
  onLog(level, log, next) {
    if (log.code === 'UNRESOLVED_IMPORT') throw new Error(log.message)
    if (log.code !== 'MODULE_LEVEL_DIRECTIVE') next(level, log)
  },
  plugins: [{
    name: 'gallery',
    resolveId: (id) => (['studio:effects', 'next/image'].includes(id) ? '\0' + id : undefined),
    load(id) {
      if (id === '\0studio:effects') return 'export const effects=' + JSON.stringify(effects.map(({ id, title, place, stack }) => ({ id, title, place, stack })))
      if (id === '\0next/image') return 'import{createElement as h}from"react";export default({fill,priority,placeholder,blurDataURL,quality,loader,unoptimized,style,...p})=>h("img",{...p,style:fill?{position:"absolute",inset:0,width:"100%",height:"100%",...style}:style})'
    },
  }],
})
const { output } = await bundle.generate({ format: 'iife', minify: true, codeSplitting: false })
await bundle.close()
const js = output[0].code.replaceAll('</script', '<\\/script')
const html = `<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Эффекты Студии</title><style>${sheet}</style><div id="root"></div><script>${js}</script></html>`
writeFileSync(join(work, 'index.html'), html)
if (process.argv.includes('--publish')) writeFileSync(join(here, 'index.html'), html)
console.log(effects.length, 'effects,', Math.round(html.length / 1024), 'KB', existsSync(join(work, 'index.html')))
