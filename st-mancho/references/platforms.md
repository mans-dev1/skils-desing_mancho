# Platform behavior and data contracts

Keep the established stack and conventions. For a new project weigh available SDKs, maintainability, offline requirements, OS integration and startup cost. Favor semantic markup for simple sites. Choose a compatible framework for complex state. Share mobile code where native journeys and accessibility remain intact.

## Apply only the relevant platform rows

| Target | Design and implement | Verify |
|---|---|---|
| Web | Semantic reading order, labelled forms, deep links and back navigation. Public pages need a title, description, indexable content and reserved image dimensions. | Keyboard, zoom, reduced motion, slow network, direct links and browser history |
| Mobile web | Keep primary controls in easy reach. Account for safe-area insets, dynamic viewport height and on-screen keyboards. Provide touch equivalents to hover. | Sticky actions clear focused inputs, pinch zoom works and rotation retains values |
| Android | In Compose or Views, adapt to current window width. Use one pane on narrow windows and list plus detail when space permits. Use sp for text and aim for touch areas of at least 48 × 48 dp. Respect insets, Back and TalkBack. | Resize, split screen and state restoration. Build the requested debug APK variant via Gradle Wrapper. Test installation, launch and the target journey separately on an available emulator. |
| iOS and iPadOS | In SwiftUI or UIKit use native back navigation, safe areas, Dynamic Type and VoiceOver. Aim for touch areas of at least 44 × 44 pt. | Large type, swipe back, keyboard and Split View. Use a compatible Mac with Xcode for native build and simulator tests. |
| Desktop | Derive minimum window size from content. Provide a toolbar, shortcuts, context menus and visible focus. Respect system chrome and high contrast. | DPI at 100%, 125%, 150% and 200%, resizing, multiple displays when available, Tab, Escape, shortcuts, close and relaunch |

## When an action crosses the server boundary

Trace the control through routing, server-side authorization, validation, persistence and refreshed state. Prevent duplicate submissions. Test denied access, expired sessions, network errors, empty responses and conflicting writes. Preserve recoverable input on failure. Exercise the prior client against the revised contract where compatibility matters.

Use isolated data. Report the platform, build and journey separately. Distinguish a fixture from a live API and an emulated viewport from native execution.

[Android window adaptation](https://developer.android.com/develop/ui/compose/layouts/adaptive/use-window-size-classes) · [Android accessibility](https://developer.android.com/guide/topics/ui/accessibility/apps) · [Apple buttons](https://developer.apple.com/design/human-interface-guidelines/buttons) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/).
