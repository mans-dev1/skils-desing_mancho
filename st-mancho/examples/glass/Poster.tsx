import { useState } from "react"
import { createRoot } from "react-dom/client"
import { GlassButton, GlassTabs } from "../../components/liquid-glass"
import { drawPoster, palettes } from "./art"

export default function Poster() {
  const [light, setLight] = useState("sunset")
  const scene = palettes.find(el => el.value === light) ?? palettes[1]
  const poster = drawPoster(scene)
  return (
    <>
      <header>
        <strong>
          <svg viewBox="0 0 46 30" width="42" height="30" fill="currentColor" aria-hidden="true">
            <path d="M1 27 17 3l5 7L11 27zm15 0L31 4l15 23H35l-5-8-5 8z" />
          </svg>
          Манзара
        </strong>
        <span>Коллекция постеров</span>
      </header>
      <main>
        <figure>
          <img src={"data:image/svg+xml;charset=utf-8," + encodeURIComponent(poster)}
            width="1440" height="900" alt={"Озеро Сарез в горах Памира · " + scene.label} />
          <div className="tools">
            <GlassTabs aria-label="Время суток" size="lg" value={light} onValueChange={setLight}
              className="bg-white/85" options={palettes.map(el => ({value: el.value, label: el.label}))} />
            <GlassButton size="lg" asChild className="bg-white/90 text-black" iconPosition="end" icon={
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden="true">
                <path d="M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5" strokeLinecap="round" strokeLinejoin="round" />
              </svg>}>
              <a download={"sarez-" + light + ".svg"} href={"data:image/svg+xml;charset=utf-8," + encodeURIComponent(poster)}>Скачать SVG</a>
            </GlassButton>
          </div>
        </figure>
        <footer>
          <h1>Сарез <span>/ Памир</span></h1>
          <output aria-live="polite">{scene.label} · 1440 × 900</output>
        </footer>
      </main>
    </>
  )
}

createRoot(document.getElementById("root")!).render(<Poster />)
