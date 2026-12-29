# Studio workflow · ST Mancho

Run from the target project's directory, keeping S as the resolved directory of this skill. Check the target's own instructions, Git status and application entry points first. Keep unrelated work intact. Match the intent in the user's language. A bracketed number is a topic or UI category. An ordinary number is content.

| Mode | Keyword | Scope and required evidence |
|---|---|---|
| 01 · Редизайн | redesign | Inventory all journeys and hidden states. Compare two compositions on identical data, rebuild the chosen direction, verify parity and capture before/after. |
| 02 · Улучшить | improve | Preserve identity. Remove an observed obstacle and compare the same path. |
| 03 · Исправить | fix | Reproduce the defect, patch the cause and test the failure and a neighboring case. |
| 04 · Анимации | motion | Identify trigger and final state. Check interruption, reversal, teardown and reduced motion. |
| 05 · Ускорить | optimize | Measure a real bottleneck. Compare matched runs, visuals and responsiveness. |
| 06 · Проверить | audit | Read only. Give severity, evidence, impact, remediation and retest for each finding. No writes, updates, memory or snapshots. |
| 07 · Обновить | update | Only this kit. Verify local changes and origin first. With an explicit update request, fast-forward a clean trusted checkout and recheck links and samples. Never update the user's app in this mode. |
| 08 · Создать | create | Use the smallest compatible stack. Implement the journey end to end and test failure, retry and success. |
| 09 · Своё | custom | The brief determines the scope and acceptance test. An ideas-only request stops at concepts. |
| 10 · Вернуть | restore | Follow [recovery](versions/README.md) for one explicitly requested snapshot. Stop on conflicts. No redesign. |

For update and restore stop after the dedicated operation. Treat “update the design” and “restore the button” as scoped project requests, never as permission to install or roll back.

## Pick a recipe

Use fixed arguments, with quotes around paths. On macOS replace `python` with `python3`. Use `menu.html` for a visual command builder, or run these read-only commands from the app.

```text
python -B "<S>/studio.py" menu
python -B "<S>/studio.py" topics
python -B "<S>/studio.py" ui
python -B "<S>/studio.py" route improve --guide 26 29 --ui 37
python -B "<S>/studio.py" route audit --guide 14 --ui 44
python -B "<S>/studio.py" search button
python -B "<S>/studio.py" ideas dashboard
```

[Topics 11–35](library/topics.json) group design, OpenAI integrations, visualization, web and games. Use the relevant local work and check fields. Follow a source link only if needed and permitted. [UI 36–44](library/ui.json) covers accents, primitives, transitions, files, charts, timed SVG, commands, themes and glass. A route selects advice, never an installation. Prefer the app's equivalent. The [catalog](library/catalog.json) indexes sources by purpose and platform. A listing grants no redistribution rights. Verify licensing before adopting third-party material.

## Work on the real screen

- Read [platforms](references/platforms.md), then [motion](references/motion.md), [3D](references/3d.md) or [games](references/games.md) only when relevant. Inspect real API shapes and preserve the project language, package manager, components and stable IDs. For [React](references/frontend.md) inspect the project's source before picking imports.
- For new concepts, `ideas` accepts `dashboard`, `mobile`, `brand`, `desktop`, `game` or `app`. Compare layout, palette, type, surfaces, imagery, motion and interaction. Consider an editorial and a task-first arrangement. Test the primary action on real content. Reject unsuitable combinations. Keep working notes out of the product. Put durable design tokens in the existing design system.
- Before editing, isolate a clean work area or use [scoped snapshots](versions/README.md) for eligible files. Keep drafts and credentials out. No bulk reset. Do not save personal data or preferences without a specific request. For opt-in preference storage, `rules` reads local preferences and `remember` accepts a short anonymous rule and `--key`. For opt-in design history use `accept` with the returned kind, `--seed`, `--pick` (1 or 2), and `--key` equal to the returned revision. These writes stay under `memory/`.
- Test a real path, including keyboard access, retry, long copy, reduced motion and narrow widths. Check saved files and the final diff. State what passed, what failed and what remains untested. Use labeled fixtures only in examples. Never present them as production data.

## Package maintenance

Use `git -C "<S>/.." status --short` and verify that origin is `https://github.com/mans-dev1/skils-desing_mancho.git` on main. For a clean installation with an approved update, record the old commit, use `git -C "<S>/.." pull --ff-only`, inspect the changes, then `python -B "<S>/../install.py" check`. Leave a dirty checkout, a fork, or an archive intact. No background updates.
