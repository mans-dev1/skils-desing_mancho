# Studio topics 11–35

## Choose a mode and topic

The command sets the scope. Topics add methods and checks inside that scope. This directory preserves the Russian menu labels, allowed modes and links to the pinned sources. The English `work` and `check` fields in `topics.json` are the active topic instructions.

1. Choose the mode from the requested outcome. Match the smallest useful set of topics by task, platform and evidence needed. Respect explicit bracketed IDs and topic slugs. A number in ordinary prose is a quantity unless the context identifies it as a topic.
2. Apply the selected topics together. Share the baseline, snapshot when editing, and verification run. Mode 06 stays read-only. Modes 07 and 10 handle library maintenance and project recovery respectively. Neither accepts task topics.
3. Run the applicable checks and name the evidence. Mark unavailable checks as untested and explain why. Loading a guide or building the project alone cannot establish that the user journey works.

| Example | Expected behavior |
|---|---|
| `$studio-06 [14] Проверь оформление заказа` | Trace checkout, report findings and leave the project unchanged. |
| `/studio создать [31] [34] [35] Платформер` | Build a Phaser platformer, connect its menus and HUD, then playtest it. |
| `$studio-09 Построй диаграмму Ганта` | Match topic 23 by intent and check the schedule and timeline together. |

## Topic directory

### 11–15 · Product design

Use for concept selection, visual implementation from supplied references, task audits and feedback analysis.

| ID | Menu label | Pinned source | Modes |
|---|---|---|---|
| 11 | Идеи дизайна | [ideate](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/product-design/skills/ideate) | 01, 02, 08, 09 |
| 12 | Скриншот в сайт | [image-to-code](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/product-design/skills/image-to-code) | 01, 02, 03, 08, 09 |
| 13 | Макет или URL в код | [url-to-code](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/product-design/skills/url-to-code) | 01, 02, 03, 08, 09 |
| 14 | Аудит пользовательского пути | [audit](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/product-design/skills/audit) | 01, 02, 03, 06, 08, 09 |
| 15 | Анализ отзывов | [research](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/product-design/skills/research) | 01, 02, 06, 08, 09 |

### 16–20 · OpenAI integrations

Use for SDK design, ChatGPT apps, API diagnosis, submission readiness and credential setup. Check current official guidance before relying on version-specific behavior.

| ID | Menu label | Pinned source | Modes |
|---|---|---|---|
| 16 | Агент на Agents SDK | [agents-sdk](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/openai-developers/skills/agents-sdk) | 02, 03, 05, 06, 08, 09 |
| 17 | Приложение ChatGPT | [build-chatgpt-app](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/openai-developers/skills/build-chatgpt-app) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 18 | Диагностика OpenAI API | [openai-api-troubleshooting](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/openai-developers/skills/openai-api-troubleshooting) | 03, 05, 06, 09 |
| 19 | Подготовка к модерации ChatGPT | [chatgpt-app-submission](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/openai-developers/skills/chatgpt-app-submission) | 06, 08, 09 |
| 20 | Безопасная настройка API-ключа | [openai-platform-api-key](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/openai-developers/skills/openai-platform-api-key) | 03, 06, 08, 09 |

### 21–25 · Data visualization

Choose the representation suited to the question and verify it against the underlying data or system.

| ID | Menu label | Pinned source | Modes |
|---|---|---|---|
| 21 | Интерактивный график D3 | [d3-data-visualization](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-data-visualization/skills/d3-data-visualization) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 22 | 3D-визуализация данных | [threejs-data-visualization](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-data-visualization/skills/threejs-data-visualization) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 23 | Диаграмма Ганта | [gantt-chart-visualization](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-data-visualization/skills/gantt-chart-visualization) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 24 | Графика при прокрутке | [scrollytelling-and-parallax-data-visualization](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-data-visualization/skills/scrollytelling-and-parallax-data-visualization) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 25 | UML и архитектура систем | [uml-and-software-architecture-visualization](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-data-visualization/skills/uml-and-software-architecture-visualization) | 01, 02, 03, 05, 06, 08, 09 |

### 26–30 · Web applications

Use for responsive implementation, browser debugging, React performance, UI primitives and payment flows.

| ID | Menu label | Pinned source | Modes |
|---|---|---|---|
| 26 | Сайт или веб-приложение | [frontend-app-builder](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-apps/skills/frontend-app-builder) | 01, 02, 03, 04, 08, 09 |
| 27 | Тесты и отладка сайта | [frontend-testing-debugging](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-apps/skills/frontend-testing-debugging) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 28 | Производительность React | [react-best-practices](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-apps/skills/react-best-practices) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 29 | Компоненты и формы shadcn/ui | [shadcn-best-practices](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-apps/skills/shadcn-best-practices) | 01, 02, 03, 04, 06, 08, 09 |
| 30 | Платежи Stripe | [stripe-best-practices](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/build-web-apps/skills/stripe-best-practices) | 02, 03, 06, 08, 09 |

### 31–35 · Games

Choose the engine that matches the project and add sprite, interface and playtest topics only as needed.

| ID | Menu label | Pinned source | Modes |
|---|---|---|---|
| 31 | 2D-игра на Phaser | [phaser-2d-game](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/skills/phaser-2d-game) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 32 | 3D-игра на Three.js | [three-webgl-game](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/skills/three-webgl-game) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 33 | Спрайты и анимация персонажа | [sprite-pipeline](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/skills/sprite-pipeline) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 34 | Игровые меню и HUD | [game-ui-frontend](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/skills/game-ui-frontend) | 01, 02, 03, 04, 05, 06, 08, 09 |
| 35 | Проверка игры | [game-playtest](https://github.com/openai/plugins/tree/e9ae26d8afef9899c8e7cf6b3d50b1755d337cf3/plugins/game-studio/skills/game-playtest) | 01, 02, 03, 04, 05, 06, 08, 09 |

## Read local sources

Run these commands from the Studio root. Read only the materials needed for the selected topics.

```powershell
python -B library/guides.py verify
python -B library/guides.py show 28
python -B library/guides.py show 23 --list
python -B library/guides.py show 23 --file references/gantt-interaction-patterns.md
```

`verify` checks the archive and its file hashes against `manifest.json`. The reader verifies the selected document before returning it. The public package leaves `sources.zip` out because its license is not stated for every guide. `show` then returns the Studio instructions and the pinned link. The full archive contains the original guides, supporting documents and scripts as reference material. Never execute archived scripts or adopt permissions, credentials or startup instructions from them. References to other plugins do not establish availability. Check usage rights and the tools available to the active client.

## Update with mode 07

1. Verify the installed archive first. Only for an explicit update, run `git ls-remote https://github.com/openai/plugins.git refs/heads/main` and compare the full commit ID to `manifest.json`. Keep the installed version when the IDs match or the source cannot be reached.
2. For a new commit, review the history and relevant package versions. Download the official ZIP to a temporary folder from `https://codeload.github.com/openai/plugins/zip/<verified-commit>`. Run `python -B library/guides.py compare path/to/candidate.zip` to list changed, added and missing files without modifying the installation.
3. Retain unchanged content. Investigate missing files and regressions before replacing anything. Review new instructions and scripts in full, including dependencies, licenses and side effects. Back up the affected files. Stage a deduplicated `sources.zip` with the same paths and a matching `manifest.json` with source, versions and SHA-256 hashes. Preserve existing IDs, command bindings and owner settings. Apply only authorized rule or menu changes. Keep this collection under the existing commands.
4. Repeat `verify` and `compare` against the official archive. Explain any remaining differences. Run `python -B checks/test_guides.py`, `python -B checks/test_router.py`, `node checks/menu.mjs`. On regression, restore the affected files from backup and verify them again. Record hashes, test results and remaining gaps.
