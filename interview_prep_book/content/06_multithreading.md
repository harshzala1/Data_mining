# Chapter 6: Multithreading and Concurrency

A **thread** is the smallest unit of execution scheduled by the operating system or the JVM. A Java program starts with a main thread and can create more threads that share the same heap. Multithreading makes servers responsive and uses multi-core CPUs well, but shared mutable data must be protected, or the program produces wrong results. Interviewers test this with questions on race conditions, `synchronized`, `volatile`, deadlock and the executor framework.

## 6.1 Threads and processes

A **process** is a running program with its own address space. A **thread** lives inside a process and shares its heap, open files and code, but has its own stack and program counter. Creating a thread is much cheaper than creating a process, and context switching between threads is faster, but shared state creates the problems of concurrency.

## 6.2 Creating and starting threads

Three common ways exist:

1. **Extend `Thread`** and override `run()`. This is simple but uses up the single inheritance slot.
2. **Implement `Runnable`** and pass it to `new Thread(runnable)`. This separates the task from the thread and is preferred.
3. **Use an `ExecutorService`** to submit `Runnable` or `Callable<V>` tasks to a pool. This is the modern default in production code.

Calling `start()` creates a new thread that runs `run()`. Calling `run()` directly simply executes the method in the current thread, which is a common beginner mistake. Calling `start()` twice throws `IllegalThreadStateException`.

## 6.3 Thread lifecycle

```diagram Thread lifecycle
NEW (constructed) -> start() -> RUNNABLE (ready or running on the CPU)
v
BLOCKED (waiting for a monitor lock) | WAITING (wait, join, park) | TIMED_WAITING (sleep, timed wait or join)
v
RUNNABLE again -> run() returns or throws -> TERMINATED
```

## 6.4 Race conditions and `synchronized`

A **race condition** occurs when the result depends on the timing of threads. The classic example is `count++`, which is actually three steps (read, add, write). Two threads can read the same value and both write back the same result, losing an increment.

`synchronized` provides **mutual exclusion** through a monitor (intrinsic lock) attached to an object. A thread must acquire the lock before entering a `synchronized` block or method, and it releases the lock on exit, even when an exception occurs. Monitors are re-entrant: a thread that already holds a lock can acquire it again. A `static synchronized` method locks the class object instead of an instance.

```java
class Counter {
    private int count = 0;

    public synchronized void increment() {  // one thread at a time per Counter
        count++;
    }

    public synchronized int get() {
        return count;
    }
}
```

## 6.5 `volatile`, atomic classes and visibility

`volatile` guarantees **visibility**: a write by one thread is seen by other threads reading the field, and it prevents certain reorderings. It does **not** make compound actions atomic, so `volatile int count; count++;` is still a race. For atomic updates use `AtomicInteger` (or `AtomicLong`, `AtomicReference`). These classes use hardware compare-and-set (CAS) operations, so they avoid locking for simple counters.

## 6.6 Waiting and signalling

`wait()`, `notify()` and `notifyAll()` are methods of `Object`. They must be called while holding the object's monitor. `wait()` releases the monitor and suspends the thread until another thread calls `notify` or `notifyAll` on the same object. Always wait in a loop that re-checks the condition, because of spurious wake-ups.

`Thread.sleep()` pauses the current thread for a time but **keeps** any locks it holds. `wait()` releases the lock.

## 6.7 Deadlock

A **deadlock** happens when threads wait for each other forever. Four conditions must all hold: mutual exclusion, hold and wait, no preemption (a lock cannot be taken away), and circular wait. The usual prevention is to break circular wait by always acquiring locks in the same global order.

```diagram Deadlock with circular wait
Thread A: holds lock 1, waits for lock 2 -> Thread B: holds lock 2, waits for lock 1 -> circular wait, neither proceeds
```

## 6.8 Executors and thread pools

Creating a new thread for every task is expensive. A **thread pool** reuses a fixed or bounded set of worker threads. `ExecutorService` manages the pool, and `Future` or `CompletableFuture` represents the result of a task.

```diagram Executor framework flow
Client submits Runnable or Callable -> ExecutorService -> *Task queue (BlockingQueue)
v
Worker threads (fixed pool): Thread-1 | Thread-2 | Thread-3
v
Future or CompletableFuture: returns result or exception to the caller
```

- `Executors.newFixedThreadPool(n)` runs at most `n` tasks at once. Its queue is unbounded, so a flood of tasks can exhaust memory.
- `Executors.newCachedThreadPool()` creates threads as needed and can create too many under load.
- `Executors.newVirtualThreadPerTaskExecutor()` (Java 21) creates a cheap virtual thread per task.

## 6.9 Virtual threads (Java 21)

Virtual threads are lightweight threads scheduled by the JVM on a small number of OS threads (carrier threads). A blocking call, such as a network read, unmounts the virtual thread so the carrier can run another. This allows millions of concurrent blocking tasks with simple, synchronous code. In Java 21, a virtual thread that blocks inside a `synchronized` block is pinned to its carrier; later releases removed most of that limitation (JEP 491 in Java 24).

> **Real-World Example:** A food-delivery backend receives an order, calls the payment service, the restaurant service and the notification service. Calling the three in parallel with `CompletableFuture.supplyAsync` cuts latency from about 1.5 seconds to about 0.6 seconds. Shared data (such as a retry counter) is updated through `AtomicInteger`, and the thread pool is bounded so a traffic spike cannot exhaust memory.

> **Common Mistake:** Calling `run()` instead of `start()` and then claiming that the code is multithreaded. Also common: assuming `volatile` makes `count++` safe. Both mistakes are easy to spot in an interviewer's follow-up question.

> **Interview Tip:** When explaining a race condition, always show the read-modify-write sequence with two threads and the lost update. Then give the fix: `synchronized`, `AtomicInteger` or a lock, with a one-sentence reason for your choice.

## 6.10 Interview questions: Multithreading

Q: What is the difference between a process and a thread?
A: A process is an independent running program with its own memory space. A thread is a unit of execution within a process; threads share the process's heap and resources but have their own stacks. Context switches between threads are cheaper than between processes.

Q: What are the ways to create a thread in Java?
A: Extend `Thread`, implement `Runnable`, or implement `Callable` and run it through an `ExecutorService`. Implementing `Runnable` is preferred because it separates the task from the thread and leaves the class free to extend another class.

Q: What is the difference between `start()` and `run()`?
A: `start()` allocates a new thread and makes it execute `run()` concurrently. Calling `run()` directly executes the code in the current thread, so no concurrency occurs. Calling `start()` on a thread that has already been started throws `IllegalThreadStateException`.

Q: What is the difference between `Runnable` and `Callable`?
A: `Runnable.run()` returns nothing and cannot throw checked exceptions. `Callable<V>.call()` returns a value of type `V` and can throw checked exceptions. Both are used with executors; `Callable` results are retrieved through a `Future`.

Q: What is a race condition?
A: A situation where the outcome depends on the unpredictable order in which threads run. For example, two threads incrementing a shared counter without synchronisation can both read the value 5 and write 6, losing one increment.

Q: What does the `synchronized` keyword do?
A: It acquires the monitor lock of an object (or the class, for static methods) before running the code, and releases it afterwards, even if an exception is thrown. Only one thread can hold a given monitor at a time, which guarantees mutual exclusion and makes changes to shared state visible to the next thread that acquires the lock.

Q: What does `volatile` guarantee, and what does it not guarantee?
A: It guarantees visibility: writes to the variable are visible to all threads that subsequently read it, and certain reorderings are prevented. It does not guarantee atomicity of compound operations such as `count++` or check-then-act sequences. Use atomic classes or locks for those.

Q: What is the difference between `wait()` and `sleep()`?
A: `wait()` is a method of `Object`, must be called while holding the object's monitor, and releases that monitor while waiting. `sleep()` is a static method of `Thread` that pauses for a duration and keeps any locks it holds. `wait` is for coordination between threads; `sleep` is for pausing.

Q: Why must `wait()` be called inside a loop?
A: A thread can wake up without being notified (a spurious wake-up), and another thread may have changed the condition before the waiting thread reacquired the lock. Re-checking the condition in a `while` loop ensures the thread proceeds only when the condition is actually true.

Q: What is a deadlock, and how do you prevent it?
A: A deadlock is a state in which threads wait forever for locks held by each other. It requires mutual exclusion, hold-and-wait, no preemption and circular wait. Prevent it by acquiring locks in a consistent global order, by using `tryLock` with a timeout, or by minimising the scope of locks.

Q: What are starvation and livelock?
A: Starvation means a thread never gets the resources it needs because other threads are always preferred, for example with unfair locks. Livelock means threads keep responding to each other and changing state but make no progress, like two people repeatedly stepping aside in a corridor.

Q: What is a thread pool, and why use one?
A: A thread pool is a managed set of reusable worker threads that execute submitted tasks. It avoids the cost of creating a thread per task, bounds the number of concurrent threads, and provides queuing and lifecycle management. Use `ExecutorService` to create and submit to pools.

Q: What risks come with `Executors.newFixedThreadPool` and `newCachedThreadPool`?
A: The fixed pool uses an unbounded queue, so tasks can pile up and exhaust memory if they arrive faster than they are processed. The cached pool creates a new thread whenever no idle one exists, which can create too many threads under load. In production, prefer a `ThreadPoolExecutor` with a bounded queue and a rejection policy.

Q: What is the difference between `Future` and `CompletableFuture`?
A: `Future` represents a pending result that you retrieve with a blocking `get()`; it cannot be chained or combined easily. `CompletableFuture` (Java 8) supports non-blocking callbacks, chaining with `thenApply` and `thenCompose`, combining several futures, and handling errors with `exceptionally`.

Q: What are atomic classes and how do they work?
A: `AtomicInteger`, `AtomicLong` and `AtomicReference` provide lock-free atomic operations such as `incrementAndGet` and `compareAndSet`. They use hardware compare-and-set instructions. They are efficient for single variables with contention but do not replace locks for multi-variable invariants.

Q: What is the difference between `ReentrantLock` and `synchronized`?
A: Both are re-entrant mutual-exclusion locks. `ReentrantLock` offers extra features: `tryLock` with a timeout, interruptible locking with `lockInterruptibly`, optional fairness, and multiple condition queues. `synchronized` is simpler and is released automatically; a `ReentrantLock` must be released in a `finally` block.

Q: How do you implement the producer-consumer pattern in Java?
A: Use a `BlockingQueue` such as `ArrayBlockingQueue`. Producers call `put`, which blocks when the queue is full, and consumers call `take`, which blocks when it is empty. The queue handles all the synchronisation, so no explicit `wait` or `notify` is needed.

Q: What is the difference between `CountDownLatch` and `CyclicBarrier`?
A: `CountDownLatch` is initialised with a count; threads call `countDown()` and waiting threads proceed when the count reaches zero. It cannot be reset. `CyclicBarrier` makes a fixed group of threads wait for each other at a barrier point, and it can be reused for the next round.

Q: What are virtual threads, and why do they matter?
A: Virtual threads (Java 21) are lightweight threads managed by the JVM rather than one-to-one with OS threads. They are cheap to create, so you can run very many blocking tasks using simple synchronous code. They suit I/O-heavy servers; they do not make CPU-bound work faster.

Q: What are the thread states in Java?
A: `NEW` (created but not started), `RUNNABLE` (ready or running), `BLOCKED` (waiting to enter a `synchronized` block), `WAITING` (waiting indefinitely for another thread), `TIMED_WAITING` (waiting for a set time), and `TERMINATED` (finished). `Thread.getState()` returns the current value.

> **Key Takeaways**
> - `start()` creates a thread; `run()` does not.
> - Race conditions come from unsynchronised read-modify-write; `synchronized` and atomic classes fix them.
> - `volatile` gives visibility, not atomicity.
> - Use executors with bounded queues; know `Future`, `CompletableFuture` and `BlockingQueue`.
> - Prevent deadlock by consistent lock ordering.
