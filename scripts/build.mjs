import { build } from "esbuild"
import { execFileSync } from "node:child_process"
import { readFileSync, writeFileSync } from "node:fs"

const root = "st-mancho/examples/"
const common = {
  bundle: true, minify: true, jsx: "automatic", format: "iife", target: "es2022",
  define: {"process.env.NODE_ENV": '"production"'}, legalComments: "inline"
}
await build({...common, entryPoints: [root+"Studio.tsx"], outfile: root+"studio.js"})
await build({...common, entryPoints: [root+"glass/Poster.tsx"], outfile: root+"glass/poster.js"})
execFileSync(process.execPath, [
  "node_modules/@tailwindcss/cli/dist/index.mjs", "-i", root+"glass/style.css",
  "-o", root+"glass/poster.css", "--minify"
], {stdio:"inherit"})
const packages = ["react","react-dom","scheduler","tailwindcss","@ui-sdk/core","@ui-sdk/react"]
let licenses = ""
for (const name of packages) {
  const dir = "node_modules/" + name + "/"
  const pkg = JSON.parse(readFileSync(dir+"package.json", "utf8"))
  licenses += name + " " + pkg.version + "\n" + readFileSync(dir+"LICENSE","utf8").trim() + "\n\n"
}
writeFileSync(root+"NOTICES.txt",licenses.trimEnd()+"\n")
