# Part 3: Core Java and OOP

Both companies ask Java. Acty's reported round includes OOP and Java exceptions. Raapyd's fresher post asks for Java and OOP as the first requirement. This part covers the questions that come up most often, with short answers and the traps interviewers set.

## Java fundamentals

Java programs are compiled to bytecode and run on the Java Virtual Machine. This is the first thing many interviewers check, so know the pipeline.

:::flow Compilation and execution
Source file (.java) -> javac compiler -> Bytecode (.class) -> JVM loads and runs it
:::

Q: What is the difference between JDK, JRE and JVM?
A: The JVM runs bytecode. The JRE is the JVM plus the standard libraries needed to run a program. The JDK is the JRE plus development tools such as `javac`, which compiles source code.

Q: Is Java compiled or interpreted?
A: Both. `javac` compiles source to bytecode. The JVM then interprets some bytecode and compiles hot code to machine code at run time, a process called just-in-time compilation.

Q: Why is Java called platform-independent?
A: The compiled bytecode runs on any machine that has a JVM. The source code itself does not change between operating systems.

### Primitive types

| Type | Size | Example | Default value |
|---|---|---|---|
| `byte` | 8 bits | `byte b = 100;` | 0 |
| `short` | 16 bits | `short s = 3000;` | 0 |
| `int` | 32 bits | `int n = 42;` | 0 |
| `long` | 64 bits | `long big = 10000000000L;` | 0L |
| `float` | 32 bits | `float f = 3.14f;` | 0.0f |
| `double` | 64 bits | `double d = 3.14;` | 0.0 |
| `char` | 16 bits, unsigned | `char c = 'A';` | `'\u0000'` |
| `boolean` | JVM-defined | `boolean ok = true;` | false |

Q: What is the difference between `==` and `equals()`?
A: For primitives, `==` compares values. For objects, `==` compares references, which means whether two variables point to the same object. `equals()` compares the content, if the class overrides it. `String` overrides `equals()`.

### Strings, the string pool and `Integer` caching

:::trap
Interviewers often ask for the output of comparisons between wrapper objects. Do not guess. Remember two rules: literal strings are pooled, and `Integer` values from -128 to 127 are cached.
:::

```java
public class Main {
    public static void main(String[] args) {
        String a = "java";
        String b = "java";
        String c = new String("java");
        System.out.println(a == b);
        System.out.println(a == c);
        System.out.println(a.equals(c));

        Integer x = 127;
        Integer y = 127;
        Integer p = 128;
        Integer q = 128;
        System.out.println(x == y);
        System.out.println(p == q);
    }
}
```

```output
true
false
true
true
false
```

Q: Why are strings immutable in Java?
A: Once created, the characters of a `String` cannot change. This makes strings safe to share, safe as hash keys, and lets the JVM reuse them from the string pool. To build text in a loop, use `StringBuilder`, which is mutable and avoids creating a new object on every change.

Q: `String` or `StringBuilder` for a loop that appends 10,000 times?
A: `StringBuilder`. Each `+` on a `String` creates a new object, so repeated concatenation copies more and more characters.

:::say
"A `String` is immutable, so every change creates a new object. I use `StringBuilder` when I build text in a loop, because it changes one object instead."
:::

### Keywords you must explain

- **`static`**: belongs to the class, not to any one object. A static method cannot use `this`.
- **`final`**: a final variable cannot be reassigned, a final method cannot be overridden, and a final class cannot be extended. `String` is a final class.
- **`this`**: refers to the current object. **`super`**: refers to the parent class.

## Object-oriented programming

Q: What are the four pillars of OOP?
A: Encapsulation hides an object's data behind methods. Abstraction exposes only what is needed. Inheritance lets a class reuse another class. Polymorphism lets one reference type call different behaviour depending on the actual object.

Q: Give a real-world example of encapsulation.
A: A bank account keeps `balance` private. Callers use `deposit()` and `withdraw()`, which check that the amount is positive and that there are enough funds. Callers cannot set the balance directly.

```java
public class Main {
    static class BankAccount {
        private int balance;

        void deposit(int amount) {
            if (amount <= 0) {
                throw new IllegalArgumentException("Amount must be positive");
            }
            balance += amount;
        }

        int getBalance() {
            return balance;
        }
    }

    public static void main(String[] args) {
        BankAccount acc = new BankAccount();
        acc.deposit(500);
        try {
            acc.deposit(-10);
        } catch (IllegalArgumentException e) {
            System.out.println(e.getMessage());
        }
        System.out.println(acc.getBalance());
    }
}
```

```output
Amount must be positive
500
```

### Abstract class or interface?

| Point | Abstract class | Interface |
|---|---|---|
| Purpose | Shared base with some implemented code | A contract of behaviour |
| Fields | Any kind | Constants only (`public static final`) |
| Methods | Abstract and concrete | Abstract by default, with `default` and `static` methods since Java 8 |
| Inheritance | A class can extend only one abstract class | A class can implement many interfaces |
| Constructors | Yes | No |

Q: When would you choose an interface?
A: When unrelated classes must share a capability, such as `Comparable` for sorting, or when I want to swap implementations, such as a payment gateway that can be real or a test double.

Q: Can a class have a constructor in an abstract class?
A: Yes. The constructor runs when a subclass is created, so the abstract class can set up shared state.

### Overloading versus overriding

This is the most common OOP question. Be exact about compile time and run time.

| Point | Overloading | Overriding |
|---|---|---|
| Where | Same class, or subclass with a different parameter list | Subclass with the same signature |
| Chosen | At compile time, from the declared parameter types | At run time, from the actual object type |
| Return type | Can differ | Must be the same, or a covariant subtype |
| Annotation | Not needed | `@Override`, which the compiler checks |

```java
public class Main {
    static class Animal {
        String sound() {
            return "...";
        }

        void show(int x) {
            System.out.println("Animal int " + x);
        }

        static String kind() {
            return "animal";
        }
    }

    static class Dog extends Animal {
        @Override
        String sound() {
            return "Woof";
        }

        void show(long x) {
            System.out.println("Dog long " + x);
        }

        static String kind() {
            return "dog";
        }
    }

    public static void main(String[] args) {
        Animal a = new Dog();
        System.out.println(a.sound());
        a.show(5);
        System.out.println(Animal.kind());
        System.out.println(Dog.kind());
    }
}
```

```output
Woof
Animal int 5
animal
dog
```

:::trap
`Dog.show(long)` is an overload, not an override. The reference type `Animal` has only `show(int)`, so the call `a.show(5)` uses it, and the method in `Dog` is never called. `Dog.kind()` does not override `Animal.kind()` either; it hides it, and static methods are chosen by the reference type.
:::

Q: Can you override a static method?
A: No. A static method in a subclass with the same signature hides the parent method. The parent method is still chosen when you call it through a parent reference.

### Constructors, `this` and `super`

When you create a `Child`, Java runs the parent constructor first. If you do not call `super(...)` yourself, the compiler inserts a call to the no-argument parent constructor.

```java
public class Main {
    static class Base {
        Base() {
            System.out.println("Base constructor");
        }
    }

    static class Child extends Base {
        Child() {
            System.out.println("Child constructor");
        }
    }

    public static void main(String[] args) {
        new Child();
    }
}
```

```output
Base constructor
Child constructor
```

### Access modifiers

| Modifier | Same class | Same package | Subclass in another package | Anywhere |
|---|---|---|---|---|
| `private` | Yes | No | No | No |
| (default, none written) | Yes | Yes | No | No |
| `protected` | Yes | Yes | Yes | No |
| `public` | Yes | Yes | Yes | Yes |

:::study
Explain each modifier with one real example from your projects, such as a `private` database context or a `public` API controller. If you cannot name one, use a sample from this chapter.
:::

## Collections

Collections hold groups of objects. Interviewers ask which one to use for a given need, so learn the purpose of each and its main cost.

| Need | Choose | Why |
|---|---|---|
| Ordered list, fast index access | `ArrayList` | Backed by an array, O(1) get by index |
| Frequent insert or delete in the middle | `LinkedList` | O(1) once you have a node, but O(n) to find it |
| Unique items, no order | `HashSet` | O(1) average add and contains |
| Unique items, insertion order | `LinkedHashSet` | Keeps the order items were added |
| Unique items, sorted | `TreeSet` | Sorted by natural order or a comparator, O(log n) |
| Key to value, fast lookup | `HashMap` | O(1) average get and put |
| Key to value, keep insertion order | `LinkedHashMap` | Keeps the order keys were added |
| Key to value, sorted by key | `TreeMap` | Sorted keys, O(log n) |

Q: Why is `HashMap` O(1) on average but not always?
A: A hash function sends each key to a bucket. If many keys share a bucket, lookups scan that bucket. With a good hash function and a load factor of 0.75, buckets stay short. Since Java 8, a long bucket becomes a tree, so the worst case is O(log n) rather than O(n).

### The `equals` and `hashCode` contract

If two objects are equal by `equals()`, they must return the same `hashCode()`. A hash-based collection looks at the hash first. If you override `equals` and not `hashCode`, two equal objects can land in different buckets, and the set contains duplicates.

```java
import java.util.HashSet;
import java.util.Set;

public class Main {
    static class Point {
        final int x;
        final int y;

        Point(int x, int y) {
            this.x = x;
            this.y = y;
        }

        @Override
        public boolean equals(Object o) {
            if (this == o) {
                return true;
            }
            if (!(o instanceof Point)) {
                return false;
            }
            Point p = (Point) o;
            return x == p.x && y == p.y;
        }
    }

    public static void main(String[] args) {
        Set<Point> set = new HashSet<>();
        set.add(new Point(1, 2));
        set.add(new Point(1, 2));
        System.out.println(set.size());
    }
}
```

```output
2
```

The output is 2 because `hashCode` was not overridden, so each object has its own identity hash. The fix is to add `public int hashCode() { return java.util.Objects.hash(x, y); }`. Then the set size is 1.

:::interviewer
Interviewers often ask why `equals` alone is not enough. Answer: hash-based collections use `hashCode` to find the bucket, then `equals` to confirm a match. If the hash codes differ, `equals` is never called.
:::

### `ArrayList` and `ConcurrentModificationException`

Removing from a list inside a for-each loop throws `ConcurrentModificationException`, because the iterator detects that the list changed. Use `Iterator.remove()` or `removeIf`.

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Iterator;
import java.util.List;

public class Main {
    public static void main(String[] args) {
        List<Integer> nums = new ArrayList<>(Arrays.asList(1, 2, 3, 4, 5, 6));
        Iterator<Integer> it = nums.iterator();
        while (it.hasNext()) {
            if (it.next() % 2 == 0) {
                it.remove();
            }
        }
        System.out.println(nums);
    }
}
```

```output
[1, 3, 5]
```

### Sorting with `Comparable` and `Comparator`

`Comparable` gives a class its natural order, and you implement `compareTo` on the class. `Comparator` gives an external order, and you can have many of them.

```java
import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;

public class Main {
    static class Student implements Comparable<Student> {
        final String name;
        final int marks;

        Student(String name, int marks) {
            this.name = name;
            this.marks = marks;
        }

        @Override
        public int compareTo(Student other) {
            return Integer.compare(this.marks, other.marks);
        }

        @Override
        public String toString() {
            return name + ":" + marks;
        }
    }

    public static void main(String[] args) {
        List<Student> list = new ArrayList<>();
        list.add(new Student("Asha", 82));
        list.add(new Student("Ravi", 75));
        list.add(new Student("Meera", 91));
        Collections.sort(list);
        System.out.println(list);
        list.sort(Comparator.comparing((Student s) -> s.name));
        System.out.println(list);
    }
}
```

```output
[Ravi:75, Asha:82, Meera:91]
[Asha:82, Meera:91, Ravi:75]
```

:::tip
When you say "I sort by marks", add "using `compareTo` for the natural order, and a `Comparator` when I need a different order." This shows you know both tools.
:::

## Exception handling

Q: What is the exception hierarchy?
A: `Throwable` is the root. `Error` covers serious JVM problems that application code should not catch, such as `OutOfMemoryError`. `Exception` covers recoverable conditions. Below `Exception`, `RuntimeException` and its subclasses are unchecked. Other subclasses such as `IOException` are checked.

:::flow Exception hierarchy
Throwable -> Exception -> RuntimeException (unchecked, e.g. NullPointerException)
Throwable -> Exception -> IOException (checked, must be handled or declared)
Throwable -> Error (serious JVM problems, not normally caught)
:::

Q: Checked or unchecked, and why does it matter?
A: A checked exception must be caught or declared with `throws`. The compiler enforces this, so the caller knows the risk. An unchecked exception is a programming error or a condition the code cannot reasonably recover from, and the compiler does not force handling.

Q: `throw` or `throws`?
A: `throw` raises an exception inside a method. `throws` declares in the method signature that the method may raise a checked exception.

### try, catch, finally and try-with-resources

```java
public class Main {
    static class Res implements AutoCloseable {
        @Override
        public void close() {
            System.out.println("closed");
        }
    }

    public static void main(String[] args) {
        try (Res r = new Res()) {
            System.out.println("work");
            throw new RuntimeException("boom");
        } catch (RuntimeException e) {
            System.out.println("caught " + e.getMessage());
        } finally {
            System.out.println("finally");
        }
    }
}
```

```output
work
closed
caught boom
finally
```

Q: When does a resource in try-with-resources get closed?
A: After the try block finishes, whether normally or by an exception, and before any catch or finally block runs. This is why it is safer than closing in `finally` by hand.

:::trap
A `return` in `finally` overrides a `return` in `try`. The following code prints "finally runs" and then `1`, because the `try` value is returned. The `finally` method returns `2`, which is almost never what you want, and most compilers warn about it.
:::

```java
public class Main {
    static int f() {
        try {
            return 1;
        } finally {
            System.out.println("finally runs");
        }
    }

    static int g() {
        try {
            return 1;
        } finally {
            return 2;
        }
    }

    public static void main(String[] args) {
        System.out.println(f());
        System.out.println(g());
    }
}
```

```output
finally runs
1
2
```

### Custom exceptions

Create a custom exception when a caller needs to handle a specific business rule, such as insufficient funds. Extend `Exception` for a checked exception, or `RuntimeException` for an unchecked one.

```java
public class Main {
    static class InsufficientFundsException extends Exception {
        InsufficientFundsException(String message) {
            super(message);
        }
    }

    static void withdraw(int balance, int amount) throws InsufficientFundsException {
        if (amount > balance) {
            throw new InsufficientFundsException("Need " + (amount - balance) + " more");
        }
        System.out.println("Withdrawn " + amount);
    }

    public static void main(String[] args) {
        try {
            withdraw(100, 30);
            withdraw(100, 150);
        } catch (InsufficientFundsException e) {
            System.out.println(e.getMessage());
        }
    }
}
```

```output
Withdrawn 30
Need 50 more
```

:::say
"I use checked exceptions for conditions the caller should handle, such as a missing record, and unchecked exceptions for programming errors such as a null argument."
:::

## Java 8 features and multithreading basics

### Lambdas and streams

Q: What is a lambda?
A: A short way to write an implementation of a functional interface, which is an interface with one abstract method. `n -> n * n` is a `Function`.

```java
import java.util.Arrays;
import java.util.List;
import java.util.stream.Collectors;

public class Main {
    public static void main(String[] args) {
        List<Integer> nums = Arrays.asList(5, 12, 7, 20, 3);
        List<Integer> evenSquares = nums.stream()
                .filter(n -> n % 2 == 0)
                .map(n -> n * n)
                .collect(Collectors.toList());
        System.out.println(evenSquares);
    }
}
```

```output
[144, 400]
```

Q: What does a stream do?
A: It describes a pipeline over a collection: a source, zero or more intermediate operations such as `filter` and `map`, and a terminal operation such as `collect` or `forEach`. Nothing runs until the terminal operation is called.

Q: What is `Optional` for?
A: To represent a value that might be absent without returning `null`. Use `orElse` or `orElseThrow` to decide what happens when it is empty.

### Threads and synchronisation

Q: How do you create a thread in Java?
A: Either extend `Thread`, or pass a `Runnable` to `new Thread(...)`. Implementing `Runnable` is usually better, because the class can still extend another class, and you can reuse the task with an executor. Call `start()` to run a thread. Calling `run()` directly does not start a new thread.

Q: What is a race condition?
A: Two threads read and write shared data at the same time, so the result depends on timing. `count++` looks like one step, but it is a read, an add and a write.

```java
public class Main {
    private static int count = 0;

    private static synchronized void inc() {
        count++;
    }

    public static void main(String[] args) throws InterruptedException {
        Runnable task = () -> {
            for (int i = 0; i < 10000; i++) {
                inc();
            }
        };
        Thread t1 = new Thread(task);
        Thread t2 = new Thread(task);
        t1.start();
        t2.start();
        t1.join();
        t2.join();
        System.out.println(count);
    }
}
```

```output
20000
```

Without `synchronized`, the total can be less than 20000 because increments are lost. The `join` calls make the main thread wait until both workers finish.

:::key
- Know the JVM pipeline, the difference between `==` and `equals`, and why strings are immutable.
- For overloading and overriding, say whether the choice happens at compile time or run time.
- Override `hashCode` whenever you override `equals`.
- Checked exceptions are enforced by the compiler; `finally` runs even when `try` returns.
- Use `synchronized` or a concurrent collection when threads share data.
:::

### Self-test

- [ ] I can explain JDK, JRE and JVM in one sentence each.
- [ ] I can predict the output of the string pool and `Integer` cache example.
- [ ] I can state why `Dog.show(long)` is not called in the overloading example.
- [ ] I can explain why `equals` without `hashCode` breaks a `HashSet`.
- [ ] I can write a custom checked exception and catch it.
- [ ] I can explain why the counter needs `synchronized`.
