// studio-effect: shared-morph | Studio original | free to use and change
/**
 * One object grows from the list into its detail view and back. Browser View Transitions, no library.
 * await sharedMorph({ from: card, update: () => render(detail), to: () => document.querySelector('#detail img') })
 * React: wrap the state change in flushSync inside update.
 */
export async function sharedMorph({ from, update, to, name = 'studio-shared', duration = 420 }) {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches
  if (!document.startViewTransition || calm) {
    await update()
    return
  }
  const style = document.createElement('style')
  style.textContent = `::view-transition-group(${name}){animation-duration:${duration}ms;animation-timing-function:cubic-bezier(.32,.72,0,1)}
::view-transition-old(${name}),::view-transition-new(${name}){height:100%;width:100%;object-fit:cover;overflow:clip}
::view-transition-old(root),::view-transition-new(root){animation-duration:${Math.round(duration * 0.6)}ms}`
  document.head.append(style)
  if (from) from.style.viewTransitionName = name
  let target
  const run = document.startViewTransition(async () => {
    if (from) from.style.viewTransitionName = ''
    await update()
    target = to?.()
    if (target) target.style.viewTransitionName = name
  })
  try {
    await run.finished
  } finally {
    if (from) from.style.viewTransitionName = ''
    if (target) target.style.viewTransitionName = ''
    style.remove()
  }
}
