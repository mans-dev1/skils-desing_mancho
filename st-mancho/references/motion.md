# Motion and performance

Define each transition by trigger, purpose, start and end states, duration, easing or spring parameters, interruption, repeat behavior and reduced-motion fallback. Inspect intermediate frames and make actions available immediately.

## Choose a response

| Interaction | Starting point | Pass condition |
|---|---|---|
| Press or toggle | 80–140 ms surface or press feedback | Immediate response, no duplicate submission on repeat |
| Panel or tooltip | 160–240 ms ease-out, shorter exit | Focus follows the action and no invisible layer intercepts input |
| Drag | Track input directly, then settle using release velocity | Re-grabbing continues from the rendered position without a jump |
| Open detail | 220–360 ms with a stable shared object | Interruptible transition and restored scroll on return |

Tune timings against actual input frequency. Use one motion language per product. Consider revealing layers in a catalog, snapping to guides in an editor or changing depth in a story. Avoid scroll capture, artificial input delays and cascades that block later items. With reduced motion, remove parallax, automatic rotation, fly-throughs, shakes and scaling. Preserve feedback, the final content and the completion event even if animation is skipped.

## Choose one owner per animated property

- Start with platform APIs or CSS transform and opacity. For gestures, prefer the project's existing Motion or React Spring. For timelines choose one of Anime.js, Tween.js, TweenJS or Shifty. Consider Ola for streaming values. See [library/ui.json](../library/ui.json) for Magic UI, Motion and Anime.js selection and checks.
- Use Lottie Web for vector clips, Konva for editable canvases, Two.js for geometry, Theatre.js or Motion Canvas for authored sequences. For gifenc check palette limits, timing granularity and loop boundaries. Retain a full-color master.

## Measure and hand off

Record the expensive interaction before optimizing. Batch layout reads and writes, reuse computed geometry, bound large blurs and pause hidden loops. Release subscriptions and timers on teardown. Deduplicate assets, compress losslessly and defer heavy scenes. Compare decoded frames, transparency and color with the original. Preserve the master and report any trade-off before reducing fidelity.

Run [timing and input checks](testing.md) for rapid reversal, navigation during motion and re-entry. Report observed frame intervals with the environment. Promotional FPS claims are not evidence.

[Emil Kowalski](https://github.com/emilkowalski/skills) · [Motion](https://motion.dev/docs/react-transitions) · [Performance](https://web.dev/articles/animations-guide) · [Reduced motion](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion). Check permitted usage before drawing from [Scrolltide](https://www.scrolltide.co/faq) or [UxDamini](https://uxdamini-skills.pages.dev/).
