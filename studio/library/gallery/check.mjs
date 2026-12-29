// Open every effect in headless Chrome, with and without reduced motion, and save what it looks like.
// node check.mjs <index.html> <folder-for-screenshots> [id ...]
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { pathToFileURL } from 'node:url'
import { chromium } from '../../lab/node_modules/playwright/index.mjs'

const [page_, shots, ...ids] = process.argv.slice(2)
const all = JSON.parse(readFileSync(join(import.meta.dirname, '../effects.json'), 'utf8')).map((e) => e.id)
const list = ids.length ? ids : all
mkdirSync(shots, { recursive: true })
const browser = await chromium.launch({ channel: 'chrome', headless: true, args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] })
const report = {}
try {
  for (const id of list) {
    const row = (report[id] = {})
    for (const reducedMotion of ['no-preference', 'reduce']) {
      const page = await browser.newPage({ offline: true, reducedMotion, viewport: { width: 1240, height: 700 } })
      const errors = []
      page.on('pageerror', (e) => errors.push(e.message))
      page.on('console', (m) => m.type() === 'error' && !/ERR_INTERNET|ERR_FILE/.test(m.text()) && errors.push(m.text().slice(0, 200)))
      await page.goto(pathToFileURL(resolve(page_)).href + '#' + id)
      const demo = page.locator(`[data-demo="${id}"]`)
      await demo.waitFor({ timeout: 8000 })
      await page.waitForTimeout(500)
      if (await page.locator('[data-failed]').count()) errors.push(await page.locator('[data-failed]').innerText())
      const box = await demo.boundingBox()
      if (box.height > 900) await page.mouse.wheel(0, box.height * 0.45) // Scroll effects need scrolling.
      const seen = await demo.boundingBox()
      const y = Math.min(640, Math.max(60, seen.y + Math.min(seen.height, 700) / 2))
      await page.mouse.move(420, y - 60)
      await page.mouse.move(620, y, { steps: 12 })
      await page.waitForTimeout(350)
      const a = await page.screenshot({ type: 'jpeg', quality: 72 })
      await page.mouse.move(690, y + 20, { steps: 8 })
      await page.waitForTimeout(700)
      const b = await page.screenshot({ type: 'jpeg', quality: 72 })
      const calm = reducedMotion === 'reduce'
      writeFileSync(join(shots, `${id}${calm ? '-calm' : ''}.jpg`), b)
      row[calm ? 'calm' : 'live'] = { errors, moves: !a.equals(b), wide: await page.evaluate(() => document.documentElement.scrollWidth > innerWidth) }
      await page.close()
    }
  }
} finally { await browser.close() }
writeFileSync(join(shots, 'report.json'), JSON.stringify(report, null, 1))
const bad = Object.entries(report).filter(([, r]) => r.live.errors.length || r.calm.errors.length || r.live.wide)
console.log(list.length, 'effects opened,', bad.length, 'with problems', JSON.stringify(Object.fromEntries(bad), null, 1))
process.exitCode = bad.length ? 1 : 0
