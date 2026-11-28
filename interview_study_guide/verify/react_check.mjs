// Compiles every ```jsx block in content/05_web_stack.md with esbuild and renders the
// components on the server (react-dom/server). Effects and browser events do not run here.
// Usage: REACT_DIR=/path/with/node_modules node verify/react_check.mjs
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const guideRoot = path.dirname(here);
const reactDir = process.env.REACT_DIR || "/tmp/reactcheck";
const require = createRequire(path.join(reactDir, "package.json"));
const esbuild = require("esbuild");
const { renderToStaticMarkup } = require("react-dom/server");
const React = require("react");

const md = fs.readFileSync(path.join(guideRoot, "content", "05_web_stack.md"), "utf8");
const blocks = [...md.matchAll(/```jsx\n([\s\S]*?)```/g)].map((m) => m[1]);
const genDir = path.join(reactDir, "gen");
fs.mkdirSync(genDir, { recursive: true });

// sample props for each named component in the guide
const samples = {
  Counter: {},
  Title: {},
  Cart: { items: [] },
  StudentList: { students: [{ id: 1, name: "Asha" }, { id: 2, name: "Ravi" }] },
  SearchBox: {},
};

// visible text: strip tags and React's comment markers between text nodes
const textOf = (html) => html.replace(/<!--.*?-->/g, "").replace(/<[^>]+>/g, "").trim();

let failures = 0;
let index = 0;
for (const src of blocks) {
  index += 1;
  const nameMatch = src.match(/function\s+([A-Z]\w*)\s*\(/);
  if (!nameMatch) {
    console.log(`JSX block ${index}: no component found, syntax-only`);
    esbuild.transformSync(src, { loader: "jsx", jsx: "automatic", format: "esm" });
    console.log(`JSX block ${index}: compiles`);
    continue;
  }
  const name = nameMatch[1];
  const body = /export\s+default/.test(src) ? src : `${src}\nexport default ${name};\n`;
  let compiled;
  try {
    compiled = esbuild.transformSync(body, { loader: "jsx", jsx: "automatic", format: "esm" }).code;
  } catch (err) {
    failures += 1;
    console.log(`JSX ${name}: COMPILE FAIL ${err.message.split("\n")[0]}`);
    continue;
  }
  const file = path.join(genDir, `block${index}.mjs`);
  fs.writeFileSync(file, compiled);
  const mod = await import(pathToFileURL(file).href);
  const props = samples[name] ?? {};
  const html = renderToStaticMarkup(React.createElement(mod.default, props));
  const text = textOf(html);
  console.log(`JSX ${name}: compiles, renders "${text}"`);
  const expectations = {
    Counter: (t) => t.includes("Clicked 0 times"),
    Cart: (t) => t === "0",
    StudentList: (t) => t.includes("Asha") && t.includes("Ravi"),
    SearchBox: (t) => t.includes("You typed:"),
    Title: (t) => t.includes("Add"),
  };
  if (expectations[name] && !expectations[name](text)) {
    failures += 1;
    console.log(`  EXPECTATION FAIL for ${name}`);
  }
}

// the "0 trap" is the claim in the guide: the array is empty, so `items.length && ...` renders 0
const cartText = textOf(renderToStaticMarkup(React.createElement(
  (await import(pathToFileURL(path.join(genDir, `block${blocks.findIndex((b) => /function Cart/.test(b)) + 1}.mjs`)).href)).default,
  { items: [] })));
console.log(`TRAP: items.length && ... with [] renders "${cartText}"`);
if (cartText !== "0") failures += 1;

console.log(`react blocks: ${blocks.length}, failures: ${failures}`);
process.exit(failures ? 1 : 0);
