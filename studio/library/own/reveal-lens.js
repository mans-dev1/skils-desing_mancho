// studio-effect: reveal-lens | Studio original | free to use and change
/**
 * A lens follows the pointer and shows the layer underneath: sketch under render, wiring under a wall, before under after.
 * <div data-lens><img src="outside" /><img data-top src="inside" alt="…"/></div>
 * const lens = revealLens(root); lens.open(true) shows the whole layer (bind it to a real button for keyboard use)
 */
export function revealLens(root, { radius = 150, soft = 0.12, ease = 0.16 } = {}) {
  const layer = root.querySelector('[data-top]')
  const still = matchMedia('(prefers-reduced-motion: reduce)')
  const now = { x: 0, y: 0, r: 0 }, want = { x: 0, y: 0, r: 0 }
  let frame = 0, full = false
  const paint = () => {
    const mask = `radial-gradient(circle ${now.r.toFixed(1)}px at ${now.x.toFixed(1)}px ${now.y.toFixed(1)}px,#000 ${100 - soft * 100}%,transparent)`
    layer.style.maskImage = layer.style.webkitMaskImage = now.r < 0.5 ? 'linear-gradient(transparent,transparent)' : mask
  }
  const tick = () => {
    let moving = false
    for (const k of ['x', 'y', 'r']) {
      const gap = want[k] - now[k]
      now[k] += still.matches ? gap : gap * ease
      if (Math.abs(gap) > 0.3) moving = true
    }
    paint()
    frame = moving ? requestAnimationFrame(tick) : 0
  }
  const go = () => { frame ||= requestAnimationFrame(tick) }
  const move = (e) => {
    if (full) return
    const b = root.getBoundingClientRect()
    want.x = e.clientX - b.left
    want.y = e.clientY - b.top
    if (!want.r) { now.x = want.x; now.y = want.y }
    want.r = radius
    go()
  }
  const leave = () => { if (!full) { want.r = 0; go() } }
  root.addEventListener('pointermove', move)
  root.addEventListener('pointerdown', move)
  root.addEventListener('pointerleave', leave)
  paint()
  return {
    open(value) {
      full = value
      if (value && !now.r) { now.x = want.x = root.clientWidth / 2; now.y = want.y = root.clientHeight / 2 }
      want.r = value ? Math.hypot(root.clientWidth, root.clientHeight) * 1.2 : 0
      go()
    },
    destroy() {
      cancelAnimationFrame(frame)
      root.removeEventListener('pointermove', move)
      root.removeEventListener('pointerdown', move)
      root.removeEventListener('pointerleave', leave)
      layer.style.maskImage = layer.style.webkitMaskImage = ''
    },
  }
}
