# Studio library

The three clients share one library. Keep the existing ten shortcuts. A topic narrows the task, a UI category supplies a technique, and the selected mode limits what the agent may change. See [workflow](../workflow.md) and [topics 11–35](openai/README.md).

## Effects ready for use

[effects.json](effects.json) is the curated list. Each entry was exported, built, opened in Chrome and looked at. [gallery/index.html](gallery/index.html) shows all of them offline. `effects.py` has four commands: `list`, `pick --place hero text --surface show`, `get ID --to src/effects` and `check --mode анимации`. Studio's own framework-free modules are in `own`. [directions.json](directions.json) turns drawn directions into color tokens, fonts and effects.

To add an effect, verify its license and pack, add the entry and a demo in `gallery/demos.tsx`, rebuild, look at it live and with reduced motion, then run the checks. The first argument is any project that already has React, Motion and Tailwind v4 installed. It is only read. The second is a new empty folder.

```powershell
node "$S/library/gallery/build.mjs" "D:/path/to/react-project" "D:/temp/gallery-build" --publish
node "$S/library/gallery/check.mjs" "$S/library/gallery/index.html" "D:/temp/gallery-shots"
```

## Find only what you need

```powershell
$S = "{{STUDIO}}"
python -B "$S/studio.py" ui
python -B "$S/studio.py" route улучшить --guide 27 --ui 37 39
python -B "$S/library/catalog.py" search "magicui number-ticker" --limit 3
python -B "$S/library/catalog.py" show df53fb556f32 --start 1 --lines 25
```

The router returns the selected criteria from [ui.json](ui.json). Search by function, framework or repository. Confirm that the source matches the stack, props, state contract, browser targets and budget. Inspect the license file and the necessary imports before reuse. Preserve attribution. Never install or execute an entire archive.

## UI categories 36–43

| ID | Need | Source | First test |
|---|---|---|---|
| 36 | Highlight one state change | [Magic UI](https://github.com/magicuidesign/magicui) registry source | Keyboard action and static reduced-motion equivalent |
| 37 | Dialog, tabs, menu or popover | [Radix UI](https://github.com/radix-ui/primitives) | Escape, arrow keys and focus return |
| 38 | Reversible transitions, gesture or layout | [Motion](https://github.com/motiondivision/motion) | Interrupt and reverse during input |
| 39 | Local file selection | [React Dropzone](https://github.com/react-dropzone/react-dropzone) | Keyboard picker, drop and rejected type or size |
| 40 | Standard interactive data series | [Apache ECharts](https://github.com/apache/echarts) | Verify values, size change and disposal |
| 41 | Timed sequence or SVG choreography | [Anime.js](https://github.com/juliangarnier/anime) | Inspect intermediate and final states |
| 42 | Searchable actions | [cmdk](https://github.com/dip/cmdk) | Match results, empty list and keyboard execution |
| 43 | Theme control | [React Toggle Dark Mode](https://github.com/JoseRFelix/react-toggle-dark-mode) | Manual override and reload |

Keep a single owner for state, focus and each animated property. Use the project's existing equivalent if it meets the brief. Native mobile or desktop work uses platform primitives. A file picker needs an authorized transport to perform uploads. A switch needs a theme provider for persistence. A command palette needs application actions and access checks.

The shared lab contains exact npm dependencies. Source revisions and package releases are separate. For react-toggle-dark-mode 2.0.0, the published build imports @swc/helpers but omits it from dependencies. The lab pins 0.5.24. The declared dist/index.d.ts is absent in that distribution. Recheck before using a different release. Never copy all lab dependencies into a project.

## Provenance and storage

- original.json preserves supplied URL strings, including typos and redirects. Use the verified HTTPS owner in catalog.json. The original cmdk address resolves to dip/cmdk. Preserve both addresses on the same record.
- catalog.json records purpose, platform, revision, license evidence, source URL, status and checksum target. A page hash identifies a captured page. A lab hash refers to the installed package manifest. Check registry integrity in lab/package-lock.json as well.
- source-pack holds selected source files and notices in ZIP format. Binary assets, most build scripts and files over 350 KB are excluded. Fluent Blazor includes Core, Charts and selected examples. Magic UI includes the registry. File counts are not component counts.
- remote-tree contains paths and Git object identifiers. The show command requests only the chosen file at its pinned revision and verifies it. Check individual rights for review entries, including mixed-license collections. Keep restricted React Bits and Animate UI material out of redistributed packs.
- lab-present identifies locally installed packages. A source pack may also have lab packages. reference-only identifies a link, with no implied installation. Review commercial terms for Aseprite and Scrolltide. Use only authorized material.

## Mode 07 maintenance

1. Verify current integrity with `python -B "$S/library/catalog.py" verify`. Record versions and back up changed files. Apply the [guide update procedure](openai/README.md) separately for topics 11–35.
2. On an explicit library update use catalog.py with `update` for all catalog entries and candidate discovery, `update-ui` for just these eight sources, or `discover` to review new candidates without changing installed packs. Do not refresh unrelated resources. Only the updates and remote file lookup require network access. Keep existing project dependencies and global preferences unchanged.
3. Before adopting candidates review the official source, license, supported platforms, component quality, maintenance, accessibility, size, duplication and actual benefit. Candidates are not installed automatically. Registry updates do not upgrade the npm lab. Review package provenance, install behavior, metadata and lockfile differences separately.
4. Verify the resulting catalog and read a sample. Run `python -B checks/run.py` from the Studio root. It covers the router, guides, UI, effects, versions, menu and catalog. The menu and lab checks need `npm ci --ignore-scripts` in `lab` and Google Chrome. A changed Magic UI sample requires source review before accepting a new test hash. Check each client after entry changes.
5. On regression, verify the previous catalog and use catalog.py with `rollback` to swap the two validated indexes. This leaves projects, memory, packages and guides untouched. Restore other changed files from their verified backups where necessary. Repeat the failed checks. Report installed, retained, inaccessible and untested resources separately.
