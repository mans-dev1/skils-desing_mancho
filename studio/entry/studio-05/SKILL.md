---
name: studio-05
description: "Студия · Ускорить работу. Уменьшить нагрузку без потери качества. Только при явном выборе."
---

# Studio 05

This is «/studio ускорить» plus the user's brief. S1 to S6 are in [the shared steps](../../workflow.md). Read them before you start. The installation is `{{STUDIO}}`. Open links from there, for example `{{STUDIO}}/workflow.md`.

Make it measurably faster and leave the look alone.

1. Do S1. Choose the slow thing the user feels: first load, typing, scrolling, a heavy screen, an API call.
2. Measure it three times on a production build and keep the median. Write device, tool and command. For the web record LCP, INP, CLS, JavaScript size and long tasks.
3. Find the largest cause in the profile. Fix that one: unused JavaScript, images without size or modern format, render-blocking fonts, repeated renders, waterfalls, unbounded lists, missing indexes or cache.
4. Do S2 before editing. Measure again the same way. Keep the change only if the number improved. Repeat for the next cause while the gain is worth it.
5. For heavy effects pause them off screen, cap pixel ratio at 1.5, use one WebGL canvas per view and load it after the first paint.
6. Compare screenshots before and after, run the tests, then S6 with a table of numbers.

**Done when** a before and after table shows the gain under equal conditions and the screens match.
