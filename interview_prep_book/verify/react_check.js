// Checks the React rendering claims made in Chapter 8 and the React tricky questions in Chapter 11.
// Run with: NODE_PATH=<dir containing node_modules with react@19 and react-dom@19> node react_check.js
const React = require("react");
const { renderToStaticMarkup } = require("react-dom/server");
const h = React.createElement;

const results = [];
function check(label, actual, expected) {
  const ok = actual === expected;
  results.push(ok);
  console.log((ok ? "PASS " : "FAIL ") + label + "\n      actual:   " + actual + "\n      expected: " + expected);
}

// T46: count && <p>...</p> with count = 0 renders the number 0
const count = 0;
check("T46 {count && <p>} with count = 0",
  renderToStaticMarkup(h("div", null, count && h("p", null, "Items found"))),
  "<div>0</div>");

// T47: an array of numbers renders items side by side
check("T47 {[1, 2, 3]}",
  renderToStaticMarkup(h("div", null, [1, 2, 3])),
  "<div>123</div>");

// Chapter 8 claim: false, null, undefined and true render nothing
check("Ch8 false, null, undefined, true render nothing",
  renderToStaticMarkup(h("div", null, false, null, undefined, true)),
  "<div></div>");

// Chapter 8 claim: a conditional with a boolean renders the element
check("Ch8 count > 0 && <p> renders nothing when false",
  renderToStaticMarkup(h("div", null, 0 > 0 && h("p", null, "x"))),
  "<div></div>");

console.log(results.every(Boolean) ? "ALL REACT CHECKS PASSED" : "SOME REACT CHECKS FAILED");
