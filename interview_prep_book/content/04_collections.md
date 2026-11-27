# Chapter 4: Collections Framework

The Java Collections Framework (JCF) is a set of interfaces and classes in `java.util` that store and process groups of objects. Almost every Java program uses it, and interviewers test it heavily: they ask which collection to choose, how `HashMap` works internally, and what the `equals` and `hashCode` contract requires. This chapter focuses on those decisions.

## 4.1 The hierarchy

Note that `Map` is **not** a subtype of `Collection`. It is a separate interface, but it is part of the framework.

```diagram Collections framework hierarchy
Iterable (for-each loop support)
v
Collection
v
List (ordered, duplicates allowed) | Set (no duplicates) | Queue / Deque (FIFO or LIFO)
v
ArrayList, LinkedList, Vector | HashSet, LinkedHashSet, TreeSet | ArrayDeque, PriorityQueue
```

```diagram Map family (separate from Collection)
Map (key to value, unique keys)
v
*HashMap (fastest, no order) | LinkedHashMap (insertion order) | TreeMap (sorted by key)
```

## 4.2 Choosing the right collection

| Need | Good choice | Why |
|---|---|---|
| Ordered list, frequent reads by index | `ArrayList` | Backed by an array; `get(i)` is O(1) |
| Frequent insert or delete at both ends | `ArrayDeque` | Resizable circular array; faster than `LinkedList` in practice |
| Unique elements, no order needed | `HashSet` | Average O(1) add, remove and contains |
| Unique elements, insertion order kept | `LinkedHashSet` | Adds order tracking to a hash set |
| Unique elements, sorted | `TreeSet` | Red-black tree; O(log n) operations |
| Key-value lookup | `HashMap` | Average O(1) get and put |
| Key-value, sorted by key | `TreeMap` | O(log n), supports range views such as `headMap` |
| Process smallest (or largest) first | `PriorityQueue` | Binary heap; `poll()` is O(log n) |

Approximate complexities for the common operations:

| Structure | get / contains | add / put (average) | remove (average) | Notes |
|---|---|---|---|---|
| `ArrayList` | O(1) by index; O(n) by value | O(1) amortised at the end; O(n) in the middle | O(n) | Grows by about 50% when full |
| `LinkedList` | O(n) | O(1) at either end | O(1) once located | Higher memory per element |
| `HashMap` | O(1) | O(1) | O(1) | Worst case O(log n) after treeification |
| `TreeMap` | O(log n) | O(log n) | O(log n) | Keys must be comparable or have a comparator |

## 4.3 How `HashMap` works internally

A `HashMap` stores entries in an array of buckets. When you call `put(key, value)`, it computes the key's `hashCode()`, spreads the high bits to reduce collisions, and maps the result to a bucket index using `hash & (n - 1)`, where `n` is the table size (always a power of two). If the bucket is empty, the entry is stored there. If it is not, the map compares keys with `equals()`: a match replaces the value, and a non-match appends a node to the bucket chain.

The default initial capacity is 16 and the default load factor is 0.75. When the number of entries exceeds 75% of the capacity, the table doubles and entries are redistributed. In Java 8 and later, a bucket with many collisions (eight or more nodes, once the table has at least 64 buckets) is converted into a balanced tree, which keeps the worst case at O(log n).

```diagram HashMap put operation
key.hashCode() -> spread high bits -> index = hash and (n minus 1) -> choose bucket
v
Empty bucket: store new node | Same key (equals() true): replace value | Different key: append to chain, treeify when long
```

## 4.4 The `equals` and `hashCode` contract

If two objects are equal according to `equals()`, they must return the same `hashCode()`. The reverse need not hold: unequal objects may share a hash code, which causes a collision but not an error. Hash-based collections depend on this contract. If you override `equals` but not `hashCode`, two logically equal keys may land in different buckets and `get` returns `null`.

Records generate both methods for you, and IDEs can generate them, but the fields used in `equals` must also be used in `hashCode`, and those fields should not change while the object is a key in a map or set.

## 4.5 Comparable and Comparator

`Comparable<T>` gives a class its natural order through one method, `compareTo`. `Comparator<T>` defines an external order and can be passed to `Collections.sort`, `List.sort`, `TreeMap` or `PriorityQueue`. Comparators are easy to compose: `Comparator.comparing(Student::getMarks).reversed().thenComparing(Student::getName)`.

## 4.6 Iterators and concurrent modification

Iterators created by `ArrayList`, `HashMap` and most other standard collections are **fail-fast**: they record a modification count and throw `ConcurrentModificationException` if the collection is structurally modified outside the iterator. The safe way to remove elements during iteration is `iterator.remove()`, or `removeIf(predicate)` in Java 8 and later.

Collections in `java.util.concurrent`, such as `ConcurrentHashMap` and `CopyOnWriteArrayList`, use **fail-safe** iterators that work on a snapshot or weakly consistent view and do not throw.

## 4.7 Immutable and wrapper collections

- `List.of`, `Set.of` and `Map.of` (Java 9+) return immutable collections. They reject `null` elements with `NullPointerException`, and `Set.of` and `Map.of` throw on duplicate elements.
- `Arrays.asList(...)` returns a fixed-size list backed by the array. You can `set` elements but `add` or `remove` throws `UnsupportedOperationException`.
- `Collections.unmodifiableList(list)` returns a read-only view. Changes made to the original list are still visible through the view.

## 4.8 Generics in collections

Generics let the compiler check element types. `List<String>` can only hold strings, so no cast is needed when reading. Generics are implemented with **type erasure**: the compiler removes type arguments, so `List<String>` and `List<Integer>` are the same class at run time. This is why you cannot write `new T[10]` or check `obj instanceof List<String>`.

Wildcards describe flexible parameter types. Use `? extends T` when a method only reads from a collection (producer) and `? super T` when it only writes into one (consumer). This is the PECS rule: Producer Extends, Consumer Super.

> **Real-World Example:** A web application caches user profiles to avoid repeated database calls. An LRU (least recently used) cache is needed. A `LinkedHashMap` created with `accessOrder = true` and an overridden `removeEldestEntry` method evicts the least recently used entry when the size exceeds the limit. This is a common fresher project and a frequent interview question.

> **Common Mistake:** Using a `List` for membership tests inside a loop, such as `if (list.contains(x))` in an O(n) loop, which makes the algorithm O(n²). Store the items in a `HashSet` for O(1) checks.

> **Interview Tip:** When asked "which collection?", name the requirement first (order, uniqueness, sorting, thread safety), then the choice, then the complexity. This shows structured thinking, which interviewers value more than a memorised list.

## 4.9 Interview questions: Collections

Q: What is the Java Collections Framework?
A: It is a unified architecture in `java.util` of interfaces (such as `List`, `Set`, `Queue`, `Map`), implementations (such as `ArrayList`, `HashSet`, `HashMap`) and algorithms (in the `Collections` utility class) for storing and processing groups of objects.

Q: What is the difference between `Collection` and `Collections`?
A: `Collection` is the root interface for lists, sets and queues. `Collections` is a utility class with static methods such as `sort`, `reverse`, `shuffle`, `max` and `unmodifiableList`. The names are similar but the purpose is different.

Q: What is the difference between `ArrayList` and `LinkedList`?
A: `ArrayList` is backed by an array: random access by index is O(1), but inserts in the middle are O(n). `LinkedList` is a doubly linked list: inserts and removals at either end are O(1), but access by index is O(n). In practice `ArrayList` is faster for most workloads, because of CPU cache behaviour.

Q: What is the difference between an array and an `ArrayList`?
A: An array has a fixed length set at creation and can hold primitives. An `ArrayList` resizes automatically and holds only object references, so primitives are boxed. Arrays are preferred when the size is known and performance is critical.

Q: What is the difference between `HashSet`, `LinkedHashSet` and `TreeSet`?
A: All three store unique elements. `HashSet` has no guaranteed order and gives the fastest operations. `LinkedHashSet` keeps insertion order. `TreeSet` keeps elements sorted by natural order or a comparator, with O(log n) operations, and does not accept `null` with natural ordering.

Q: What is the difference between `HashMap`, `Hashtable` and `ConcurrentHashMap`?
A: `HashMap` is not synchronised, allows one `null` key and multiple `null` values, and is the default choice. `Hashtable` is an old synchronised class that locks the whole table and does not allow `null` keys or values. `ConcurrentHashMap` is designed for concurrent access with fine-grained locking and does not allow `null` keys or values.

Q: How does `HashMap` work internally?
A: It uses an array of buckets. The key's `hashCode()` is spread and mapped to a bucket index. Keys in the same bucket form a chain, and `equals()` is used to find a matching key. The table doubles when it reaches 75% of its capacity. Long chains are converted to balanced trees in Java 8 and later.

Q: What is the `equals` and `hashCode` contract?
A: Equal objects must have equal hash codes. If you override `equals`, you must also override `hashCode` using the same fields. Violating this makes hash-based collections fail to find keys that are logically equal.

Q: What happens if you use a key class that overrides `equals` but not `hashCode`?
A: Two logically equal keys can receive different hash codes, so they can be stored in different buckets. A `get` with an equal key then returns `null`, and duplicates can appear in a `HashSet`. This is one of the most common bugs in Java code.

Q: What is the difference between `Comparable` and `Comparator`?
A: `Comparable` is implemented by the class itself and defines one natural ordering through `compareTo`. `Comparator` is a separate object that defines an ordering and can be supplied at the call site. A class can have one `Comparable` order but any number of comparators.

Q: What is a fail-fast iterator?
A: An iterator that detects structural modification of its collection during iteration and throws `ConcurrentModificationException`. Standard collections such as `ArrayList` and `HashMap` are fail-fast. The check is best-effort, so it does not guarantee detection in every case.

Q: How do you safely remove elements from a list while looping over it?
A: Use `Iterator.remove()`, which updates the iterator's state correctly, or call `list.removeIf(condition)`. Calling `list.remove()` inside an enhanced for-loop causes the exception.

Q: What is a `PriorityQueue`?
A: A queue that retrieves elements by priority rather than insertion order. It is implemented as a binary heap. By default it is a min-heap, so `poll()` returns the smallest element. `peek()` is O(1), while `offer` and `poll` are O(log n). Its iteration order is not sorted.

Q: Why should you use `ArrayDeque` instead of `Stack`?
A: `Stack` extends `Vector`, which is synchronised and has legacy methods that break the stack abstraction. `ArrayDeque` is a faster, unsynchronised double-ended queue that can be used as a stack with `push`, `pop` and `peek`.

Q: What is `Map.Entry`?
A: A nested interface representing a key-value pair within a map. You get entries with `map.entrySet()`. Iterating over entries is more efficient than iterating over keys and calling `get` for each one.

Q: What is the difference between `List.of`, `Arrays.asList` and `Collections.unmodifiableList`?
A: `List.of` creates a truly immutable list that rejects `null`. `Arrays.asList` creates a fixed-size list backed by an array, so `set` works but `add` fails. `Collections.unmodifiableList` is a read-only view; changes to the underlying list remain visible through it.

Q: What are generics, and why are they used in collections?
A: Generics parameterise classes and methods with types, such as `List<String>`. They move type errors from run time to compile time and remove the need for casts when reading elements. They are implemented by type erasure, so the type arguments do not exist at run time.

Q: What is type erasure?
A: The compiler removes generic type arguments after checking types. `List<String>` becomes a raw `List` in the bytecode, and casts are inserted where needed. As a result, `new T[]` is not allowed and `instanceof List<String>` does not compile.

Q: What does PECS mean?
A: Producer Extends, Consumer Super. Use `? extends T` in a parameter when the method reads elements from the collection, and `? super T` when it adds elements to it. This makes methods accept the widest safe range of types, as in `Collections.copy`.

Q: How do you sort a list of custom objects?
A: Implement `Comparable` for a natural order, or pass a `Comparator` to `list.sort(...)`. For example, `students.sort(Comparator.comparing(Student::getMarks).reversed())` sorts students by marks, highest first.

Q: What are the initial capacity and load factor of `HashMap`?
A: The default initial capacity is 16 buckets and the default load factor is 0.75. You can set both in the constructor. A lower load factor uses more memory but has fewer collisions. If you know the expected size, setting the initial capacity avoids repeated resizing.

Q: Is `HashMap` thread-safe? What are the alternatives?
A: No. Concurrent writes can corrupt the map or lose updates. Alternatives are `ConcurrentHashMap` for high-throughput concurrent access, `Collections.synchronizedMap` for simple locking, and immutable copies for read-only sharing.

Q: What is a `TreeMap`, and how is it implemented?
A: A `TreeMap` is a sorted map implemented as a red-black tree. Keys are kept in natural order or in the order of a comparator. Operations take O(log n) time, and it provides navigation methods such as `firstKey`, `ceilingKey` and range views like `headMap`.

Q: How do you convert between a `List` and an array?
A: `list.toArray(new String[0])` converts a list to an array. Since Java 11 you can use `list.toArray(String[]::new)`. `Arrays.asList(array)` converts an array to a fixed-size list. Converting from an array of primitives requires streams, such as `Arrays.stream(arr).boxed().toList()`.

Q: How would you implement an LRU cache using the standard library?
A: Extend `LinkedHashMap` with the constructor `LinkedHashMap(capacity, 0.75f, true)`, which orders entries by access, and override `removeEldestEntry` to return true when the size exceeds the capacity. Each `get` moves an entry to the end, so the head is always the least recently used.

> **Key Takeaways**
> - Choose by requirement: order, uniqueness, sorting, key-value, or thread safety.
> - `HashMap` uses hashCode to find a bucket and equals to find the key. Always override both or neither.
> - Never modify a collection inside a for-each loop; use `Iterator.remove()` or `removeIf`.
> - Know Big-O for `ArrayList`, `HashMap`, `TreeMap` and `PriorityQueue`.
