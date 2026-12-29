---
name: studio-03
description: "Студия · Исправить ошибки. Найти причину, исправить и перепроверить. Только при явном выборе."
---

# Studio 03

This is «/studio исправить» plus the user's brief. S1 to S6 are in [the shared steps](../../workflow.md). Read them before you start. The installation is `{{STUDIO}}`. Open links from there, for example `{{STUDIO}}/workflow.md`.

Find the cause and fix it once. Design stays as it is.

1. Do S1. Reproduce the fault and write the exact steps, input and wrong output. If it does not reproduce, collect console, network and state evidence before touching code.
2. Trace back from the symptom to the first wrong value. Name the cause in one sentence. Search for every other caller of that code.
3. Do S2. Add a test or script that fails for this reason, and watch it fail.
4. Change the smallest place that removes the cause for all callers.
5. Run the failing case, the neighboring case and the project's build. After two failed attempts stop guessing and gather new evidence.
6. Do S6. Name the cause, the fix and the test.

**Done when** the same steps that failed now pass, the new test fails without the fix and a neighboring path still works.
