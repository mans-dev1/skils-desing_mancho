# Motion

## Decide if it moves

| How often the user sees it | Motion |
|---|---|
| 100 times a day: typing, keyboard commands, table rows | None. Answer at once |
| Many times a day: menus, tabs, buttons | 100–200 ms, exit faster than entrance |
| Sometimes: dialog, page change, saved result | 200–420 ms, connected to what was pressed |
| Rarely or once: opening screen, story, celebration | The place for a strong catalog effect |

Give every movement a job: answer the press, show where something came from, show progress, explain the subject or set the mood once. A movement without a job is removed.

## Give each a role

One view has one **lead** (the catalog effect the visitor remembers), up to two **supporting** movements that start later and travel less, and everything else is still. When two leads compete, keep the one closer to the subject. Start a group together, overlap by a third, or run in order. Stagger 30–80 ms and stop the cascade at the sixth item.

## Values

| Case | Duration | Curve |
|---|---|---|
| Press | 100–160 ms | `cubic-bezier(0.23, 1, 0.32, 1)` with scale 0.97 |
| Menu, tooltip, popover | 150–250 ms | the same, growing from the trigger |
| Dialog, sheet, card to detail | 240–420 ms | `cubic-bezier(0.32, 0.72, 0, 1)` |
| Movement across the screen | 300–600 ms | `cubic-bezier(0.77, 0, 0.175, 1)` |
| Drag and release | no duration | follow the pointer, then a spring from the release speed |

## Build rules

| Instead of | Write |
|---|---|
| `transition: all` | the exact properties, usually `transform`, `opacity`, `clip-path` |
| Animating width, height, top, margin | `transform`, `clip-path` or the layout animation of the project's motion library |
| Starting from `scale(0)` | scale 0.92–0.97 with opacity |
| `ease-in` on entrances | one of the curves above |
| Hover effects on touch | `@media (hover: hover) and (pointer: fine)` |
| Scroll capture, delayed clicks | native scroll with `scroll-scene`, input active from the first frame |
| Loops that run unseen | pause with `IntersectionObserver` and when the tab is hidden |

One library owns one property. Use the motion library the project has. Without one use CSS, the Web Animations API or the catalog's `--stack any` modules. Interrupt from the current position, never from the start.

**Reduced motion** keeps the final content, the feedback and the color. It removes travel, parallax, zoom, rotation and loops. Follow the effect's `guard` line and test with the system setting on.

## Budget

One WebGL canvas per view, pixel ratio capped at 1.5, loaded after the first paint. Blur under 20 px on moving layers. Release listeners, timers and contexts on unmount. Claim a frame rate only with a measurement and its environment. [Testing](testing.md) covers reversal, re-entry and timing.

More examples are in the local pack: `python -B "{{STUDIO}}/library/catalog.py" search "emilkowalski SKILL" --limit 6`. For timelines and SVG use [the UI list](../library/ui.json), categories 38 and 41.
