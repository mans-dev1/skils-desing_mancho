import {chromium} from '../lab/node_modules/playwright/index.mjs'
import assert from 'node:assert/strict'
const browser=await chromium.launch({channel:'chrome',headless:true})
try {
 const p=await browser.newPage({offline:true})
 await p.goto(new URL('../menu.html',import.meta.url).href)
 const input=p.locator('input')
 for(const width of [320,768,1280]){
 await p.setViewportSize({width,height:780})
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
 for(const app of ['Codex','Claude Code','Antigravity']){
 await p.selectOption('header select',{label:app})
 for(const [i,word] of ['','улучшить','исправить','анимации','ускорить','проверить','обновить','создать','','вернуть'].entries()){
 await p.locator('nav button').nth(i).click()
 assert.equal((await input.inputValue()).trim(),((app==='Codex'?'$':'/')+'studio '+word).trim())
 }
 }
 }
 console.log('Menu: 90 selections OK')
 const topic=p.locator('#topic')
 let checked=0
 for(const width of [320,768,1280]){
   await p.setViewportSize({width,height:780})
   for(const [i,word] of ['редизайн','улучшить','исправить','анимации','ускорить','проверить','обновить','создать','своё','вернуть'].entries()){
     await p.locator('nav button').nth(i).click()
     assert.equal(await topic.isDisabled(),[6,9].includes(i))
     const ids=await topic.locator('option').evaluateAll(nodes=>nodes.map(x=>x.value).filter(Boolean))
     if(i===8)assert.deepEqual(ids,Array.from({length:25},(_,j)=>String(j+11)))
     for(const id of ids){
       await topic.selectOption(id)
       assert((await input.inputValue()).startsWith('/studio '+word+' ['+id+'] '))
       assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
       checked++
     }
   }
 }
 await p.locator('nav button').nth(8).click()
 await input.pressSequentially('demo')
 await topic.selectOption('23')
 await p.selectOption('header select',{label:'Codex'})
 assert.equal(await input.inputValue(),'$studio своё [23] Диаграмма Ганта demo')
 console.log('Menu: '+checked+' guided selections OK')
 const ui=p.locator('#ui')
 let count=0
 for(const [wi, width] of [320,768,1280].entries()){
   await p.setViewportSize({width,height:780})
   await p.selectOption('header select',{label:['Codex','Claude Code','Antigravity'][wi]})
   for(let i=0;i<10;i++){
     await p.locator('nav button').nth(i).click()
     assert.equal(await ui.isDisabled(),[6,9].includes(i))
     if([6,9].includes(i)){
       assert.equal(await ui.locator('option').count(),1)
       assert(!/\[\d+\]/.test(await input.inputValue()))
       continue
     }
     const opts=await ui.locator('option').evaluateAll(nodes=>nodes.map(x=>x.value).filter(Boolean))
     assert.deepEqual(opts,['36','37','38','39','40','41','42','43'])
     await input.fill((await input.inputValue()).trimEnd()+' пример')
     for(const id of opts){
       await ui.selectOption(id)
       const text=await input.inputValue()
       assert(text.includes('['+id+'] ') && text.endsWith('пример'),text)
       assert.equal(text.match(/\[\d+\]/g).length,1)
       assert(text.startsWith(wi===0?'$studio':'/studio'))
       assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
       count++
     }
   }
 }
 await p.locator('nav button').nth(8).click()
 await input.pressSequentially('demo')
 await ui.selectOption('39')
 await topic.selectOption('27')
 await p.selectOption('header select',{label:'Codex'})
 assert.equal(await input.inputValue(),'$studio своё [27] Тесты и отладка сайта [39] Выбор и перетаскивание файлов demo')
 await ui.selectOption('')
 assert.equal(await input.inputValue(),'$studio своё [27] Тесты и отладка сайта demo')
 console.log('Menu: '+count+' UI selections and combined choices OK')
}finally{await browser.close()}
