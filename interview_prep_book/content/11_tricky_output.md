# Chapter 11: 50 Tricky Output-Based Questions

Output questions test whether you understand the rules of the language rather than the features you use every day. For each question, write down your answer before reading the output box and the explanation. Interviewers often ask "why?" after a wrong answer, so the explanation matters as much as the result.

**How to practise:** cover the Output and Why lines with your hand, predict the result out loud, then check. Track your score per topic; the topics you miss most deserve another read of the earlier chapters.

The questions are grouped as follows: T1 to T41 cover Java (core language, OOP, Collections, exceptions and threads), T42 to T45 cover SQL, and T46 to T50 cover React and Java edge cases. Java outputs assume Java 21 or later with default settings.

## 11.1 Core Java, OOP, Collections, Exceptions and Multithreading

TQ: What is printed?
```java
System.out.println(Math.abs(Integer.MIN_VALUE));
```
Output:
-2147483648
Why: The absolute value of `Integer.MIN_VALUE` (-2147483648) would be 2147483648, which does not fit in an `int`. The result overflows back to `Integer.MIN_VALUE`. `Math.abs` does not throw, so check for this edge case when it matters.

TQ: What is printed?
```java
int x = Integer.MAX_VALUE + 1;
System.out.println(x);
```
Output:
-2147483648
Why: `int` arithmetic wraps around silently on overflow. `Integer.MAX_VALUE` is 2147483647, so adding 1 wraps to the minimum value. No exception is thrown.

TQ: What is printed?
```java
char c = 'a';
c += 1;
System.out.println(c);
System.out.println(c + 1);
```
Output:
b
99
Why: `c += 1` is a compound assignment with an implicit cast back to `char`, so `c` becomes `'b'`. In `c + 1`, the `char` is promoted to `int` and the result is the number 98 + 1 = 99.

TQ: What is printed?
```java
System.out.println('a' + 'b' + "c");
System.out.println("c" + 'a' + 'b');
```
Output:
195c
cab
Why: When both operands are `char`, `+` performs numeric addition on their code points (97 + 98 = 195). Once a `String` appears on the left, the rest of the expression is string concatenation.

TQ: What is printed?
```java
System.out.println(1 + 2 + "3" + 4 + 5);
```
Output:
3345
Why: The expression is evaluated left to right. `1 + 2` is 3 (numeric), `3 + "3"` is the string "33", then concatenation adds "4" and "5".

TQ: What is printed?
```java
String a = "Java";
String b = "Ja" + "va";
String c = new String("Java");
System.out.println(a == b);
System.out.println(a == c);
System.out.println(a == c.intern());
```
Output:
true
false
true
Why: `"Ja" + "va"` is a compile-time constant, so it refers to the pooled literal `"Java"`. `new String("Java")` creates a separate object on the heap. `intern()` returns the pooled instance, which is `a`.

TQ: What is printed?
```java
Integer a = 127, b = 127;
Integer c = 128, d = 128;
System.out.println(a == b);
System.out.println(c == d);
```
Output:
true
false
Why: Autoboxing calls `Integer.valueOf`, which caches values from -128 to 127. Values inside the cache return the same object, so `==` is true. Values outside the cache create new objects. Always compare wrapper values with `equals`.

TQ: What is printed?
```java
System.out.println(0.1 + 0.2);
System.out.println(0.1 + 0.2 == 0.3);
```
Output:
0.30000000000000004
false
Why: `0.1` and `0.2` cannot be represented exactly in binary floating point, so the sum is slightly larger than the nearest double to 0.3. Compare floating-point values with a tolerance, or use `BigDecimal` for money.

TQ: What is returned by `f()`?
```java
static int f() {
    try {
        return 1;
    } finally {
        return 2;
    }
}
```
Output:
2
Why: The `finally` block runs before the method returns, and its `return` replaces the pending return value of `try`. The compiler also warns that this discards the original return. Never return from `finally`.

TQ: What is printed?
```java
int i = 5;
i = i++;
System.out.println(i);
```
Output:
5
Why: `i++` evaluates to the old value 5 and stores 6 in `i`. The assignment then overwrites `i` with the old value 5. The increment is lost.

TQ: What is printed?
```java
int x = 5;
x += x++ + ++x;
System.out.println(x);
```
Output:
17
Why: For a compound assignment, Java saves the left operand's value (5) before evaluating the right side. The right side is `x++` (value 5, x becomes 6) plus `++x` (x becomes 7, value 7), so it is 12. Then `5 + 12` gives 17, which is stored in `x`.

TQ: What is printed?
```java
System.out.println(Math.round(-2.5));
System.out.println(Math.round(2.5));
```
Output:
-2
3
Why: `Math.round(x)` returns `floor(x + 0.5)` for `double` arguments, so ties round toward positive infinity. `-2.5 + 0.5` is -2, and `2.5 + 0.5` is 3.

TQ: What is printed?
```java
System.out.println(7 / 2 + " " + 7 / 2.0 + " " + (double) 7 / 2);
```
Output:
3 3.5 3.5
Why: `7 / 2` is integer division, giving 3. `7 / 2.0` is floating-point division. `(double) 7 / 2` casts first, so the division is floating-point too. The cast applies to `7`, not to the result of the division.

TQ: What is printed?
```java
class Parent {
    static void hello() { System.out.println("Parent"); }
}
class Child extends Parent {
    static void hello() { System.out.println("Child"); }
}
public class Main {
    public static void main(String[] args) {
        Parent p = new Child();
        p.hello();
    }
}
```
Output:
Parent
Why: `static` methods are not overridden; the child's method hides the parent's. The call is bound to the static type of `p`, which is `Parent`, at compile time.

TQ: What is printed?
```java
static void m(Object o) { System.out.println("Object"); }
static void m(String s) { System.out.println("String"); }

m(null);
```
Output:
String
Why: Both overloads accept `null`. The compiler picks the most specific one, and `String` is a subtype of `Object`, so `m(String)` wins. If the two overloads were `String` and `Integer`, the call would be a compile-time ambiguity error.

TQ: What is printed?
```java
static void m(int x)    { System.out.println("int"); }
static void m(long x)   { System.out.println("long"); }
static void m(Integer x){ System.out.println("Integer"); }

m(5);
```
Output:
int
Why: Overload resolution happens in phases. The first phase allows widening primitive conversion but no boxing, and both `int` and `long` apply. `m(int)` is more specific, so it is chosen. Boxing to `Integer` happens only if no earlier phase matches.

TQ: What is printed?
```java
class Parent {
    Parent() { show(); }
    void show() { }
}
class Child extends Parent {
    String name = "Child";
    @Override void show() { System.out.println(name); }
}
public class Main {
    public static void main(String[] args) { new Child(); }
}
```
Output:
null
Why: The `Parent` constructor runs before `Child`'s field initialisers, so `name` still holds its default value `null` when the overridden `show()` runs. Avoid calling overridable methods from constructors.

TQ: What is printed?
```java
class A {
    static { System.out.println("static A"); }
    { System.out.println("instance A"); }
    A() { System.out.println("constructor A"); }
}
public class Main {
    public static void main(String[] args) {
        new A();
        new A();
    }
}
```
Output:
static A
instance A
constructor A
instance A
constructor A
Why: The static initialiser runs once, when the class is first initialised. For each object, instance initialisers run before the constructor body. The order is static block, instance block, constructor.

TQ: What is printed?
```java
List<Integer> list = new ArrayList<>(Arrays.asList(10, 20, 30, 40));
list.remove(1);
list.remove(Integer.valueOf(30));
System.out.println(list);
```
Output:
[10, 40]
Why: `list.remove(1)` takes an `int`, so it removes the element at index 1 (20). `Integer.valueOf(30)` is an object, so `remove(Object)` removes the value 30. Confusing these two overloads is a classic bug.

TQ: What is printed?
```java
List<Integer> list = new ArrayList<>(List.of(1, 2, 3));
for (Integer n : list) {
    if (n == 2) list.remove(n);
}
System.out.println(list);
```
Output:
[1, 3]
Why: After removing 2, the list has size 2 and the iterator's cursor is also 2, so `hasNext()` returns false and the loop ends without calling `next()`. No exception is thrown, which makes this bug easy to miss. Removing any other element would throw `ConcurrentModificationException`.

TQ: What is printed?
```java
List<Integer> list = new ArrayList<>(List.of(1, 2, 3));
for (Integer n : list) {
    if (n == 1) list.remove(n);
}
```
Output:
Exception in thread "main" java.util.ConcurrentModificationException
Why: After removing the first element, the cursor is 1 and the size is 2, so `hasNext()` is true and the iterator calls `next()`. That call checks the modification count and throws. Use `Iterator.remove()` or `removeIf`.

TQ: What is printed?
```java
List<Integer> list = Arrays.asList(1, 2, 3);
list.set(0, 99);
System.out.println(list);
list.add(4);
```
Output:
[99, 2, 3]
Exception in thread "main" java.lang.UnsupportedOperationException
Why: `Arrays.asList` returns a fixed-size list backed by the array, so `set` works and writes through to the array. `add` changes the size, which the list does not allow, so it throws.

TQ: What is printed?
```java
class P {
    int id;
    P(int id) { this.id = id; }
    @Override public boolean equals(Object o) {
        return o instanceof P p && p.id == id;
    }
    // hashCode() is not overridden
}
public class Main {
    public static void main(String[] args) {
        Set<P> set = new HashSet<>();
        set.add(new P(1));
        set.add(new P(1));
        System.out.println(set.size());
    }
}
```
Output:
2
Why: `HashSet` first compares hash codes. Without an overridden `hashCode`, each object uses its identity hash, which differs, so the two objects are stored separately and `equals` is never reached. The equal objects are duplicated, which breaks the set contract.

TQ: What is printed?
```java
Map<String, Integer> map = new HashMap<>();
map.put(null, 1);
map.put(null, 2);
System.out.println(map.get(null) + " " + map.size());
```
Output:
2 1
Why: `HashMap` allows one `null` key. The second `put` replaces the value for that key, so there is one entry whose value is 2. `TreeMap` and `ConcurrentHashMap` would reject a `null` key.

TQ: What is printed?
```java
Integer x = null;
int y = true ? x : 0;
System.out.println(y);
```
Output:
Exception in thread "main" java.lang.NullPointerException
Why: In `true ? x : 0`, one operand is `Integer` and the other is `int`, so the conditional's type is `int`. That requires unboxing `x`, which is `null`. The condition is irrelevant because the type is determined before evaluation.

TQ: What is printed?
```java
System.out.println(new StringBuilder("a").equals(new StringBuilder("a")));
```
Output:
false
Why: `StringBuilder` does not override `equals`, so it uses `Object.equals`, which compares references. Compare the contents with `sb1.toString().equals(sb2.toString())` or `contentEquals`.

TQ: What is printed?
```java
outer:
for (int i = 0; i < 3; i++) {
    for (int j = 0; j < 3; j++) {
        if (j == 1) continue outer;
        System.out.print(i + "" + j + " ");
    }
}
```
Output:
00 10 20 
Why: `continue outer` skips the rest of the inner loop and moves to the next value of `i`. For each `i`, only `j = 0` prints. Note that `i + "" + j` is string concatenation, so the output is "00", "10" and "20".

TQ: What is printed?
```java
int a = 0;
if (a != 0 && 10 / a > 1) System.out.println("A");
else System.out.println("safe");

try {
    if (a == 0 | 10 / a > 1) System.out.println("B");
} catch (ArithmeticException e) {
    System.out.println("caught " + e.getMessage());
}
```
Output:
safe
caught / by zero
Why: `&&` is short-circuit: since `a != 0` is false, the division is never evaluated. `|` is the non-short-circuit logical OR, so both operands are evaluated, and `10 / 0` throws.

TQ: What is printed?
```java
int x = 1;
x = x++ + ++x;
System.out.println(x);
```
Output:
4
Why: `x++` yields 1 and sets x to 2. `++x` sets x to 3 and yields 3. The sum is 4, which is assigned to `x` after both operands are evaluated.

TQ: What is printed?
```java
class A { String name = "A"; }
class B extends A { String name = "B"; }

A a = new B();
System.out.println(a.name);
```
Output:
A
Why: Fields are not polymorphic. The field accessed depends on the static type of the reference (`A`), not on the actual object. Only methods are dispatched dynamically.

TQ: What is printed?
```java
static void print(Object o) { System.out.println("Object"); }
static void print(String s) { System.out.println("String"); }

Object o = "hi";
print(o);
```
Output:
Object
Why: Overloads are chosen at compile time from the static type of the argument. `o` is declared as `Object`, so `print(Object)` is selected even though the object is a `String`. Overriding, by contrast, would dispatch to the runtime type.

TQ: What is printed?
```java
try {
    try {
        throw new RuntimeException("A");
    } finally {
        throw new RuntimeException("B");
    }
} catch (RuntimeException e) {
    System.out.println(e.getMessage());
}
```
Output:
B
Why: An exception thrown from `finally` replaces the exception that was in flight. The original exception `A` is lost. Java 7 try-with-resources addresses this for close operations by attaching the close exception as suppressed.

TQ: What is printed?
```java
class Res implements AutoCloseable {
    private final String name;
    Res(String name) { this.name = name; System.out.println("open " + name); }
    @Override public void close() { System.out.println("close " + name); }
}

try (Res a = new Res("A"); Res b = new Res("B")) {
    System.out.println("body");
}
```
Output:
open A
open B
body
close B
close A
Why: Resources are opened in declaration order and closed in reverse order, before any `catch` or `finally` block runs.

TQ: What is printed?
```java
Set<String> set = new TreeSet<>();
set.add("b");
set.add("B");
set.add("a");
System.out.println(set);
```
Output:
[B, a, b]
Why: `TreeSet` sorts by `String.compareTo`, which compares character codes. Uppercase letters (`B` is 66) come before lowercase letters (`a` is 97), so `B` sorts first.

TQ: What is printed?
```java
Map<String, Integer> map = new HashMap<>();
map.put("a", 1);
map.put("a", 2);
map.merge("a", 5, Integer::sum);
System.out.println(map.get("a"));
```
Output:
7
Why: The second `put` replaces 1 with 2. `merge` finds the existing value 2 and applies `Integer::sum` with the new value 5, storing 7.

TQ: What is printed?
```java
List<Integer> list = List.of(1, 2, 3);
System.out.println(list.contains(1L));
```
Output:
false
Why: `contains` takes an `Object`, so `1L` is boxed to `Long`. A `Long` is never equal to an `Integer`, even with the same numeric value, so `equals` returns false.

TQ: What is printed?
```java
System.out.println(Arrays.asList(new int[]{1, 2, 3}).size());
```
Output:
1
Why: `Arrays.asList` takes a varargs `T...`. An `int[]` is an object, not an array of `Integer`, so `T` becomes `int[]` and the list contains one element: the array itself. Use `Arrays.stream(arr).boxed().toList()` for a list of `Integer`.

TQ: What is printed by the main thread?
```java
Thread t = new Thread(() -> System.out.println(Thread.currentThread().getName()));
t.run();
```
Output:
main
Why: Calling `run()` executes the task directly in the current thread, so no new thread exists. Only `start()` creates a new thread and runs `run()` concurrently. Its output would then be named `Thread-0`.

TQ: What happens?
```java
Thread t = new Thread(() -> System.out.println("hello"));
t.start();
t.start();
```
Output:
hello
Exception in thread "main" java.lang.IllegalThreadStateException
Why: A thread can be started only once. The second call to `start()` happens after the thread has left the `NEW` state, so the JVM throws `IllegalThreadStateException`. The first thread still runs to completion.

TQ: Is the final value always 20000?
```java
class Counter {
    volatile int count = 0;
}

Counter c = new Counter();
Runnable r = () -> { for (int i = 0; i < 10_000; i++) c.count++; };
Thread t1 = new Thread(r), t2 = new Thread(r);
t1.start(); t2.start();
t1.join(); t2.join();
System.out.println(c.count);
```
Output:
Usually less than 20000, and not guaranteed to be 20000
Why: `volatile` makes each read and write visible, but `count++` is still three steps (read, add, write). Two threads can read the same value and lose an increment. Use `AtomicInteger` or `synchronized`.

TQ: What is printed?
```java
Thread t = new Thread(() -> System.out.println("child"));
t.start();
System.out.println("main");
```
Output:
The order of "child" and "main" is not guaranteed; either may be printed first.
Why: After `start()`, the two threads run concurrently and the scheduler decides their interleaving. The output can vary between runs. If you need an order, use `join()` or a synchronisation primitive.

## 11.2 SQL

TQ: What does this query return?
```sql
SELECT NULL = NULL, NULL IS NULL;
```
Output:
NULL | 1
Why: Any comparison with `NULL` yields unknown, which is shown as `NULL`. `IS NULL` is the correct test and returns true.

TQ: Table `nums` has one column `value` holding 1, 2 and NULL. How many rows does this return?
```sql
SELECT COUNT(*) FROM nums WHERE value NOT IN (1, NULL);
```
Output:
0
Why: `NOT IN` is true only when the comparisons are all true. For a value that equals 1, the comparison is false. For any other value, the comparison with `NULL` is unknown, so the row is not returned. Any `NOT IN` list containing `NULL` returns no rows.

TQ: Given the table `nums` with values 1, 2 and NULL, what do these return?
```sql
SELECT COUNT(*), COUNT(value), AVG(value) FROM nums;
```
Output:
3 | 2 | 1.5
Why: `COUNT(*)` counts all rows, including the `NULL`. `COUNT(value)` and `AVG` ignore `NULL`, so they use only 1 and 2.

TQ: Two tables: `students(id, name)` has 1 Asha and 2 Ravi; `marks(student_id, score)` has (1, 80) only. What does this return?
```sql
SELECT s.name
FROM students s
LEFT JOIN marks m ON m.student_id = s.id
WHERE m.score > 50;
```
Output:
Asha
Why: The `LEFT JOIN` keeps Ravi with NULL marks, but `WHERE m.score > 50` evaluates to unknown for NULL, which removes Ravi. The filter on the right table turns the outer join into an inner join. Put the condition in the `ON` clause to keep Ravi: `ON m.student_id = s.id AND m.score > 50`.

## 11.3 React and Java edge cases

TQ: What does this component render? (Shown as static HTML.)
```jsx
function App() {
  const count = 0;
  return <div>{count && <p>Items found</p>}</div>;
}
```
Output:
<div>0</div>
Why: `count && <p>` returns `0` when `count` is `0`. React renders the number `0`, because only `false`, `null`, `undefined` and `true` render nothing. Use `count > 0 && ...` or a ternary.

TQ: What does this component render?
```jsx
function App() {
  return <div>{[1, 2, 3]}</div>;
}
```
Output:
<div>123</div>
Why: An array of text or numbers is rendered as its items placed next to each other. React does not add separators, so the text reads "123". Map the items to elements with keys to render separate list items.

TQ: A button calls the handler below once. What is the value of `count` displayed afterwards?
```jsx
const [count, setCount] = useState(0);
function handleClick() {
  setCount(count + 1);
  setCount(count + 1);
}
```
Output:
1
Why: Both calls read the same `count` value (0) from the current render, so both set 1. React batches the updates into one render. Use `setCount(c => c + 1)` twice to get 2.

TQ: What is the result of the following state update?
```jsx
const [items, setItems] = useState(["a"]);
function add() {
  items.push("b");
  setItems(items);
}
```
Output:
The component may not re-render; the displayed list can be stale.
Why: `push` mutates the existing array. `setItems` receives the same array reference, so React's comparison (`Object.is`) sees no change and may skip the update. Use `setItems([...items, "b"])`.

TQ: What is printed?
```java
System.out.println(Integer.toBinaryString(-1 >>> 28));
```
Output:
1111
Why: `-1` is 32 ones in two's complement. Shifting right by 28 with `>>>` fills with zeros and leaves the top four bits, which are 1111 in binary. `>>` would keep the sign bit and produce ones in every place.

> **Key Takeaways**
> - Overload resolution uses static types; overriding uses the runtime type. Fields are not polymorphic.
> - Know which operations wrap, short-circuit, cache or throw: `+` on `char`, `&&` vs `|`, the Integer cache, and `remove(int)` vs `remove(Object)`.
> - In SQL, `NULL` is unknown: `= NULL` never matches, `NOT IN` with `NULL` returns nothing, and filters in `WHERE` can cancel an outer join.
> - In React, `0 && <x/>` renders `0`; never mutate state; batched updates read the same snapshot.
