# Implementation conventions

First inspect package.json, the nearest components and one neighboring working page. Preserve the stack, router, module conventions, translated strings, real data, IDs and control semantics. Keep an existing JS area in JS and a TS area in TS. For new React examples prefer TypeScript, double quotes, two spaces, named props interfaces and a default function component. Keep logic local and readable.

- Use existing design tokens and components. For Tailwind and shadcn/ui inspect the actual version. Base UI composition may use `render` where Radix uses `asChild`. In MUI use the established theme and `sx`. Do not install a second UI system to restyle one field.
- Use stable entity IDs as keys and for selections, links and updates. Derive filtered lists during rendering. Keep local toggles in component state and shareable filters in the URL when appropriate. Cancel obsolete requests, timers and subscriptions.
- Match the project's form and validation tools. Preserve entered data on failure, associate errors with fields, announce pending work and prevent duplicate submissions. Close a dialog after confirmed success. Verify persisted state after reload. Keep secrets and privileged operations on the server.
- Keep visible labels, useful alt text and an accessible name for each icon button. Use the existing icon library. Inspect its exports before importing. Reserve image dimensions and check the crop at each breakpoint.
- With a screenshot or Figma source, align typography, widths, spacing, imagery, states and breakpoints against the same viewport. Record approximations. Never call a guessed dimension a measurement.
- Inspect actual network responses when permitted. Exercise loading, no data, no matches, error, recovery and normal content. Never mask a failed API with invented records.
