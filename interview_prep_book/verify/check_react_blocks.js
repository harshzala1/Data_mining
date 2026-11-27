// Compiles every ```jsx block in Chapters 8 and 12 with esbuild, then renders the
// Chapter 12 components (Problems 26-30) with react-dom/server and checks the markup.
// Run: NODE_PATH=/tmp/reactcheck/node_modules node check_react_blocks.js
const fs = require("fs");
const path = require("path");
const esbuild = require("esbuild");
const React = require("react");
const { renderToStaticMarkup } = require("react-dom/server");

const CONTENT = path.resolve(__dirname, "..", "content");
const OUT = "/tmp/reactcheck/out";
fs.mkdirSync(OUT, { recursive: true });

function jsxBlocks(file) {
  const txt = fs.readFileSync(path.join(CONTENT, file), "utf8");
  const re = /```jsx\n([\s\S]*?)```/g;
  const out = [];
  let m;
  while ((m = re.exec(txt))) out.push(m[1]);
  return out;
}

let failures = 0;
function report(ok, label, detail) {
  if (!ok) failures++;
  console.log((ok ? "PASS " : "FAIL ") + label + (detail ? "\n      " + detail : ""));
}

// 1. Compile every jsx block in chapters 8 and 12
const files = ["08_react.md", "12_coding_problems.md"];
const built = {};
for (const f of files) {
  jsxBlocks(f).forEach((code, i) => {
    const src = path.join(OUT, f.replace(".md", "") + "_" + i + ".jsx");
    fs.writeFileSync(src, code);
    const dst = src.replace(/\.jsx$/, ".js");
    try {
      esbuild.buildSync({
        entryPoints: [src],
        bundle: true,
        format: "cjs",
        platform: "node",
        jsx: "automatic",
        external: ["react", "react-dom", "react/jsx-runtime"],
        outfile: dst,
        logLevel: "silent",
      });
      built[f + "#" + i] = require(dst);
      report(true, "compiles: " + f + " block " + i);
    } catch (e) {
      report(false, "compiles: " + f + " block " + i, String(e.message || e).slice(0, 300));
    }
  });
}

const r = (el) => renderToStaticMarkup(el);
const P = "12_coding_problems.md#";

// 2. Render Problems 26-30 and check output
const todo = built[P + 0];
const todoHtml = r(React.createElement(todo.default));
report(todoHtml.includes("Learn hooks") && todoHtml.includes("Build a form") &&
       /checked=""/.test(todoHtml) && todoHtml.includes("line-through"),
       "P26 todo list renders initial items, one checked and struck through", todoHtml.slice(0, 200));

const search = built[P + 1];
const products = [
  { id: 1, name: "Mouse" }, { id: 2, name: "Keyboard" }, { id: 3, name: "Monitor" },
];
const searchHtml = r(React.createElement(search.default, { products }));
report(["Mouse", "Keyboard", "Monitor"].every((n) => searchHtml.includes(n)),
       "P27 search renders every product when query is empty", searchHtml.slice(0, 200));
report(typeof search.useDebounce === "function", "P27 useDebounce is exported");

const signup = built[P + 2];
const signupHtml = r(React.createElement(signup.default, { onSubmit: () => {} }));
report(signupHtml.includes("Sign up") && !signupHtml.includes('role="alert"'),
       "P28 signup form renders with no errors before submit", signupHtml.slice(0, 200));

const list = built[P + 3];
const pl = [
  { id: 1, name: "Mouse", price: 499, inStock: true },
  { id: 2, name: "Keyboard", price: 899, inStock: false },
  { id: 3, name: "Cable", price: 149, inStock: true },
];
const listHtml = r(React.createElement(list.default, { products: pl }));
const order = ["Cable - Rs. 149", "Mouse - Rs. 499", "Keyboard - Rs. 899"];
const positions = order.map((t) => listHtml.indexOf(t));
report(positions.every((p) => p >= 0) && positions[0] < positions[1] && positions[1] < positions[2],
       "P29 product list sorted by price ascending by default", positions.join(","));

const counter = built[P + 4];
const counterHtml = r(React.createElement(counter.default));
report(counterHtml.includes("Count: 0"), "P30 counter renders Count: 0", counterHtml.slice(0, 120));
const red = counter.counterReducer;
report(red({ count: 10 }, { type: "increment" }).count === 10, "P30 reducer caps at 10");
report(red({ count: 0 }, { type: "decrement" }).count === 0, "P30 reducer floors at 0");
report(red({ count: 7 }, { type: "reset" }).count === 0, "P30 reset sets 0");
report(red({ count: 3 }, { type: "increment" }).count === 4, "P30 increment adds 1");

console.log(failures === 0 ? "ALL REACT BLOCK CHECKS PASSED" : failures + " REACT CHECK(S) FAILED");
process.exit(failures === 0 ? 0 : 1);
