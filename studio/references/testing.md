# Verification and independent critique

Run checks in the background with isolated test data. Inspect commands for side effects. Avoid payments, publishing, live writes and focus or input capture. An audit leaves code, snapshots, baselines and memory untouched. Keep test evidence separate and free of secrets or personal information.

## Establish the baseline

Record the route, state, fixture, environment, commands and existing failures. Map every affected screen to its applicable states — loading, empty, error, retry, success, disabled, hover, pressed and keyboard focus. Use the project's package manager and available format checks, lint, type checks, builds, unit tests and integration tests.

## Exercise the journey

- Assert the outcome after an action and again after reload. Cover cancellation, invalid input, repeated submission, slow responses, network failure and denied access. Inspect console and request failures.
- For web projects use headless Playwright with role and name locators. Wait for the expected state, fonts and images. Capture each screen and applicable state before and after under matching conditions. Compare at 320, 390, 768, 1366 and 1920 CSS px, immediately around breakpoints, with long labels and at 200% text size. Inspect sticky controls, scrolling and unreachable content.
- Traverse the path in both keyboard directions. Verify visible unobscured focus, labels, reading order, non-color cues and system reduced motion. Check [WCAG 2.2](https://www.w3.org/TR/WCAG22/) AA contrast of 4.5:1 for ordinary text and 3:1 for large text and essential graphical boundaries where applicable. Check the 24 × 24 CSS px minimum pointer target or document a valid exception. Use larger touch targets. Record screen-reader coverage separately from automated scans.

## Measure timing and input

Profile the same journey before and after. Separate cold and warm runs. Log device, refresh rate, engine, duration, repetitions and workload. At 60 Hz one interval is about 16.67 ms and at 120 Hz about 8.33 ms. Compare median and p95 frame intervals, missed frames, input latency, memory and available CPU/GPU measures. A still image cannot establish smoothness. Headless requestAnimationFrame timing describes the test environment. Verify physical presentation separately.

## Review and close

Review the screenshots and live path without the author's rationale. Can a user find the first step, avoid distractions and see the outcome? Does a new design differ structurally from previous ones? For an authorized independent review, supply the goal, frames and criteria.

Record each issue by screen, steps, impact and proposed fix. Prioritize blockers and data loss, then journey failures and visual defects. In an editing mode, fix the cause and rerun the original case, adjacent paths and final build. Reject regressions. If progress stops, identify the blocker. Report passed, failed and untested checks with reasons and the smallest next step for gaps. Retain commands, evidence and sanitized comparisons separately.

[Impeccable critique](https://github.com/pbakaus/impeccable) · [Playwright visual comparisons](https://playwright.dev/docs/test-snapshots).
