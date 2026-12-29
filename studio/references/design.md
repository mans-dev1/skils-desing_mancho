# Look and copy

One rule set for every screen. Commands are in [the shared steps](../workflow.md).

## Decide before drawing

1. Name the subject in physical terms: its material, light, place, tool or sound. A bakery has crust, flour and a clay oven. A clinic has daylight and quiet. Color, texture and motion come from there.
2. Name the one thing the visitor should remember. That is the signature element. It takes the largest area and the strongest catalog effect.
3. Draw two directions (S4) and test both on the same real content. Take away logo and color in your mind. If the layout still equals the last project, change the composition.
4. Write the winner into `DESIGN.md`:

```markdown
# Design
Idea: one sentence about the subject and the signature element.
Layout: grid, order of sections, what is large and what is small.
Color: bg, surface, ink, accent, on, second, with values and roles.
Type: display, text, numbers, with sizes.
Effects: place, catalog ID, trigger, still version.
Rejected: the other direction and why.
```

## Replace the default

These are the marks of a generated page. When you see the left side in your own work, do the right side.

| Default look | Do this instead |
|---|---|
| Purple to blue gradient, glowing blobs | One flat color field from the subject, or `flow-field`, `dither`, `noise-texture` in brand colors |
| Centered title, subtitle, two buttons | The subject fills the screen: photo, object, live data or type at 12vw. One action beside it |
| Three equal cards with icons | One large example and two small facts, a comparison table, or `card-stack` |
| Cards inside cards, a border around everything | Spacing and alignment first. A frame only where an item can be picked up or opened |
| Small uppercase label above each heading, 01 / 02 / 03 | Headings that say the thing itself |
| Pills and badges that repeat the text | One status, shown where it changes |
| Every section fades up | One entrance on the opening screen, then motion only where the user acts or scrolls |
| Emoji or mixed icon sets | One icon family with one stroke, or a drawn mark |
| Inter for everything at one weight | The drawn font pair, a real size jump of at least 4 to 1 between display and text |
| Gray text on gray | Ink on paper. Contrast 4.5:1 for text |
| Invented reviews, numbers, partner logos | Real evidence from the product, or an honest empty state |
| Stock photo of smiling people | The product, its making or its place. A drawn scene when no photo exists |

## Compose

- The opening screen shows subject, name and first action at 1280×800 without scrolling, with about 80 words or fewer.
- A full landing page has sections that differ in structure. Change width, density, background and reading direction between neighbors.
- On a `work` surface density is a feature. Align numbers by place value, keep filters visible, spend the accent color on the one state that needs attention.
- Test Cyrillic, long words, currency and 200% text. Put text over moving or photographic surfaces only with a backing that keeps contrast at the brightest frame.

## Write

Use the product's language. Name the result: "Save address", "Book Friday, 19:00". An error gives the cause and the next step. Remove commentary about the design, promises without proof and headings that repeat each other. Keep the user's data, authored text and required notices.

Longer reasoning lives in the local packs. Find it with `python -B "{{STUDIO}}/library/catalog.py" search "hallmark SKILL" --limit 3`, then `show ID --lines 120`. Useful repositories: `hallmark`, `impeccable`, `taste-skill`, `no-slop-design`. For outside references use [Refero](https://styles.refero.design/) or [Landingfolio](https://www.landingfolio.com/).
