# Components, spacing and assets

## Select the smallest compatible component

Start with the closest project component. Compare its data contract, states, language, platform, version, accessibility and load cost. For a gap, search library/catalog.json and inspect the relevant entry in [library/ui.json](../library/ui.json). Verify provenance, code, license, attribution and limits. Preserve required notices. Exclude paid, private or unclear material from imports unless the required rights and access are confirmed.

Adapt the structure, data bindings, typography, colors, spacing and focus behavior. Import only the parts used. On native platforms implement the pattern with native controls. Avoid adding a second framework for one interaction.

## Correct spacing by symptom

Set container edges and alignment axes first. Use the project's spacing scale. If missing, try 4, 8, 12, 16, 24, 32, 48 and 64 logical units. Start forms with 4–8 between label and field, 12–16 between fields and 24–32 between groups.

| Symptom | First change | Confirm |
|---|---|---|
| Label appears attached to the next field | Reduce the inner gap or increase the outer gap by one step | Long errors still belong to the right input |
| Narrow layout clips actions | Wrap the group and shrink outer gutters | Tap areas and focus rings remain intact |
| Too few rows fit | Remove repeated headings and nested frames before tightening rows | Zoom and long values retain readable alignment |

## Match behavior to the task

- **Tables and charts.** Put common units in headings. Align labels to the reading edge and numbers by place value. Expose sort direction and keyboard controls. Preserve filters and scroll on return. Distinguish no data, no matches and load failure. Provide readable values alongside charts.
- **Dialogs and commands.** Keep frequent actions visible. Name the dialog, set meaningful initial focus, contain Tab in a modal, close with Escape and return focus. Prefer the safe exit for destructive decisions. A command palette must respect disabled actions and permissions.
- **Uploads and themes.** Pair drag and drop with a keyboard file picker. Explain rejected files individually. Check the theme on initial load, reload and system changes. Name icon buttons, hide decorative icons from assistive technology and pair color with text or shape.
- **Imagery.** Use original, owner-provided or licensed assets. Preserve rights information and masters. Check anatomy, framing, light, scale and readability across crops. Reserve dimensions, describe informative images and maintain consistent icon geometry and stroke. Omit filler images, unrelated logos and emoji substitutes.

Hand off the source, version, adaptations, attribution and state tests with the affected component.

[Tables](https://github.com/LeoStehlik/no-slop-ui) · [Navigation](https://www.navbar.gallery/) · [Actions](https://www.cta.gallery/) · [Dialogs](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/) · [AffectUI](https://github.com/flohoeller/affectui) · [Animate UI](https://animate-ui.com/) · [Motion Primitives](https://github.com/ibelick/motion-primitives) · [Cult UI](https://github.com/nolly-studio/cult-ui) · [React Bits](https://reactbits.dev/) · [Aceternity](https://ui.aceternity.com/) · [Libraries.dev](https://libraries.dev/)

Treat links as references. Check actual local availability before use.
