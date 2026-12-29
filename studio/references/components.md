# Components, spacing and assets

## Where a component comes from

| What you need | Take it from |
|---|---|
| The memorable part: opening, scroll, card, main button, transition, moving data | [Effects catalog](../workflow.md), S3 |
| Real glass with refraction: buttons, tabs, menus, sliders, dialogs | [Liquid Glass](liquid-glass.md), React 19 and Tailwind v4. Only where glass suits the subject |
| Behavior: dialog, menu, tabs, combobox, file picker, chart, command search | The project's own component. If there is none, UI categories 36–43 |
| Ordinary button, field, label, table cell | The project's own component, styled with the direction's tokens. Adding a library for it brings nothing |
| Native controls | The platform's toolkit, see [platforms](platforms.md) |

An effect sits on top of correct behavior: the button remains a `button`, the dialog keeps focus, the list stays readable without the animation. Before use check data, states, language, version, license and weight. Keep the notices that `get` writes.

## States every component needs

Default, hover, pressed, keyboard focus, disabled, loading, empty, error, success. Design the empty and error states with the same care as the full one. Users meet them first.

## Spacing

Set container edges and alignment first. Use the project's scale, or 4, 8, 12, 16, 24, 32, 48, 64, 96. In forms 4–8 between label and field, 12–16 between fields, 24–32 between groups.

| Symptom | First change | Confirm |
|---|---|---|
| Label belongs to the wrong field | Shrink the inner gap or widen the outer one by a step | Long errors still sit with their input |
| Narrow screen clips actions | Wrap the group, reduce outer margins | Touch areas and focus rings are whole |
| Too few rows fit | Remove repeated headings and nested frames | Long values stay aligned |
| Everything looks equally important | Double the space around one item, halve it inside groups | The eye lands on the main item first |

## Behavior by type

- **Tables and charts.** Units in the heading, numbers aligned by place value, sort direction visible, filters and scroll kept on return. Tell apart no data, no matches and failed loading. Give values in text beside a chart.
- **Dialogs and commands.** Name, first focus, Tab stays inside, Escape closes, focus returns. The safe choice is the easy one for destructive actions.
- **Uploads and themes.** Drag and drop plus a keyboard picker, a reason for each rejected file. Check the theme on first load, reload and system change.
- **Images.** Own, supplied or licensed. Reserve the size, describe informative ones, check the crop at 390 px. Without a photo draw a scene in SVG, as the gallery does, or use the subject's real data.

References: [Dialog pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) · [Navigation](https://www.navbar.gallery/) · [React Bits](https://reactbits.dev/) and [Aceternity](https://ui.aceternity.com/) for looking only. Check their licenses before copying.
