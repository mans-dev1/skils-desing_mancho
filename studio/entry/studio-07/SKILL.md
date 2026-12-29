---
name: studio-07
description: "Студия · Обновить библиотеку. Обновить общие ресурсы трёх приложений. Только при явном выборе."
---

# Studio 07

This is «/studio обновить» plus the user's brief. S1 to S6 are in [the shared steps](../../workflow.md). Read them before you start. The installation is `{{STUDIO}}`. Open links from there, for example `{{STUDIO}}/workflow.md`.

Only the shared library changes. A task marker [11]–[43] conflicts with this mode, so ask which one is meant.

1. Read [library maintenance](../../library/README.md). Back up the files that will change to `{{STUDIO}}-backups/`.
2. Verify the present state: `python -B "{{STUDIO}}/library/catalog.py" verify` and `python -B "{{STUDIO}}/checks/run.py"`.
3. Run `update-ui` for the eight selected sources, `update` for everything or `discover` for new candidates, as asked. Network access is limited to this step.
4. Rebuild the gallery and open every effect. Look at the pictures. Remove an effect that broke, looks weak or repeats another. Add a new one only after seeing it work.
5. Run `checks/run.py` again. On regression use `catalog.py rollback` and restore the backup.

**Done when** the report lists changed, kept and unreachable sources, every catalog effect still opens and all checks pass.
