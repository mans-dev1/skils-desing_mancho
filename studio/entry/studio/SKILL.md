---
name: studio
description: "Студия по команде /studio или $studio. Без текста — полный редизайн. Опишите задачу своими словами или выберите режим, тему 11–35 и категорию интерфейса 36–43."
---

# Studio

One request, one mode, a finished result with proof. The installation is `{{STUDIO}}`. Open links from there, for example `{{STUDIO}}/workflow.md` and `{{STUDIO}}/entry/studio-02/SKILL.md`. Never edit it as the target of a design task.

## 1. Pick the mode

| Token | File to follow | The user wants |
|---|---|---|
| none or `редизайн` | this file, section 2 | A new look for the whole app |
| `улучшить` | [02](../studio-02/SKILL.md) | The same product, visibly better |
| `исправить` | [03](../studio-03/SKILL.md) | A bug gone |
| `анимации` | [04](../studio-04/SKILL.md) | Motion, effects, response |
| `ускорить` | [05](../studio-05/SKILL.md) | Faster, same look |
| `проверить` | [06](../studio-06/SKILL.md) | A report, no edits |
| `обновить` | [07](../studio-07/SKILL.md) | Studio's own library refreshed |
| `создать` | [08](../studio-08/SKILL.md) | A new product |
| `своё` or free text | [09](../studio-09/SKILL.md) | Something else in their own words |
| `вернуть` | [10](../studio-10/SKILL.md) | The previous version back |

Read that file in full and [the shared steps](../../workflow.md) it refers to as S1 to S6. If the user only asks for the menu, show these modes in their language and stop. For audits, updates and restores stay inside their file.

Optional topics 11–35 and UI categories 36–43 come from `python -B "{{STUDIO}}/studio.py" route улучшить --guide 27 --ui 39`. Use them when the user names a number or the task clearly matches a title from `topics` or `ui`.

## 2. Mode 01, full redesign

Deliver every screen in a new visual language with the same behavior, routes, data and required notices.

1. Do S1. List all screens and hidden states: dialogs, empty, loading, error, mobile. Take screenshots of the current look.
2. Do S2 for the files you will change.
3. Do S4. Write the chosen direction into `DESIGN.md`: idea in one sentence, layout, color tokens, fonts, effects by place, the rejected direction and why.
4. Do S3 for at least three places. The opening screen gets the strongest effect. Build that screen first and look at it before continuing.
5. Carry the tokens and one motion character through every listed screen and state.
6. Do S5 with `--mode редизайн`, then S6.

**Done when** each listed screen is changed and photographed, the old journey still works, the check passes and at least three catalog effects are in use on a `show` surface or one on `work`.

## Shortcuts that ruin the result

| Thought | What to do |
|---|---|
| "I looked at the component site and wrote a simpler version" | Export the real source with `get`. A hand-made fade is the default look the user is paying to avoid. |
| "CSS hover is enough here" | Correct for ordinary controls. The places picked in S3 still need their effect. |
| "New colors and rounded cards make it a redesign" | Change composition, scale and the way content is shown. |
| "The check passed, so it looks good" | The check cannot see. Open the screen and look. |
| "The effect did not work, I removed it" | Pick the next candidate for that place. |
