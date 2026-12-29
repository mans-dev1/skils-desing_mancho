# Game scenes and interface

Define one repeatable action, its visible consequence, a win or end condition and the path to retry. Build a playable sequence from launch through restart. Validate controls before adding detailed art. Use original designs and authorized assets.

## Choose the runtime and assets

- Consider Phaser for browser 2D. For spatial scenes use [3D guidance](3d.md). Use Vite for compatible development and builds. Add Electron only when the brief requires a desktop shell. Publishing through Butler requires explicit authorization.
- In Pixelorama or available Aseprite, anchor sprite frames consistently. Check silhouettes and pixel scale. In Tiled or LDtk, separate visible layers, collisions, spawns and triggers. Verify the goal is reachable and spawn points clear walls.

## Keep state and timing predictable

1. Separate loading, play, HUD, pause and results. Map input to canvas coordinates after scaling or resizing. Keep hazards visible around the HUD. Convey critical events through two cues, with a visible cue that survives mute. Support keyboard and touch for pause and retry.
2. Choose one physics system. Prefer built-in physics for simple arcade behavior, Matter.js for complex 2D constraints or Rapier for spatial dynamics. Use a fixed simulation step, cap catch-up and interpolate rendering. Respect any engine-owned step. Clear accumulated time on resume.
3. Separate observation, pursuit, attack and recovery. Use a state machine for complex transitions. Recalculate grid routes on target or obstacle changes. Give unreachable targets a safe fallback. Test transition boundaries and blocked paths.
4. Synchronize contact, bounded pooled particles and an original short sound. Start audio after user interaction and preserve mute. Consider Howler for spatial audio or jsfxr for original retro effects. Suppress camera shake with reduced motion.

## Verify and hand off

Play through success, loss, restart, focus loss, pause and resume. Compare game speed at different rendering rates. Repeat restarts and check for duplicate handlers, audio overlap and growing object counts. Record the build, level, input method, reproduction sequence and observed result. Include the random seed if available.

[Phaser scenes](https://docs.phaser.io/phaser/concepts/scenes) · [Tiled](https://doc.mapeditor.org/en/stable/manual/introduction/) · [Rapier](https://rapier.rs/docs/user_guides/javascript/getting_started_js/) · [Howler](https://howlerjs.com/).
