// studio-effect: scroll-scene | Studio original | free to use and change
/**
 * Pinned scene driven by native scroll: depth layers, a 0..1 progress value and named steps.
 *
 * <section data-scene>
 *   <div data-stage>                     sticks to the viewport while the section passes
 *     <img data-depth="-160" ...>        travels 160px against the scroll, larger = closer
 *     <p data-from="0" data-to=".33">…   visible for that part of the progress
 *   </div>
 * </section>
 * const stop = scrollScene(section, { screens: 3, onProgress: (p) => {} })
 */
const clamp = (v) => Math.min(1, Math.max(0, v))

export function scrollScene(section, { screens = 3, fade = 0.08, onProgress } = {}) {
  const stage = section.querySelector('[data-stage]')
  const layers = [...section.querySelectorAll('[data-depth]')]
  const steps = [...section.querySelectorAll('[data-from]')]
  const still = matchMedia('(prefers-reduced-motion: reduce)')
  const before = { section: section.style.cssText, stage: stage.style.cssText }
  section.style.height = `${screens * 100}svh`
  Object.assign(stage.style, { position: 'sticky', top: '0', height: '100svh', overflow: 'clip' })
  let frame = 0

  const paint = () => {
    frame = 0
    const box = section.getBoundingClientRect()
    const p = clamp(-box.top / Math.max(1, box.height - innerHeight))
    stage.style.setProperty('--p', p.toFixed(4))
    for (const el of layers) {
      el.style.transform = still.matches ? '' : `translate3d(0,${((p - 0.5) * el.dataset.depth).toFixed(1)}px,0)`
    }
    for (const el of steps) {
      const from = +el.dataset.from, to = +(el.dataset.to ?? 1)
      const enter = from <= 0 ? 1 : clamp((p - from) / fade)
      const leave = to >= 1 ? 1 : clamp((to - p) / fade)
      const on = Math.min(enter, leave)
      el.style.opacity = still.matches ? +(on > 0) : on.toFixed(3)
      if (!still.matches) el.style.translate = `0 ${((1 - enter) * 28 - (1 - leave) * 28).toFixed(1)}px`
      el.style.visibility = on > 0 ? 'visible' : 'hidden'
    }
    onProgress?.(p)
  }
  const ask = () => { frame ||= requestAnimationFrame(paint) }
  addEventListener('scroll', ask, { passive: true })
  addEventListener('resize', ask)
  still.addEventListener('change', ask)
  paint()
  return () => {
    cancelAnimationFrame(frame)
    removeEventListener('scroll', ask)
    removeEventListener('resize', ask)
    still.removeEventListener('change', ask)
    section.style.cssText = before.section
    stage.style.cssText = before.stage
    for (const el of layers) el.style.transform = ''
    for (const el of steps) el.style.opacity = el.style.translate = el.style.visibility = ''
  }
}
