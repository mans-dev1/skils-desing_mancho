// Live samples for every catalog effect. Each import is the exact file that `effects.py get` writes.
import React, { useEffect, useRef, useState } from "react"
import { flushSync } from "react-dom"
import { flowField } from "./effects/flow-field.js"
import { scrollScene } from "./effects/scroll-scene.js"
import { lineReveal } from "./effects/line-reveal.js"
import { cardStack } from "./effects/card-stack.js"
import { sharedMorph } from "./effects/shared-morph.js"
import { waterImage } from "./effects/water-image.js"
import { revealLens } from "./effects/reveal-lens.js"
import { Dither } from "./effects/dither"
import { RetroGrid } from "./effects/retro-grid"
import { FlickeringGrid } from "./effects/flickering-grid"
import { Floating3DParticles } from "./effects/floating-3d-particles"
import { NoiseTexture } from "./effects/noise-texture"
import { WarpBackground } from "./effects/warp-background"
import { TextScramble } from "./effects/text-scramble"
import { TextMorph } from "./effects/text-morph"
import { MorphingText } from "./effects/morphing-text"
import Text3DFlip from "./effects/text-3d-flip"
import { KineticText } from "./effects/kinetic-text"
import { TextReveal } from "./effects/text-reveal"
import { TextShimmerWave } from "./effects/text-shimmer-wave"
import { ImageComparison, ImageComparisonImage, ImageComparisonSlider } from "./effects/image-comparison"
import { PixelImage } from "./effects/pixel-image"
import { Lens } from "./effects/lens"
import * as Cut from "./effects/cutout-card"
import { RippleButtonShader } from "./effects/ripple-button-shader"
import { Magnetic } from "./effects/magnetic"
import { BorderBeam } from "./effects/border-beam"
import { GlareHover } from "./effects/glare-hover"
import { Tilt } from "./effects/tilt"
import { AnimatedBeam } from "./effects/animated-beam"
import { AnimatedList } from "./effects/animated-list"
import { NumberTicker } from "./effects/number-ticker"
import { DirectionAwareTabs } from "./effects/direction-aware-tabs"
import { AnimatedBackground } from "./effects/animated-background"
import { AnimatedThemeToggler } from "./effects/animated-theme-toggler"
import * as MD from "./effects/morphing-dialog"
import { MorphingPopover, MorphingPopoverContent, MorphingPopoverTrigger } from "./effects/morphing-popover"
import { ExpandableScreen, ExpandableScreenContent, ExpandableScreenTrigger } from "./effects/expandable-screen"
import { DynamicContainer, DynamicIsland, DynamicIslandProvider, DynamicTitle, useDynamicIslandSize } from "./effects/dynamic-island"
import { TransitionPanel } from "./effects/transition-panel"
import { OtpInput } from "./effects/otp-input"
import { ScrollVelocityContainer, ScrollVelocityRow } from "./effects/scroll-based-velocity"
import { InfiniteSlider } from "./effects/infinite-slider"

const INK = "#16201c", LEAF = "#1d5a49", GOLD = "#d9a441", SAND = "#f3ead7", CLAY = "#b9502f"

/** Painted sample pictures, so the gallery works offline and needs nobody's photographs. */
const cache = new Map<string, string>()
export function photo(kind = 0, lines = false) {
  const key = kind + ":" + lines
  if (cache.has(key)) return cache.get(key)!
  const c = document.createElement("canvas")
  c.width = 1400
  c.height = 900
  const g = c.getContext("2d")!
  const skies = [["#20384a", "#d98e5f", "#f6d9a4"], ["#0e1d2b", "#2f6470", "#d8c9a3"], ["#6d8a86", "#c9c6a8", "#f3ead7"], ["#2a1f2d", "#a4483a", "#f0b565"]]
  let seed = 17 + kind * 101
  const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647
  const sky = g.createLinearGradient(0, 0, 0, 700)
  ;(lines ? ["#f4efe2", "#f4efe2", "#f4efe2"] : skies[kind % 4]).forEach((s, i) => sky.addColorStop([0, 0.6, 1][i], s))
  g.fillStyle = sky
  g.fillRect(0, 0, 1400, 900)
  g.beginPath()
  g.arc(980 - kind * 170, 330, 74, 0, 7)
  g.fillStyle = "#fff1cf"
  g.strokeStyle = INK
  g.lineWidth = 3
  lines ? g.stroke() : g.fill()
  for (let k = 0; k < 5; k++) {
    const base = 430 + k * 95
    let y = base
    g.beginPath()
    g.moveTo(0, 900)
    for (let x = 0; x <= 1400; x += 14) {
      y += (rnd() - 0.5) * (46 - k * 6) + (base - y) * 0.06
      g.lineTo(x, y + Math.sin(x / (170 + k * 40) + kind + k) * (70 - k * 9))
    }
    g.lineTo(1400, 900)
    g.closePath()
    const mix = k / 4
    g.fillStyle = lines ? "#f4efe2" : `rgb(${[70 - 56 * mix, 104 - 78 * mix, 104 - 72 * mix].map((v) => v | 0)})`
    g.fill()
    if (lines) g.stroke()
  }
  const url = c.toDataURL("image/jpeg", 0.88)
  cache.set(key, url)
  return url
}

const useEffectOn = (run: (el: any) => any) => {
  const ref = useRef<any>(null)
  useEffect(() => {
    const stop = run(ref.current)
    return typeof stop === "function" ? stop : stop?.destroy
  }, [])
  return ref
}
const Pic = ({ k = 0, lines = false, className = "", ...rest }: any) =>
  <img alt="" src={photo(k, lines)} className={"h-full w-full object-cover " + className} {...rest} />
const Stage = ({ children, dark = false, className = "" }: any) =>
  <div className={`relative isolate flex h-[440px] items-center justify-center overflow-hidden ${dark ? "bg-[#101a17] text-[#f3ead7]" : "bg-[#f1ece0] text-[#16201c]"} ${className}`}>{children}</div>
const Big = ({ children }: any) => <h3 className="max-w-3xl px-8 text-center text-6xl leading-none font-semibold tracking-tight">{children}</h3>
const Btn = (p: any) => <button {...p} className={"rounded-full bg-[#16201c] px-6 py-3 text-base font-medium text-[#f3ead7] " + (p.className ?? "")} />

const waves = `vec3 surface(vec2 p){float v=noise(p*.018+noise(p*.03)*2.);vec3 c=mix(vec3(.06,.25,.19),vec3(.55,.38,.12),smoothstep(.35,.9,v));return c*(.9+.2*edge(p)/40.)+vec3(.9,.75,.4)*(ring(p,16.)*.5+wave(p,30.)*.12);}`

function Scene() {
  const ref = useEffectOn((el) => scrollScene(el, { screens: 3 }))
  return (
    <section ref={ref}>
      <div data-stage className="relative bg-[#d98e5f]">
        <img alt="" src={photo(0)} data-depth="-180" className="absolute inset-0 h-[120%] w-full object-cover" />
        <div data-depth="-620" className="absolute top-[70%] left-[12%] h-72 w-56 rotate-3 overflow-hidden shadow-2xl"><Pic k={1} /></div>
        <div data-depth="-960" className="absolute top-[95%] right-[10%] h-96 w-72 -rotate-2 overflow-hidden shadow-2xl"><Pic k={3} /></div>
        {[["Выходим до рассвета", 0, 0.33], ["На перевале ветер", 0.36, 0.66], ["К вечеру озеро", 0.7, 1]].map(([t, a, b]) => (
          <p key={t} data-from={a} data-to={b} className="absolute inset-x-0 top-[42%] text-center text-7xl font-semibold tracking-tight text-[#fff6e3]">{t}</p>
        ))}
      </div>
    </section>
  )
}

function Beams() {
  const box = useRef<any>(null), a = useRef<any>(null), b = useRef<any>(null), c = useRef<any>(null), hub = useRef<any>(null)
  const Node = ({ r, children }: any) => <div ref={r} className="z-10 rounded-full bg-[#16201c] px-5 py-3 text-sm font-medium text-[#f3ead7]">{children}</div>
  return (
    <div ref={box} className="relative flex h-72 w-[640px] items-center justify-between">
      <div className="flex h-full flex-col justify-between"><Node r={a}>Касса</Node><Node r={b}>Сайт</Node><Node r={c}>Телефон</Node></div>
      <Node r={hub}>Склад</Node>
      {[a, b, c].map((r, i) => <AnimatedBeam key={i} containerRef={box} fromRef={r} toRef={hub} duration={3} pathWidth={4} delay={i * 0.4} curvature={(1 - i) * 60} pathColor={LEAF} gradientStartColor={GOLD} gradientStopColor={CLAY} />)}
    </div>
  )
}

function Morph() {
  const [open, setOpen] = useState(-1)
  const cards = useRef<any[]>([]), big = useRef<any>(null)
  const go = (n: number) => sharedMorph({
    from: n < 0 ? big.current : cards.current[n],
    update: () => flushSync(() => setOpen(n)),
    to: () => n < 0 ? cards.current[open] : big.current,
  })
  return open >= 0
    ? <button ref={big} onClick={() => go(-1)} className="h-[380px] w-[760px] overflow-hidden"><Pic k={open} /></button>
    : <div className="flex gap-5">{[0, 1, 3].map((n) => <button key={n} ref={(el) => { cards.current[n] = el }} onClick={() => go(n)} className="h-64 w-44 overflow-hidden"><Pic k={n} /></button>)}</div>
}

function Island() {
  const { state, setSize } = useDynamicIslandSize()
  const large = state.size !== "compact"
  return (
    <div className="flex flex-col items-center gap-8">
      <DynamicIsland id="order">
        <DynamicContainer className="flex h-full w-full items-center justify-between px-5">
          <DynamicTitle className={large ? "text-2xl font-semibold text-[#f3ead7]" : "text-sm font-medium text-[#f3ead7]"}>{large ? "Курьер у подъезда" : "Заказ 1042"}</DynamicTitle>
          <span className="text-[#d9a441]">{large ? "2 мин" : "9 мин"}</span>
        </DynamicContainer>
      </DynamicIsland>
      <Btn onClick={() => setSize(large ? "compact" : "long")}>Обновить статус</Btn>
    </div>
  )
}

function Toggle({ children }: { children: (n: number, next: () => void) => React.ReactNode }) {
  const [n, set] = useState(0)
  return <>{children(n, () => set(n + 1))}</>
}

function Lens2() {
  const lens = useRef<any>(null)
  const ref = useEffectOn((el) => (lens.current = revealLens(el, { radius: 130 })))
  const [full, setFull] = useState(false)
  return <div className="relative h-full w-full"><div ref={ref} className="absolute inset-0"><Pic k={2} lines className="absolute inset-0" /><Pic k={2} data-top className="absolute inset-0" /></div>
    <Btn className="absolute bottom-5 left-5" onClick={() => { lens.current.open(!full); setFull(!full) }}>{full ? "Показать эскиз" : "Показать целиком"}</Btn></div>
}

export const demos: Record<string, () => React.ReactNode> = {
  "flow-field": () => { const r = useEffectOn((el) => flowField(el, { colors: ["#0c1512", LEAF, GOLD, SAND] })); return <Stage dark><div ref={r} className="absolute inset-0 flex items-end p-10"><h3 className="text-7xl font-semibold tracking-tight">Ночной сад</h3></div></Stage> },
  "scroll-scene": Scene,
  "line-reveal": () => { const r = useEffectOn((el) => lineReveal(el)); return <Stage><h3 ref={r} className="max-w-3xl px-8 text-7xl leading-[1.02] font-semibold tracking-tight">Хлеб из тандыра, пока город ещё спит</h3></Stage> },
  "card-stack": () => { const r = useEffectOn((el) => cardStack(el, { top: 60 })); return <div ref={r} className="bg-[#f1ece0] p-10 pb-40">{[0, 1, 3].map((k) => <article key={k} className="relative mb-16 h-[460px] overflow-hidden"><Pic k={k} /><h3 className="absolute bottom-8 left-8 text-6xl font-semibold text-[#fff6e3]">{["Долина", "Озеро", "Закат"][k === 3 ? 2 : k]}</h3></article>)}</div> },
  "shared-morph": () => <Stage><Morph /></Stage>,
  "water-image": () => { const r = useEffectOn((el) => waterImage(el.querySelector("img"))); return <div ref={r} className="relative h-[440px]"><Pic k={1} /></div> },
  "reveal-lens": () => <Stage><Lens2 /></Stage>,
  dither: () => <Stage dark><Dither pattern="horizon" colors={["#17352c", "#3f8f73", SAND]} className="-z-10" /><Big>Свет по точкам</Big></Stage>,
  "retro-grid": () => <Stage dark><RetroGrid cellSize={58} lightLineColor={GOLD} darkLineColor={GOLD} opacity={0.6} /><Big>Финал в субботу</Big></Stage>,
  "flickering-grid": () => <Stage dark><FlickeringGrid className="absolute inset-0 -z-10 [mask-image:radial-gradient(420px_circle_at_center,#000,transparent)]" squareSize={5} gridGap={7} color="#3f8f73" maxOpacity={0.7} flickerChance={0.2} /><Big>99,98 %</Big></Stage>,
  "floating-particles": () => <Stage dark><Floating3DParticles className="absolute inset-0" quantity={170} color={SAND} size={2.4} /><Big>Пыль и тишина</Big></Stage>,
  "noise-texture": () => <Stage className="!bg-[#b9502f] !text-[#fff1dc]"><NoiseTexture className="absolute inset-0 opacity-50 mix-blend-multiply" /><Big>Красная глина</Big></Stage>,
  "warp-tunnel": () => <Stage dark><WarpBackground className="border-0" gridColor="rgba(243,234,215,.18)"><div className="bg-[#101a17] px-16 py-14"><Big>За 12 минут</Big></div></WarpBackground></Stage>,
  "text-scramble": () => <Stage dark><Toggle>{(n, next) => <div className="text-center"><TextScramble key={n} as="p" duration={1} characterSet="АБВГДЕЖЗ0123456789" className="font-mono text-5xl">ВЫХОД 14 В 09:20</TextScramble><button className="mt-8 underline" onClick={next}>Повторить</button></div>}</Toggle></Stage>,
  "text-morph": () => <Stage><Toggle>{(n, next) => <Btn onClick={next} className="!px-10 !py-5 !text-3xl"><TextMorph>{["Сохранить", "Сохраняем", "Сохранено"][n % 3]}</TextMorph></Btn>}</Toggle></Stage>,
  "morphing-text": () => <Stage><MorphingText texts={["Мука", "Огонь", "Утро"]} /></Stage>,
  "text-3d-flip": () => <Stage><Text3DFlip as="p" className="text-7xl font-semibold tracking-tight" textClassName="text-[#16201c]" flipTextClassName="text-[#b9502f]">Projects</Text3DFlip></Stage>,
  "kinetic-text": () => <Stage><KineticText text="Navruz" className="text-[150px] leading-none" /></Stage>,
  "scroll-words": () => <div className="bg-[#f1ece0]"><TextReveal>Мы сами мелем муку каждую ночь и печём только то, что съедят утром.</TextReveal></div>,
  "text-wave": () => <Stage><TextShimmerWave className="text-3xl font-medium [--base-color:#8b9a90] [--base-gradient-color:#16201c]" duration={1.1}>Проверяем 214 счетов</TextShimmerWave></Stage>,
  "image-comparison": () => <Stage><ImageComparison className="h-full w-full" enableHover><ImageComparisonImage src={photo(2, true)} alt="Эскиз" position="left" /><ImageComparisonImage src={photo(2)} alt="Готово" position="right" /><ImageComparisonSlider className="w-1 bg-white" /></ImageComparison></Stage>,
  "pixel-image": () => <Stage><PixelImage src={photo(3)} grid="6x4" /></Stage>,
  lens: () => <Stage><div className="w-[660px]"><Lens zoomFactor={2.2} lensSize={190}><Pic k={0} className="!h-[400px]" /></Lens></div></Stage>,
  "cutout-card": () => <Stage className="!h-[600px]"><div className="w-[400px]"><Cut.CutoutCard className={Cut.cutoutCardSurfaceClassName}><Cut.CutoutCardMedia className="h-72"><Cut.CutoutCardImage alt="" src={photo(0)} sizes="400px" /><Cut.CutoutCardInsetLabel className="bg-card bottom-0 left-0 rounded-tr-[20px] px-5 py-3 text-sm font-medium">3 дня<Cut.CutoutCorner className="text-card absolute -right-[31px] -bottom-px rotate-90" /><Cut.CutoutCorner className="text-card absolute -top-[31px] -left-px rotate-90" /></Cut.CutoutCardInsetLabel></Cut.CutoutCardMedia><Cut.CutoutCardContent><h3 className="text-2xl font-semibold">Перевал Анзоб</h3><p className="mt-2 text-sm">Подъём до 3372 м, ночёвка у озера.</p></Cut.CutoutCardContent></Cut.CutoutCard></div></Stage>,
  "ripple-shader-button": () => <Stage><RippleButtonShader shader={waves} rippleColor={SAND} className="!rounded-full !border-0 !px-12 !py-6 text-2xl font-medium !text-[#fff6e3]">Забронировать стол</RippleButtonShader></Stage>,
  magnetic: () => <Stage><Magnetic intensity={0.5} range={160}><Btn className="!size-40 !px-0 text-xl">Маршрут</Btn></Magnetic></Stage>,
  "border-beam": () => <Stage dark><div className="relative w-96 overflow-hidden rounded-2xl bg-[#1a2824] p-8"><p className="text-3xl font-semibold">Печь 2</p><p className="mt-2 opacity-70">Выпекает, осталось 6 минут</p><BorderBeam size={140} duration={5} colorFrom={GOLD} colorTo="#3f8f73" borderWidth={2} /></div></Stage>,
  "glare-hover": () => <Stage><GlareHover duration={800} opacity={0.55} background={LEAF} width="384px" height="224px" className="rounded-2xl border-0 p-7 text-[#f3ead7]"><p className="text-3xl font-semibold">Подарочная карта</p></GlareHover></Stage>,
  tilt: () => <Stage><Tilt rotationFactor={14}><div className="h-80 w-60 overflow-hidden shadow-2xl"><Pic k={3} /></div></Tilt></Stage>,
  "animated-beam": () => <Stage><Beams /></Stage>,
  "animated-list": () => <Stage><div className="h-80 w-96 overflow-hidden"><AnimatedList delay={1100}>{["Заказ 1042, 3 лепёшки", "Оплата 86 с.", "Курьер принял заказ", "Новый отзыв, 5 из 5"].map((t) => <div key={t} className="w-full bg-white px-5 py-4 shadow-sm">{t}</div>)}</AnimatedList></div></Stage>,
  "number-ticker": () => <Stage><Toggle>{(n, next) => <div className="text-center"><NumberTicker value={18420 + n * 1375} locale="ru-RU" className="text-8xl font-semibold tracking-tight" /><div className="mt-8"><Btn onClick={next}>Добавить заказ</Btn></div></div>}</Toggle></Stage>,
  "sliding-tabs": () => <Stage><DirectionAwareTabs tabs={["Утро", "День", "Вечер"].map((label, id) => ({ id, label, content: <div className="mx-auto mt-4 h-56 w-[460px] overflow-hidden"><Pic k={id} /></div> }))} /></Stage>,
  "active-pill": () => <Stage><div className="flex text-2xl"><AnimatedBackground defaultValue="b" enableHover className="-rotate-1 bg-[#d9a441]" transition={{ type: "spring", bounce: 0.2, duration: 0.45 }}>{[["a", "Хлеб"], ["b", "Выпечка"], ["c", "Кофе"], ["d", "Наборы"]].map(([id, t]) => <button key={id} data-id={id} className="px-6 py-3">{t}</button>)}</AnimatedBackground></div></Stage>,
  "theme-reveal": () => <Stage className="dark:!bg-[#101a17] dark:!text-[#f3ead7]"><AnimatedThemeToggler className="scale-[2.5]" /></Stage>,
  "morphing-dialog": () => <Stage><MD.MorphingDialog transition={{ type: "spring", bounce: 0.05, duration: 0.4 }}><MD.MorphingDialogTrigger className="flex w-72 flex-col overflow-hidden bg-white text-left shadow-md"><MD.MorphingDialogImage src={photo(0)} alt="" className="h-44 w-full object-cover" /><div className="p-4"><MD.MorphingDialogTitle className="text-xl font-semibold">Анзоб</MD.MorphingDialogTitle></div></MD.MorphingDialogTrigger><MD.MorphingDialogContainer><MD.MorphingDialogContent className="relative flex w-[560px] flex-col overflow-hidden bg-white text-[#16201c]"><MD.MorphingDialogImage src={photo(0)} alt="" className="h-80 w-full object-cover" /><div className="p-6"><MD.MorphingDialogTitle className="text-3xl font-semibold">Анзоб</MD.MorphingDialogTitle><MD.MorphingDialogDescription><p className="mt-3">Три дня пешком, ночёвка у озера.</p></MD.MorphingDialogDescription></div><MD.MorphingDialogClose className="text-white" /></MD.MorphingDialogContent></MD.MorphingDialogContainer></MD.MorphingDialog></Stage>,
  "morphing-popover": () => <Stage><MorphingPopover><MorphingPopoverTrigger><Btn>Добавить заметку</Btn></MorphingPopoverTrigger><MorphingPopoverContent className="w-80 bg-white p-4 shadow-xl"><textarea aria-label="Заметка" className="h-28 w-full resize-none outline-none" placeholder="Что запомнить?" /></MorphingPopoverContent></MorphingPopover></Stage>,
  "expandable-screen": () => <Stage><ExpandableScreen triggerRadius="999px" contentRadius="0px"><ExpandableScreenTrigger><Btn className="!bg-[#1d5a49] !px-9 !py-5 text-xl">Забронировать</Btn></ExpandableScreenTrigger><ExpandableScreenContent className="bg-[#1d5a49] text-[#f3ead7]"><div className="flex h-full items-center justify-center"><Big>На какой вечер?</Big></div></ExpandableScreenContent></ExpandableScreen></Stage>,
  "dynamic-island": () => <Stage><DynamicIslandProvider initialSize="compact"><Island /></DynamicIslandProvider></Stage>,
  "transition-panel": () => <Stage><Toggle>{(n, next) => <div className="w-[520px]"><div className="overflow-hidden"><TransitionPanel activeIndex={n % 3} transition={{ duration: 0.35, ease: [0.23, 1, 0.32, 1] }} variants={{ enter: { x: 240, opacity: 0 }, center: { x: 0, opacity: 1 }, exit: { x: -240, opacity: 0 } }}>{["Сколько гостей?", "Какой день?", "Как вас зовут?"].map((t) => <p key={t} className="py-10 text-5xl font-semibold tracking-tight">{t}</p>)}</TransitionPanel></div><Btn onClick={next}>Дальше</Btn></div>}</Toggle></Stage>,
  "otp-input": () => <Stage><Toggle>{(n, next) => <OtpInput length={6} align="center" successLabel="Код верный" label="Код из SMS" status={n % 2 ? ("success" as any) : undefined} onComplete={next} />}</Toggle></Stage>,
  "scroll-velocity": () => <Stage><ScrollVelocityContainer className="w-full text-8xl font-semibold tracking-tight"><ScrollVelocityRow baseVelocity={6} direction={1}>Душанбе · 14 мая&nbsp;·&nbsp;</ScrollVelocityRow><ScrollVelocityRow baseVelocity={6} direction={-1} className="text-[#b9502f]">Дворец молодёжи&nbsp;·&nbsp;</ScrollVelocityRow></ScrollVelocityContainer></Stage>,
  "infinite-slider": () => <Stage><InfiniteSlider gap={20} speed={60} speedOnHover={16}>{[0, 1, 2, 3].map((k) => <div key={k} className="h-72 w-56 overflow-hidden"><Pic k={k} /></div>)}</InfiniteSlider></Stage>,
}
