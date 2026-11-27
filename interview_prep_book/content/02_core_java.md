# Chapter 2: Core Java

Java is the most common language in fresher interviews because it has a clear object model, a rich standard library and a stable runtime. Interviewers usually start with the platform (JDK, JVM, memory), then move to strings, primitives and the newer language features. This chapter covers each area at the depth needed for a fresher interview.

## 2.1 How Java programs run

Java uses a two-step model. The compiler, `javac`, translates `.java` source files into **bytecode** (`.class` files). The **Java Virtual Machine (JVM)** then loads that bytecode and runs it, usually by interpreting it at first and compiling hot methods to native machine code with a just-in-time (JIT) compiler.

```diagram Compile and run pipeline
Source file (.java) -> javac compiler -> Bytecode (.class) -> JVM loads and runs -> Machine code on the OS and CPU
```

The three terms are often confused:

| Term | What it is | Contains |
|---|---|---|
| **JVM** | Abstract machine that executes bytecode | Class loader, bytecode verifier, execution engine, garbage collector |
| **JRE** | Runtime environment to run Java programs | JVM plus the standard class libraries (older JDKs shipped it separately) |
| **JDK** | Development kit | JRE plus compiler (`javac`), debugger, packaging tools such as `jar` |

Since Java 11, Oracle no longer publishes a separate public JRE download. Developers install a JDK, and deployments often build a slimmed-down runtime with `jlink` (available from Java 9).

## 2.2 JVM architecture and memory areas

The JVM divides memory into areas that have different lifetimes and sharing rules. Knowing where objects and local variables live explains most questions on `StackOverflowError`, `OutOfMemoryError` and garbage collection.

```diagram JVM architecture (middle row is the runtime data area)
Class loader: Bootstrap | Platform | Application
v
*Heap (objects, arrays) | Method area (class metadata) | Java stacks (one per thread) | PC registers | Native method stacks
v
Execution engine: Interpreter | JIT compiler | Garbage collector
v
Native method interface (JNI) -> Native method libraries
```

- **Heap:** shared by all threads. Every object and array is created here. The garbage collector reclaims unreachable objects from the heap.
- **Java stack:** one per thread. Each method call pushes a frame holding local variables, parameters and partial results. Frames are popped when the method returns.
- **Method area (Metaspace in HotSpot):** stores class metadata, method bytecode, and the runtime constant pool. Shared by all threads.
- **PC register:** one per thread; holds the address of the current bytecode instruction.

```diagram Memory during a method call
Thread stack (per thread): main() frame | calculate() frame: local primitives and references
v
*Heap (shared): Student object | int[] array | String objects | String pool
```

## 2.3 Primitive types, wrappers and autoboxing

Java has eight primitive types. They hold values directly, not references. Each wrapper class in `java.lang` corresponds to one primitive type.

| Primitive | Size | Default value | Wrapper class |
|---|---|---|---|
| `byte` | 8-bit signed | `0` | `Byte` |
| `short` | 16-bit signed | `0` | `Short` |
| `int` | 32-bit signed | `0` | `Integer` |
| `long` | 64-bit signed | `0L` | `Long` |
| `float` | 32-bit IEEE 754 | `0.0f` | `Float` |
| `double` | 64-bit IEEE 754 | `0.0` | `Double` |
| `char` | 16-bit Unicode (unsigned) | `'\u0000'` | `Character` |
| `boolean` | true or false | `false` | `Boolean` |

**Autoboxing** is the automatic conversion from a primitive to its wrapper (`int` to `Integer`). **Unboxing** is the reverse. Both happen implicitly in collections and generics, and unboxing a `null` wrapper throws `NullPointerException`.

## 2.4 Strings

A `String` is an immutable sequence of characters. "Immutable" means that once created, its contents never change. Every operation such as `toUpperCase()` or `concat()` returns a new `String` object.

Because strings are immutable, the JVM can keep one shared copy of each literal in the **string pool**, a special area of the heap. Two literals with the same text refer to the same object. `new String("x")` always creates a separate object outside the pool.

| Class | Mutable? | Thread-safe? | Use it when |
|---|---|---|---|
| `String` | No | Yes (immutable) | Fixed text, keys, constants |
| `StringBuilder` | Yes | No | Building text in a single thread (most common) |
| `StringBuffer` | Yes | Yes (synchronised methods) | Building text shared across threads (rare; slower) |

## 2.5 Passing values and method arguments

Java is **always pass-by-value**. A method receives a copy of the value of each argument. For a primitive, the copy is the number itself. For an object, the copy is the reference, which still points to the same object. A method can change the object's state through that reference, but it cannot make the caller's variable point to a different object.

## 2.6 Modern Java features (Java 8 to 25)

| Version | Feature | One-line meaning |
|---|---|---|
| 8 | Lambdas, Streams, Optional, default methods, `java.time` | Functional style and a new date API |
| 10 | `var` | Local variable type inference |
| 14 to 17 | Switch expressions, text blocks, records, sealed classes | Concise data classes and restricted hierarchies |
| 16 to 21 | Pattern matching for `instanceof` and `switch`, virtual threads (21) | Less casting; cheap concurrency |
| 21 and 25 | LTS releases | Current long-term support versions |

> **Real-World Example:** A payments backend parses thousands of transaction records per minute. Using `StringBuilder` to assemble the outgoing CSV line avoids creating a new `String` for every append. Using a `String` for each intermediate step would generate many short-lived objects and increase garbage-collection pauses.

> **Common Mistake:** Using `==` to compare strings read from a database or user input. Those strings are new objects, so `==` returns `false` even when the text is the same. Use `equals()`.

> **Interview Tip:** When you explain memory, always say which area holds the variable and which holds the object. "The reference `s` lives on the stack, and the `String` object it points to lives on the heap" is a precise answer that interviewers look for.

## 2.7 Interview questions: Core Java

Q: What is the difference between JDK, JRE and JVM?
A: The JVM runs bytecode. The JRE is the JVM plus the standard libraries needed to run a program. The JDK is the JRE plus development tools such as the compiler `javac`. To write and run Java code you install the JDK.

Q: Why is Java called platform-independent?
A: `javac` compiles source code to bytecode, which is not tied to any operating system or CPU. Each platform has its own JVM that can run the same bytecode. This property is often called "write once, run anywhere".

Q: What is bytecode?
A: Bytecode is the intermediate instruction set stored in `.class` files. It is produced by `javac` and executed by the JVM, which can interpret it or compile it to native code at runtime.

Q: What is the difference between `==` and `equals()`?
A: For primitives, `==` compares values. For objects, `==` compares references, so it checks whether two variables point to the same object. `equals()` compares the logical content if the class overrides it, as `String` and wrapper classes do.

Q: Name the eight primitive types and their default values.
A: `byte`, `short`, `int`, `long`, `float`, `double`, `char` and `boolean`. Numeric types default to zero (`0.0` for floating-point), `char` defaults to the null character, and `boolean` defaults to `false`. Default values apply to fields and arrays, not to local variables, which must be assigned before use.

Q: What is autoboxing and unboxing?
A: Autoboxing is the automatic conversion of a primitive to its wrapper object, such as `int` to `Integer`, which happens when you store a number in a `List<Integer>`. Unboxing is the reverse. Unboxing a `null` wrapper throws `NullPointerException`.

Q: Why is `String` immutable?
A: Immutability makes strings safe to share between threads, safe to use as `HashMap` keys (their hash code cannot change), and allows the string pool to reuse literals. The class is also declared `final`, so no subclass can change its behaviour.

Q: What is the string pool?
A: The string pool is a region of the heap where the JVM stores one copy of each string literal. When the same literal appears again, the existing object is reused. `String.intern()` adds a runtime string to the pool and returns the pooled reference.

Q: What is the difference between `String`, `StringBuilder` and `StringBuffer`?
A: `String` is immutable. `StringBuilder` is mutable and not synchronised, so it is fastest for building text in one thread. `StringBuffer` is mutable and synchronised, so it is thread-safe but slower. Use `StringBuilder` by default.

Q: Is Java pass-by-value or pass-by-reference?
A: Java is always pass-by-value. For objects, the value copied is the reference, so the method can modify the object's fields but cannot reassign the caller's variable to a new object.

Q: What is the difference between stack and heap memory?
A: The stack stores method frames, primitive local variables and references, and is local to each thread. The heap stores objects and arrays, is shared by all threads, and is managed by the garbage collector. A `StackOverflowError` comes from too many nested method calls; an `OutOfMemoryError` comes from heap exhaustion.

Q: What does the `static` keyword mean?
A: A `static` member belongs to the class rather than to any instance. One copy exists and all instances share it. Static methods cannot access instance fields directly because no instance exists. Static initialisation blocks run once when the class is first loaded.

Q: What is the difference between `final`, `finally` and `finalize`?
A: `final` is a modifier: a final variable cannot be reassigned, a final method cannot be overridden, and a final class cannot be extended. `finally` is a block in exception handling that runs after `try` and `catch`, whether or not an exception occurred. `finalize()` is a method called by the garbage collector before reclaiming an object; it is deprecated for removal and should not be used.

Q: What is garbage collection?
A: Garbage collection is the automatic reclamation of heap memory held by objects that the program can no longer reach. The programmer does not free objects manually. `System.gc()` only suggests that the JVM run a collection; the JVM may ignore it.

Q: What makes an object eligible for garbage collection?
A: An object becomes eligible when no live reference path from a GC root (such as a local variable on an active stack or a static field) leads to it. Setting a reference to `null`, reassigning it, or leaving a method scope can each make an object unreachable.

Q: Why is `main` declared as `public static void main(String[] args)`?
A: The JVM calls `main` without creating an object, so the method must be `static`. It must be `public` so the JVM can call it from outside the class. It is `void` because it returns nothing to the JVM, and it takes a `String` array of command-line arguments.

Q: What is the difference between `i++` and `++i`?
A: Both increase `i` by one. `i++` is post-increment: the expression yields the old value and then increments. `++i` is pre-increment: it increments first and yields the new value. The difference matters only when the value is used in an expression.

Q: What is a labelled break?
A: A labelled break uses a label to exit an outer loop directly. For example, `outer: for (...) { for (...) { break outer; } }` stops both loops. Use it sparingly; in most cases a method with a `return` is clearer.

Q: What are the four access modifiers in Java?
A: `private` (visible only inside the class), default or package-private (no keyword; visible inside the package), `protected` (visible inside the package and to subclasses), and `public` (visible everywhere). Choose the most restrictive modifier that works.

Q: How does Java differ from C++?
A: Java has no pointers and no manual memory management; objects are garbage-collected. A Java class can extend only one class but can implement many interfaces. Java compiles to platform-independent bytecode and has no operator overloading or header files.

Q: What is serialisation, and what is `transient`?
A: Serialisation converts an object's state into a byte stream so it can be stored or sent over a network. Deserialisation reconstructs the object. A field marked `transient` is skipped during serialisation, which is useful for passwords or cached values. The class should declare a `serialVersionUID` to keep versions compatible.

Q: What is a lambda expression?
A: A lambda is a short, anonymous function written as `(parameters) -> expression` or `(parameters) -> { block }`. It implements a functional interface with a single abstract method, which lets you pass behaviour as an argument, for example `list.forEach(x -> System.out.println(x))`.

Q: What is a functional interface?
A: A functional interface is an interface with exactly one abstract method. The `@FunctionalInterface` annotation asks the compiler to check this. Examples in `java.util.function` include `Predicate<T>`, `Function<T,R>` and `Consumer<T>`.

Q: What are default and static methods in interfaces?
A: A `default` method has an implementation inside an interface, so existing implementers do not break when a method is added. A `static` method belongs to the interface and is called through the interface name. Both were introduced in Java 8.

Q: What is the Stream API?
A: Streams process a sequence of elements in a declarative pipeline. Intermediate operations such as `filter`, `map` and `sorted` are lazy and return a new stream. A terminal operation such as `collect`, `count` or `forEach` triggers the pipeline and produces a result. A stream can be consumed only once.

Q: What is `Optional`?
A: `Optional<T>` is a container that holds either a value or nothing. It makes the possibility of absence explicit, which reduces `NullPointerException`s. Use `map`, `orElse` or `ifPresent` to work with it. Do not use it as a field or method parameter; it is intended mainly as a return type.

Q: What is a record?
A: A record (Java 16) is a concise, immutable data carrier. `record Point(int x, int y) {}` automatically generates a constructor, accessors `x()` and `y()`, `equals`, `hashCode` and `toString`. Records are useful for DTOs and value objects.

Q: What is `var`?
A: `var` (Java 10) asks the compiler to infer the type of a local variable from its initialiser, so `var list = new ArrayList<String>();` has type `ArrayList<String>`. It works only for local variables and loop variables, and the initialiser is required.

Q: What are switch expressions?
A: A switch expression (Java 14) returns a value and uses arrows to avoid fall-through, for example `String s = switch (day) { case MON, TUE -> "work"; default -> "rest"; };`. It must be exhaustive, either by covering every case or by including `default`.

Q: What is the classpath, and what is a JAR?
A: The classpath is the list of locations (directories and JAR files) where the JVM searches for classes. A JAR (Java ARchive) is a ZIP file containing `.class` files, resources and a manifest. A runnable JAR's manifest names the main class.

> **Key Takeaways**
> - JDK contains the JRE, which contains the JVM; bytecode makes Java portable.
> - Stack holds frames and local references; the heap holds objects and is garbage-collected.
> - Strings are immutable and pooled; use `equals()` for content and `StringBuilder` for building text.
> - Java is always pass-by-value; the value copied for an object is its reference.
> - Know the Java 8 to 21 features at the level of one example each.
