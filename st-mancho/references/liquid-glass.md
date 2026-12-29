# Liquid Glass · 44

React 19, Tailwind CSS 4. Check the target first. For a compatible project use the included [kit](../components/liquid-glass) and [MIT notice](../components/liquid-glass/LICENSE) unchanged. The [guide](glass/guide.md), [layout recipes](glass/layout.md) and [component API](glass/components.md) are bundled. Treat examples as references. Do not execute an upstream installer when copying the local kit.

1. Inspect the target's existing components, versions, path aliases and dependencies. If an incompatible framework is in use, keep its native controls and discuss the trade-off. Never overwrite an existing kit without comparing versions.
2. Copy `components/liquid-glass/`, including its license and internal relative imports, into the app's source components folder. Keep the scanned source inside Tailwind's content paths. Use the app's existing package manager for approved dependencies. With npm the pinned command is `npm install --save-exact @ui-sdk/core@0.1.0-beta.13 @ui-sdk/react@0.1.0-beta.13`. The installer itself downloads no dependencies.
3. Select by behavior. Import `GlassButton`, `GlassTabs` and `GlassCard` from the index. Use specific paths such as `./components/liquid-glass/glass-dialog` or `./components/liquid-glass/controls/Switch` for the remaining controls. Check the actual exported name and the documented client boundary.
4. Match a 40 or 48 px row by size props. Place separate controls at least 8 px apart. Use one consistent surface, restrained panels and a visual backdrop. Let the kit handle reduced motion and WebGL2 fallback. Test both with the actual controls. For an asynchronous action return the real promise and check failure. Verify Escape, focus return and readable labels.
5. Run type checks and test the changed journey. The [poster demo](../examples/glass/Poster.tsx) shows tabs and a real SVG download. Replace its fictional illustration with the target product content.

Source revision [64e8148](https://github.com/bilalgursen/liquid-glass/tree/64e81488d06060c6e5d3a4625a25d8fcf31afc0b). Retain embedded third-party notices when redistributing the code.
