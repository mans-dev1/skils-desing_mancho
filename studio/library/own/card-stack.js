// studio-effect: card-stack | Studio original | free to use and change
/**
 * Full-size panels pile up while the page scrolls. Each covered panel sinks and dims.
 * <div data-stack><article>…</article><article>…</article></div>
 * const stop = cardStack(root, { top: 96, peek: 14 })
 */
export function cardStack(root, { top = 96, peek = 14, shrink = 0.05, dim = 0.35 } = {}) {
  const cards = [...root.children]
  const still = matchMedia('(prefers-reduced-motion: reduce)')
  const before = cards.map((c) => c.style.cssText)
  cards.forEach((card, i) => Object.assign(card.style, {
    position: 'sticky', top: `${top + i * peek}px`, transformOrigin: '50% 0',
  }))
  let frame = 0
  const paint = () => {
    frame = 0
    // Read everything first, then write, so scrolling never forces layout twice.
    const place = cards.map((c) => [c.getBoundingClientRect().top, c.offsetHeight])
    cards.forEach((card, i) => {
      const next = place[i + 1]
      const cover = next ? Math.min(1, Math.max(0, 1 - (next[0] - top - (i + 1) * peek) / place[i][1])) : 0
      card.style.transform = still.matches || !cover ? '' : `scale(${(1 - cover * shrink).toFixed(4)})`
      card.style.filter = cover ? `brightness(${(1 - cover * dim).toFixed(3)})` : ''
    })
  }
  const ask = () => { frame ||= requestAnimationFrame(paint) }
  addEventListener('scroll', ask, { passive: true })
  addEventListener('resize', ask)
  paint()
  return () => {
    cancelAnimationFrame(frame)
    removeEventListener('scroll', ask)
    removeEventListener('resize', ask)
    cards.forEach((c, i) => { c.style.cssText = before[i] })
  }
}
