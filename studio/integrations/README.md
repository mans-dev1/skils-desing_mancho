# Shared integration guide

Use the smallest available tool for the task and check that it works in the current session. Start tools on demand and keep no background service.

| Task | Use | Evidence |
|---|---|---|
| Files, build and tests | File access and local commands | Outputs and exit codes |
| Web interaction | [Playwright MCP](https://github.com/microsoft/playwright-mcp) or the browser of the client | Behavior and states at the target sizes |
| Modeling | [Blender](https://www.blender.org/download/) in a new headless scene | Mesh count, dimensions, export and reopening |
| Design source | [Figma](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) with an authorized frame | Access to the actual frame, variants and tokens |
| Docs and code | [Context7](https://github.com/upstash/context7) or official docs | Owner, version and usage rights |

Never take over the user's mouse, keyboard or clipboard. Stop on denial or sign-in. Never transfer private data or change client permissions to enable testing.
