# Chapter 8: React.js

React is a JavaScript library for building user interfaces out of **components**: small, reusable functions that receive data and return a description of what to display. It was created at Facebook and is maintained by Meta and open-source contributors. React itself focuses on the view layer; routing, data fetching and global state are usually added with other libraries. Fresher interviews focus on components, props and state, hooks, rendering behaviour and the common mistakes around them. The examples below use function components and hooks, as in React 18 and 19.

## 8.1 Components, JSX and props

A component is a function that returns JSX. **JSX** looks like HTML but compiles to `React.createElement` calls (or the newer JSX runtime functions), so it is ordinary JavaScript with markup syntax. Expressions go inside curly braces.

**Props** are read-only inputs passed from parent to child. A component must never modify its own props. Props flow in one direction, from parent to child, which makes data easy to trace.

```jsx
function ProductCard({ name, price, inStock }) {
  return (
    <article className="card">
      <h3>{name}</h3>
      <p>Rs. {price}</p>
      {inStock ? <button>Add to cart</button> : <span>Sold out</span>}
    </article>
  );
}

// Usage: <ProductCard name="Keyboard" price={899} inStock={true} />
```

```diagram Component tree and data flow
*App (owns state: cart items) -> passes props down
v
Header (cart count prop) | ProductList (products prop, onAdd callback prop)
v
ProductCard (name, price props; calls onAdd when the button is clicked)
```

## 8.2 State and re-rendering

**State** is data that belongs to a component and can change over time. When state changes, React re-renders that component and its children. In function components, state is created with `useState`, which returns the current value and a setter. Calling the setter schedules a re-render; it does not change the variable in the current render.

```jsx
import { useState } from "react";

function Counter() {
  const [count, setCount] = useState(0);
  return <button onClick={() => setCount(count + 1)}>Clicked {count} times</button>;
}
```

Use the functional updater `setCount(prev => prev + 1)` when the next value depends on the previous one, especially inside event handlers that may run several times before a render.

## 8.3 How rendering works

React keeps a lightweight tree of elements (the **virtual DOM**). When state changes, React re-runs the affected component functions to produce a new tree, compares it with the previous one (the **diff** or reconciliation), and applies only the changes to the real browser DOM. Re-rendering a component is cheap; touching the DOM is more expensive, which is why React minimises DOM writes.

```diagram Update cycle
State change (setState or a store update) -> Render phase: call component functions, build new element tree
v
Reconciliation: compare with previous tree using keys and element types
v
Commit: update changed DOM nodes -> layout and paint -> useEffect callbacks run after the paint
```

React 18 introduced automatic batching: multiple state updates in the same event are combined into one render. Updates are also asynchronous from the programmer's point of view, so reading a state variable right after calling its setter still shows the old value.

## 8.4 Hooks

Hooks are functions that let function components use state and other React features. Rules: call hooks at the top level of a component or custom hook (not inside loops, conditions or nested functions), and only call them from React function components or custom hooks.

| Hook | Purpose | Notes |
|---|---|---|
| `useState` | Local state | Setter triggers a re-render |
| `useEffect` | Side effects after render: data fetching, subscriptions, timers | Dependency array controls when it runs; cleanup function allowed |
| `useRef` | Mutable value or DOM reference that does not cause re-render | Common for focusing inputs and storing timers |
| `useMemo` | Cache an expensive computed value | Use for measured performance problems, not everywhere |
| `useCallback` | Cache a function's identity | Useful when passing callbacks to memoised children |
| `useContext` | Read a value from a Context provider | Consumers re-render when the context value changes |
| `useReducer` | State transitions through a reducer function | Good for complex state with many actions |

```jsx
import { useEffect, useState } from "react";

function UserName({ userId }) {
  const [name, setName] = useState("");

  useEffect(() => {
    let ignore = false;                       // avoid stale responses
    fetch(`/api/users/${userId}`)
      .then(res => res.json())
      .then(data => { if (!ignore) setName(data.name); });
    return () => { ignore = true; };          // cleanup on unmount or change
  }, [userId]);                               // re-run when userId changes

  return <p>{name || "Loading..."}</p>;
}
```

## 8.5 Props, state and lifting state up

When two sibling components need the same data, move the state to their nearest common parent and pass it down as props, with callbacks for changes. This is called **lifting state up**. For data needed by many components at different depths (theme, logged-in user), use Context. For large applications with complex shared state, libraries such as Redux Toolkit or Zustand are common.

## 8.6 Lists, keys and forms

Render lists with `array.map`, and give each item a `key` that is stable and unique among siblings, usually a database ID. Keys let React match items between renders. Using the array index as a key is safe only for static lists that never reorder or change; otherwise it causes state to attach to the wrong item.

A **controlled component** keeps its value in React state and updates it with `onChange`, so React is the single source of truth. An **uncontrolled component** reads its value from the DOM with a `ref`. Controlled inputs are the default choice for forms with validation.

## 8.7 Performance and memoisation

React re-renders a component when its parent re-renders, even if its props did not change. `React.memo` wraps a component so it re-renders only when its props change, by shallow comparison. Measure before optimising: the React DevTools Profiler shows which components render and why. Common causes of excess renders are creating new objects or functions in the render body, and putting large state high in the tree. Code splitting with `React.lazy` and `Suspense` reduces the initial bundle size.

## 8.8 Error boundaries and Strict Mode

An **error boundary** catches rendering errors in its child tree and shows a fallback UI. It is written as a class component using `static getDerivedStateFromError` and `componentDidCatch`, or through a library such as `react-error-boundary`. Errors in event handlers and asynchronous code are not caught by error boundaries and need `try/catch`.

**Strict Mode** is a development-only wrapper that intentionally double-invokes component functions and effects to expose impure rendering and missing cleanup. It does not affect production builds, so double logs in development are expected.

> **Real-World Example:** An online shop shows a product list with a search box. The search text is stored in a controlled input, and the filtered list is computed in the render with `useMemo` only when the product array or search text changes. The product fetch runs in `useEffect` with a cleanup flag, so a slow response for an old search cannot overwrite the latest results. The product rows use the product ID as the key.

> **Common Mistake:** Mutating state directly, such as `items.push(newItem); setItems(items);`. React compares references, sees the same array, and may skip the re-render. Create a new array with `setItems([...items, newItem])`.

> **Common Mistake:** Putting `useEffect` without a dependency array, or with a missing dependency, which causes an infinite loop or stale values. Enable the `react-hooks/exhaustive-deps` lint rule and fix what it reports.

> **Interview Tip:** Explain the difference between props and state in one sentence each: props are inputs owned by the parent and read-only in the child; state is owned by the component and changed through its setter. Then give an example of when you lifted state up.

## 8.9 Interview questions: React.js

Q: What is React?
A: React is a JavaScript library for building component-based user interfaces. It uses a declarative style: you describe what the UI should look like for a given state, and React updates the DOM to match. It focuses on the view layer rather than a full framework.

Q: What is JSX?
A: JSX is a syntax extension that lets you write markup inside JavaScript. It is compiled to function calls that create React elements. Expressions are placed in curly braces, and attributes use camelCase names such as `className`.

Q: What is the difference between props and state?
A: Props are inputs passed from a parent to a child; the child treats them as read-only. State is data owned by a component and changed with a setter. A change to state re-renders the component; a change to props happens when the parent re-renders.

Q: What is the virtual DOM?
A: A lightweight in-memory representation of the UI as a tree of elements. When state changes, React builds a new tree, diffs it against the previous one, and applies only the necessary changes to the real DOM. The virtual DOM is a means to efficient updates, not a speed guarantee in itself.

Q: What is reconciliation?
A: The diffing algorithm React uses to compare the new element tree with the previous one. It compares element types and keys, reuses matching components and DOM nodes, and creates or removes only the parts that differ.

Q: Why do we need keys in lists?
A: Keys help React identify which items changed, were added or were removed between renders. They must be stable and unique among siblings. Without them, or with array indexes on dynamic lists, React may reuse the wrong component state for an item.

Q: What does `useState` return, and why must you not change state directly?
A: It returns the current value and a setter function. Changing the variable directly does not notify React, so the component does not re-render. Setting state with a new object or array reference is required so React detects the change.

Q: What is the difference between `useEffect` and `useLayoutEffect`?
A: `useEffect` runs after the browser has painted, so it does not block visual updates; it suits data fetching and subscriptions. `useLayoutEffect` runs synchronously after DOM mutations but before paint, which suits measuring layout and avoiding flicker. Use `useEffect` by default.

Q: What does the dependency array of `useEffect` do?
A: It tells React when to re-run the effect. An omitted array runs after every render. An empty array runs once after mount. An array with values re-runs the effect when any of those values change. The effect must include every value from the component that it reads.

Q: How do you clean up a side effect?
A: Return a function from the effect. React calls it before the effect runs again and when the component unmounts. Use it to clear timers, remove event listeners, cancel fetch requests with `AbortController`, or unsubscribe from a store.

Q: What are the rules of hooks?
A: Call hooks only at the top level of a function component or custom hook, not inside conditions, loops or nested functions. Hooks are identified by their call order, so changing that order between renders breaks the component's state. The `eslint-plugin-react-hooks` package enforces these rules.

Q: What is the difference between `useMemo` and `useCallback`?
A: `useMemo` caches the result of a computation and returns the same value until its dependencies change. `useCallback` caches a function instance, so a child wrapped in `React.memo` does not re-render because of a new function reference. `useCallback(fn, deps)` is equivalent to `useMemo(() => fn, deps)`.

Q: What is `useRef` used for?
A: It returns a mutable object whose `.current` property persists across renders and does not trigger a re-render when changed. It is used to access DOM elements (for example, focusing an input) and to store values such as timer IDs or previous values.

Q: What is the difference between controlled and uncontrolled components?
A: A controlled component's value is held in React state and updated through `onChange`, so React is the single source of truth. An uncontrolled component keeps its value in the DOM and is read with a ref when needed. Controlled inputs are easier to validate and reset.

Q: What is lifting state up?
A: Moving state to the nearest common ancestor of the components that need it, then passing the value down as props and the update functions as callbacks. It keeps data in one place and avoids duplication or inconsistent copies.

Q: What is Context, and when should you use it?
A: Context passes values through the component tree without manual prop drilling. It suits data needed by many components at different levels, such as the current user or the theme. Every consumer re-renders when the context value changes, so put frequently changing state elsewhere or split contexts.

Q: What is the difference between Context and Redux?
A: Context is a built-in mechanism for passing values down the tree; it does not provide structured state management, middleware or time-travel debugging. Redux (usually with Redux Toolkit) is a state management library with a single store, explicit actions and reducers, and tooling for debugging. Context is adequate for simple shared values.

Q: What is `React.memo`?
A: A higher-order component that skips re-rendering a function component when its props are shallowly equal to the previous props. It helps when a parent re-renders often but the child's props rarely change. It is not free, because React still compares the props.

Q: Why does React warn about missing `key` props?
A: Without keys, React cannot reliably match list items between renders, which can lead to wrong state, unnecessary DOM work and bugs in inputs or animations. The warning appears in development whenever a list of elements lacks keys.

Q: What is Strict Mode?
A: A development-only component that highlights potential problems. It double-invokes component functions, state initialisers and effects so that impure rendering and missing cleanup become visible. Production builds are not affected.

Q: What is an error boundary?
A: A component that catches JavaScript errors thrown during rendering in its children and displays a fallback UI instead of unmounting the whole app. It must be a class component, or you can use the `react-error-boundary` library. It does not catch errors in event handlers or asynchronous code.

Q: What does `React.lazy` with `Suspense` do?
A: `React.lazy` loads a component only when it is first rendered, using a dynamic `import()`. `Suspense` shows a fallback while the code loads. Together they split the bundle so users download only the code for the screens they open.

Q: How does React handle events differently from plain DOM events?
A: React uses a synthetic event system that wraps native events with a consistent cross-browser interface. Handlers use camelCase names such as `onClick` and receive the React event object. Since React 17, events are attached to the root container rather than the document.

Q: What changed in React 18 and React 19 that a fresher should know?
A: React 18 added automatic batching of state updates, concurrent rendering features such as `startTransition`, and `createRoot`. React 19 stabilised actions for form handling, the `use` API for reading promises and context, and allowed `ref` to be passed as a regular prop. Hooks and function components remain the core model.

Q: How do you fetch data in React?
A: Use `useEffect` for simple cases, with a cleanup or abort mechanism to avoid stale responses and memory leaks. For larger applications, use a data library such as TanStack Query, which provides caching, retries and loading states. Frameworks such as Next.js can also load data on the server.

> **Key Takeaways**
> - Components are functions; props flow down and are read-only; state is owned and changed with setters.
> - Never mutate state; create new objects and arrays.
> - Give `useEffect` complete dependencies and a cleanup where needed.
> - Keys must be stable IDs in dynamic lists.
> - Measure before memoising; use `useMemo`, `useCallback` and `React.memo` where they prevent measurable work.
