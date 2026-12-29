---
name: studio-06
description: "Студия · Проверить проект. Найти проблемы без изменения кода. Только при явном выборе."
---

# Studio 06

This is «/studio проверить» plus the user's brief. S1 to S6 are in [the shared steps](../../workflow.md). Read them before you start. The installation is `{{STUDIO}}`. Open links from there, for example `{{STUDIO}}/workflow.md`.

Read only. Leave project files, snapshots, memory and settings untouched. Put evidence in a temporary folder outside the project.

1. Do S1. Walk the main journey as a new user at 390 and 1440 px and photograph each step.
2. Check in this order: does it work, can people finish the task, is it readable and reachable by keyboard, is it fast, is it distinctive.
3. Run the design check without `--save`: `python -B "{{STUDIO}}/library/effects.py" check --mode проверить --surface show`.
4. Score 0 to 10 with one line of evidence each: first impression, hierarchy, typography, color, motion, copy, states, accessibility, speed. A generic template look scores 4 or less for first impression.
5. Report findings by severity. Each one has a place (`file:line` or screen), how to see it, what it costs the user, the exact change and how to retest. For weak design name a catalog effect or a row from [design](../../references/design.md) that would fix it.

**Done when** every finding can be reproduced from the report, the top three are named and nothing in the project changed.
