# Chapter 5: Exception Handling

An exception is an event that disrupts the normal flow of a program, such as a missing file, a network timeout or an invalid argument. Java represents exceptions as objects and uses `try`, `catch`, `finally` and `throw` to handle them. Good exception handling is a frequent interview topic because it reveals whether a candidate writes reliable code or hides failures.

## 5.1 The exception hierarchy

Everything that can be thrown extends `Throwable`. It splits into two branches: `Error`, which signals serious problems the application usually cannot recover from, and `Exception`, which signals conditions an application may handle. Subclasses of `RuntimeException` are **unchecked**; all other `Exception` subclasses are **checked**.

```diagram Throwable hierarchy
Throwable (every object that can be thrown)
v
Error: OutOfMemoryError, StackOverflowError | Exception
v
*Checked exceptions: IOException, SQLException, ClassNotFoundException | *Unchecked: RuntimeException (NullPointerException, IllegalArgumentException, ArithmeticException)
```

## 5.2 Checked vs unchecked

A **checked** exception must either be caught or declared in the method signature with `throws`. The compiler enforces this. It represents an expected external failure, such as a file that may not exist. An **unchecked** exception does not have to be declared. It usually indicates a programming error, such as dereferencing `null` or passing an invalid index.

| Aspect | Checked | Unchecked |
|---|---|---|
| Base class | `Exception` (not `RuntimeException`) | `RuntimeException` |
| Compiler enforces handling | Yes | No |
| Typical cause | External condition (I/O, database, network) | Programming error or invalid argument |
| Example | `IOException` | `NullPointerException` |

## 5.3 How control flows through try, catch and finally

```diagram Exception control flow
try block runs -> exception thrown? -> matching catch block runs -> finally block (always) -> code after the statement
```

- If no exception occurs, the `catch` blocks are skipped, and `finally` still runs.
- If an exception occurs and a matching `catch` exists, that block runs, then `finally`.
- If no `catch` matches, `finally` runs and the exception propagates to the caller.
- `finally` is skipped only if the JVM stops (for example through `System.exit()`) or the thread is killed.

## 5.4 try-with-resources

Resources that implement `AutoCloseable` (such as streams, readers and JDBC connections) can be declared in the `try` header. The runtime closes them automatically in reverse order of declaration, before any `catch` or `finally` block runs. If the body and `close()` both throw, the close exception is added as **suppressed** to the primary exception, available through `getSuppressed()`.

```java
try (BufferedReader reader = new BufferedReader(new FileReader("marks.txt"))) {
    System.out.println(reader.readLine());
} catch (IOException e) {
    System.err.println("Could not read file: " + e.getMessage());
}
```

## 5.5 throw, throws and custom exceptions

`throw` raises an exception object. `throws` declares the checked exceptions a method may raise. Create a custom exception by extending `Exception` (checked) or `RuntimeException` (unchecked), and provide constructors that accept a message and a cause.

Use a checked exception when the caller can reasonably recover, such as "insufficient balance, try a smaller amount". Use an unchecked exception for programming errors and for failures the caller cannot fix at that point.

## 5.6 Exception chaining and good messages

When you translate a low-level exception into a higher-level one, keep the original as the **cause**: `throw new OrderException("Could not save order " + id, e);`. The stack trace then shows both layers. Messages should describe what failed and include the relevant identifier, but must not reveal passwords or personal data.

> **Real-World Example:** A banking service calls a payment gateway over HTTP. A timeout raises a low-level `SocketTimeoutException`. The service catches it, logs the order ID and the cause, and throws a domain-specific `PaymentUnavailableException` to the controller, which returns HTTP 503. The customer sees a clear message, and the operations team sees the root cause in the logs.

> **Common Mistake:** Writing `catch (Exception e) { }`, which swallows every failure silently. The program continues in an invalid state and the bug appears far away from its cause. At minimum log the exception with its stack trace; better, catch only the exceptions you can handle.

> **Interview Tip:** Mention that you should catch the most specific exception first and that `catch` order matters. The compiler rejects a `catch (Exception)` placed before `catch (IOException)` because the second catch can never be reached.

## 5.7 Interview questions: Exception handling

Q: What is an exception?
A: An exception is an object that represents an abnormal event during execution. When one is thrown, normal control flow stops and the JVM looks for a matching `catch` block up the call stack. If none is found, the thread terminates and the stack trace is printed.

Q: What is the difference between checked and unchecked exceptions?
A: Checked exceptions extend `Exception` but not `RuntimeException`, and the compiler forces callers to handle or declare them. Unchecked exceptions extend `RuntimeException`; they are not enforced and usually indicate programming errors.

Q: What is the difference between `Error` and `Exception`?
A: Both extend `Throwable`. `Error` represents serious conditions, such as `OutOfMemoryError` or `StackOverflowError`, that applications should not normally catch. `Exception` represents conditions that a program can anticipate and handle.

Q: What is the difference between `throw` and `throws`?
A: `throw` is a statement that throws a specific exception object. `throws` is a clause in a method signature that declares the checked exceptions the method might throw, so callers know to handle them.

Q: Does `finally` always execute?
A: Almost always. It runs after `try` whether an exception occurred or not, and even after a `return` in the `try` block. It does not run if the JVM exits, for example through `System.exit()`, or if the JVM crashes.

Q: Can a `try` block exist without a `catch` block?
A: Yes. A `try` can be paired with `finally` only, which is useful for cleanup. Since Java 7, `try` can also be used with resources and no `catch`, and the resources are closed automatically.

Q: What is try-with-resources?
A: A form of `try` where resources implementing `AutoCloseable` are declared in the header. The runtime closes them automatically in reverse order, even when an exception occurs. This replaces the older, error-prone pattern of closing in `finally`.

Q: What is multi-catch?
A: A single `catch` block that handles several unrelated exception types separated by `|`, such as `catch (IOException | SQLException e)`. The alternatives cannot be subclasses of one another, and the variable `e` is implicitly final.

Q: Why does the order of `catch` blocks matter?
A: The first matching `catch` block runs, so specific exceptions must come before general ones. Putting `catch (Exception e)` before `catch (IOException e)` is a compile-time error because the second block is unreachable.

Q: How do you create a custom exception?
A: Extend `Exception` for a checked exception or `RuntimeException` for an unchecked one. Provide constructors that accept a message and a cause, and pass them to `super(message, cause)`. Give the class a name that describes the business failure, such as `InsufficientBalanceException`.

Q: What is exception chaining?
A: Wrapping one exception inside another while keeping the original as its cause, using `new Exception(message, cause)` or `initCause`. It preserves the root cause in the stack trace while letting the caller see a higher-level exception.

Q: What is a `NullPointerException`, and how do you avoid it?
A: It is thrown when you use a reference that is `null`, such as calling a method on it. Avoid it by validating inputs, initialising fields, returning empty collections instead of `null`, using `Objects.requireNonNull` for early failure, and using `Optional` for values that may be absent.

Q: What is the difference between `ClassNotFoundException` and `NoClassDefFoundError`?
A: `ClassNotFoundException` is a checked exception thrown when a class is loaded by name, for example through `Class.forName`, and cannot be found on the classpath. `NoClassDefFoundError` is an error thrown when a class that was available at compile time is missing at run time, or when its static initialisation failed earlier.

Q: What is the risk of catching `Exception` or `Throwable` broadly?
A: It hides unexpected failures, including programming errors such as `NullPointerException`, and can make the program continue in an invalid state. Catch the most specific exception you can handle, and let others propagate to a central handler.

Q: What does `return` inside `finally` do?
A: It overrides both the return value of the `try` block and any exception that was in flight, so the exception is silently discarded. Java compilers warn about this. Avoid returning or throwing from a `finally` block.

> **Key Takeaways**
> - Checked exceptions are for recoverable external failures; unchecked exceptions are for programming errors.
> - Use try-with-resources for anything that must be closed.
> - Catch specific exceptions, never swallow them, and keep the cause when you wrap them.
> - Never return from a `finally` block; it hides the original exception.
