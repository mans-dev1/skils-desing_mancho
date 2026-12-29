import React, { useEffect, useRef, useState } from "react"
import { createRoot } from "react-dom/client"
import { demos } from "./demos"
// @ts-ignore virtual module from build.mjs
import { effects } from "studio:effects"

const PLACES: Record<string, string> = { hero: "Первый экран", background: "Фон", text: "Текст", scroll: "Прокрутка", button: "Кнопки", card: "Карточки", media: "Фото и видео", navigation: "Навигация", overlay: "Окна", list: "Списки", data: "Цифры", input: "Ввод", transition: "Переходы", loading: "Загрузка" }

class Guard extends React.Component<{ id: string; children: React.ReactNode }> {
  state = { error: "" }
  static getDerivedStateFromError = (e: Error) => ({ error: e.message })
  render = () => this.state.error ? <p role="alert" data-failed={this.props.id}>Не запустилось: {this.state.error}</p> : this.props.children
}

function Sample({ fx, only }: any) {
  const ref = useRef<HTMLElement>(null)
  const [near, setNear] = useState(only)
  const [copied, setCopied] = useState(false)
  // Mount near the viewport only: browsers allow about sixteen live WebGL contexts.
  useEffect(() => {
    if (only) return
    const o = new IntersectionObserver(([e]) => setNear(e.isIntersecting), { rootMargin: "200px" })
    o.observe(ref.current!)
    return () => o.disconnect()
  }, [])
  const Demo = demos[fx.id]
  return (
    <article ref={ref} id={fx.id} className="mb-20">
      <header className="mb-4 flex flex-wrap items-end justify-between gap-x-8 gap-y-2">
        <div>
          <h2 className="text-2xl font-semibold tracking-tight">{fx.title}</h2>
          <p className="text-sm text-[#5b675f]">{fx.place.map((p: string) => PLACES[p]).join(", ")}{fx.stack === "any" ? ", любой стек" : ", React"}</p>
        </div>
        <button className="font-mono text-sm underline underline-offset-4" onClick={() => navigator.clipboard.writeText(fx.id).then(() => setCopied(true))}>{copied ? "Скопировано" : fx.id}</button>
      </header>
      <div data-demo={fx.id} style={{ minHeight: 440 }}>{near && <Guard id={fx.id}><Demo /></Guard>}</div>
    </article>
  )
}

function App() {
  const only = location.hash.slice(1)
  const [place, setPlace] = useState("")
  const list = effects.filter((e: any) => (demos[only] ? e.id === only : !place || e.place.includes(place)))
  return (
    <main className="mx-auto w-[min(1160px,94vw)] py-10">
      {!demos[only] && <>
        <h1 className="mb-3 text-5xl font-semibold tracking-tight">Эффекты Студии</h1>
        <p className="mb-8 max-w-xl text-lg">Наведите, нажмите, прокрутите. Назовите понравившийся код в задаче, например «анимации, возьми scroll-scene».</p>
        <nav aria-label="Место" className="mb-14 flex flex-wrap gap-x-6 gap-y-2">
          {["", ...Object.keys(PLACES)].map((p) => <button key={p} aria-pressed={place === p} onClick={() => setPlace(p)} className="py-1 aria-pressed:underline aria-pressed:decoration-2 aria-pressed:underline-offset-8">{PLACES[p] ?? "Все"}</button>)}
        </nav>
      </>}
      {list.map((e: any) => <Sample key={e.id} fx={e} only={!!demos[only]} />)}
    </main>
  )
}
createRoot(document.getElementById("root")!).render(<App />)
