---
name: studio-10
description: "Студия · Вернуть версию. Проверить конфликты и отменить последнюю правку Студии. Только при явном выборе."
---

# Studio 10

This is «/studio вернуть» plus the user's brief. S1 to S6 are in [the shared steps](../../workflow.md). Read them before you start. The installation is `{{STUDIO}}`. Open links from there, for example `{{STUDIO}}/workflow.md`.

Return the selected project to the state before the last Studio change. A task marker [11]–[43] conflicts with this mode, so ask which one is meant.

1. Read [recovery](../../versions/README.md). Stand in the root of the project that should be restored.
2. Run `python -B "{{STUDIO}}/versions/snapshot.py" status`. Tell the user the snapshot, its files and that newer edits in them would be undone.
3. Run `restore` without flags. This is a preview. Stop on a conflict and name the file that changed since.
4. A clear restore request with a clean preview is enough permission for `restore --apply`. Otherwise ask.
5. Run `status`, rebuild and repeat the affected journey. Files that were removed stay in the archive and can be copied with `recover`.

**Done when** the preview was clean, the files match the snapshot, the project builds and the user knows how to get the undone version back.
