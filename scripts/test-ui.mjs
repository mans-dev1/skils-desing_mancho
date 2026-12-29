import { chromium } from "playwright"
import assert from "node:assert/strict"
import { mkdir, readFile } from "node:fs/promises"

const browser = await chromium.launch({headless: true})
const errors = []
await mkdir("test-results", {recursive:true})
try {
  for (const view of ["glass", "dashboard", "mobile", "menu"]) {
    const page = await browser.newPage({offline:true, acceptDownloads:true})
    page.setDefaultTimeout(10000)
    page.on("pageerror", error => errors.push(error.message))
    page.on("console", item => { if (item.type() === "error") errors.push(item.text()) })
    const url = new URL("../st-mancho/" + (view === "menu" ? "menu.html" : "examples/" + view + "/index.html"),import.meta.url)
    await page.goto(url.href)
    if (view === "dashboard") await page.locator("tbody").waitFor()
    if (view === "mobile" || view === "glass") {
      await page.locator("img").waitFor()
      await page.locator("img").evaluate(img => img.decode())
    }
    const sizes = [320,390,610,611,720,721,768,799,800,1366,1920,1280]
    for (const width of sizes) {
      await page.setViewportSize({width,height:844})
      const actual = await page.evaluate(() => document.documentElement.scrollWidth)
      assert.ok(actual <= width, view+" overflows at "+width+": "+actual)
    }
    await page.evaluate(() => document.fonts.ready)
    await page.screenshot({path:"test-results/"+view+".png",fullPage:true})
    await page.keyboard.press("Tab")
    assert.ok(await page.evaluate(() => document.activeElement !== document.body))
    await page.emulateMedia({reducedMotion:"reduce"})
    if (view === "glass") {
      await page.getByText("Утро",{exact:true}).click()
      await page.getByText("Утро · 1440 × 900").waitFor()
      await page.keyboard.press("ArrowRight")
      await page.getByText("Закат · 1440 × 900").waitFor()
      await page.getByText("Ночь",{exact:true}).click()
      await page.getByText("Ночь · 1440 × 900").waitFor()
      await page.locator("img").evaluate(img => img.decode())
      const pending = page.waitForEvent("download")
      await page.getByRole("link",{name:"Скачать SVG"}).click()
      const download = await pending
      assert.equal(download.suggestedFilename(),"sarez-night.svg")
      assert.match(await readFile(await download.path(),"utf8"),/#172349/)
    }
    if (view === "dashboard") {
      await page.getByText("Посадка 3",{exact:true}).click()
      await page.waitForURL(/filter=/)
      assert.equal(await page.locator("tbody tr").count(),3)
      await page.reload()
      await page.locator("tbody").waitFor()
      assert.equal(await page.locator("tbody tr").count(),3)
      await page.getByText("Отменён 0").click()
      await page.getByText(/Нет отменённых/).waitFor()
      await page.getByText("Все вылеты").click()
      await page.locator("tbody").waitFor()
      assert.equal(await page.locator("tbody tr").count(),10)
      await page.goto(url.href + "?error")
      await page.getByRole("alert").waitFor()
      await page.getByText("Повторить").click()
      await page.locator("tbody").waitFor()
    }
    if (view === "mobile") {
      await page.getByText("100 г").click()
      assert.ok(await page.getByText("250 г").isDisabled())
      await page.locator(".buy").click()
      await page.getByText(/В корзине на 1100/).waitFor()
      await page.getByText("Очистить").click()
      await page.getByText("Корзина · 0").waitFor()
      await page.goto(url.href+"?error")
      await page.locator(".buy").click()
      await page.getByRole("alert").waitFor()
      await page.locator(".buy").click()
      await page.getByText("Корзина · 1").waitFor()
    }
    if (view === "menu") {
      assert.equal(await page.locator("nav button").count(),10)
      await page.locator("nav button").nth(1).click()
      await page.locator("#topic").selectOption("26")
      await page.locator("#ui").selectOption("44")
      assert.match(await page.locator("input").inputValue(),/^\$st-mancho улучшить \[26\].*\[44\]/)
      await page.locator("select").first().selectOption({label:"Claude Code"})
      assert.match(await page.locator("input").inputValue(),/^\/st-mancho улучшить/)
      const field = page.locator("input")
      await field.fill(await field.inputValue()+"Только каталог")
      await page.locator("nav button").nth(5).click()
      assert.equal(await field.inputValue(),"/st-mancho проверить Только каталог")
      await page.locator("nav button").nth(9).click()
      assert.ok(await page.locator("#ui").isDisabled())
      assert.equal((await field.inputValue()).trim(),"/st-mancho вернуть")
    }
    await page.close()
    console.log(view, sizes.length, "widths and interaction tests passed")
  }
  assert.deepEqual(errors,[])
} finally {
  await browser.close()
}
