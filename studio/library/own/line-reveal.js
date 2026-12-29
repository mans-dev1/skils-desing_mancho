// studio-effect: line-reveal | Studio original | free to use and change
/**
 * Real typeset lines rise out of their own baseline. Works with any language and font.
 * The original text node comes back when it ends, so wrapping, copying and search stay native.
 * const stop = lineReveal(heading, { delay: 80 })
 */
export function lineReveal(el, { duration = 900, step = 110, delay = 0, once = true } = {}) {
  const text = el.textContent.trim()
  if (el.children.length || !text || matchMedia('(prefers-reduced-motion: reduce)').matches) return () => {}
  const label = el.getAttribute('aria-label')
  let running = [], ended = false

  const restore = () => {
    running.forEach((a) => a.cancel())
    running = []
    el.textContent = text
    el.style.visibility = ''
    label === null ? el.removeAttribute('aria-label') : el.setAttribute('aria-label', label)
  }

  const play = async () => {
    await document.fonts.ready
    if (ended) return
    restore()
    // Measure where the browser broke the lines.
    el.replaceChildren(...text.split(/(\s+)/).map((word) => {
      const span = document.createElement('span')
      span.textContent = word
      return span
    }))
    const lines = []
    let top = null
    for (const span of el.children) {
      if (span.textContent.trim() && (top === null || Math.abs(span.offsetTop - top) > 4)) {
        top = span.offsetTop
        lines.push('')
      }
      lines[lines.length - 1] += span.textContent
    }
    el.setAttribute('aria-label', text)
    el.replaceChildren(...lines.map((line) => {
      const mask = document.createElement('span'), inner = document.createElement('span')
      mask.setAttribute('aria-hidden', 'true')
      // Room for accents and descenders inside the mask, without moving the layout.
      mask.style.cssText = 'display:block;overflow:clip;padding:.14em 0 .2em;margin:-.14em 0 -.2em'
      inner.style.cssText = 'display:block;white-space:nowrap;transform-origin:0 100%'
      inner.textContent = line.trim()
      mask.append(inner)
      return mask
    }))
    el.style.visibility = ''
    let at = delay
    running = [...el.children].map((mask, i) => {
      const a = mask.firstChild.animate(
        [{ transform: 'translateY(115%) rotate(3deg)' }, { transform: 'none' }],
        { duration, delay: at, easing: 'cubic-bezier(.16,1,.3,1)', fill: 'both' })
      at += step * 0.82 ** i // Gaps shrink, so the group reads as one wave.
      return a
    })
    Promise.all(running.map((a) => a.finished)).then(restore, () => {})
  }

  el.style.visibility = 'hidden'
  const sight = new IntersectionObserver(([entry]) => {
    if (!entry.isIntersecting) return
    if (once) sight.disconnect()
    play()
  }, { threshold: 0.35 })
  sight.observe(el)
  return () => { ended = true; sight.disconnect(); restore() }
}
