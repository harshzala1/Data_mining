# Chapter 12: 30 Coding Problems with Solutions

Coding rounds for freshers usually use arrays, strings, hashing, recursion and simple data structures. This chapter gives 30 problems: 21 in Java, 4 in SQL and 5 in React. Each problem has a short statement, an example, a solution, the approach and the complexity.

**How to use this chapter:** attempt each problem on paper or in a plain editor for 15 minutes before reading the solution. Say your approach aloud first, then code it. Interviewers care about the reasoning and the edge cases (empty input, duplicates, negative values, overflow) as much as the final code.

Java solutions use Java 11 or later and only the standard library. Each `main` method shows the expected output in comments.

## Part A: Java problems (P1 to P21)

## Problem 1: Reverse a string

**Problem:** Return the reverse of a string. Example: `"interview"` becomes `"weivretni"`.

```java
public class ReverseString {
    public static String reverse(String s) {
        return new StringBuilder(s).reverse().toString();
    }

    public static String reverseManually(String s) {
        char[] chars = s.toCharArray();
        for (int i = 0, j = chars.length - 1; i < j; i++, j--) {
            char tmp = chars[i];
            chars[i] = chars[j];
            chars[j] = tmp;
        }
        return new String(chars);
    }

    public static void main(String[] args) {
        System.out.println(reverse("interview"));       // weivretni
        System.out.println(reverseManually("java"));    // avaj
    }
}
```

**Approach:** Swap characters from both ends toward the middle. The manual version shows the logic that interviewers may ask you to write without library calls.

**Complexity:** Time O(n), space O(n) for the new string.

## Problem 2: Palindrome check ignoring punctuation and case

**Problem:** Return `true` if the string reads the same forwards and backwards, ignoring spaces, punctuation and letter case. Example: `"A man, a plan, a canal: Panama"` is a palindrome.

```java
public class Palindrome {
    public static boolean isPalindrome(String s) {
        int left = 0, right = s.length() - 1;
        while (left < right) {
            while (left < right && !Character.isLetterOrDigit(s.charAt(left))) left++;
            while (left < right && !Character.isLetterOrDigit(s.charAt(right))) right--;
            if (Character.toLowerCase(s.charAt(left)) != Character.toLowerCase(s.charAt(right))) {
                return false;
            }
            left++;
            right--;
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isPalindrome("A man, a plan, a canal: Panama")); // true
        System.out.println(isPalindrome("race a car"));                    // false
    }
}
```

**Approach:** Two pointers move inward. Skip characters that are not letters or digits, and compare the rest in lower case.

**Complexity:** Time O(n), space O(1).

## Problem 3: Largest and second-largest distinct values

**Problem:** Find the largest and second-largest distinct values in an array of integers. Example: `[3, 8, 8, 1, 9]` gives `9` and `8`.

```java
import java.util.Arrays;

public class TwoLargest {
    public static int[] largestTwo(int[] nums) {
        if (nums.length < 2) {
            throw new IllegalArgumentException("Need at least two elements");
        }
        int first = Integer.MIN_VALUE, second = Integer.MIN_VALUE;
        for (int n : nums) {
            if (n > first) {
                second = first;
                first = n;
            } else if (n > second && n != first) {
                second = n;
            }
        }
        return new int[]{first, second};
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(largestTwo(new int[]{3, 8, 8, 1, 9}))); // [9, 8]
    }
}
```

**Approach:** Track the two best values in a single pass. Ignore values equal to the current largest so duplicates do not count as "second".

**Complexity:** Time O(n), space O(1). Ask the interviewer whether "second largest" means distinct; if all values are equal, this solution returns `Integer.MIN_VALUE` as the second value.

## Problem 4: Two Sum

**Problem:** Given an integer array and a target, return the indices of two numbers that add up to the target. Example: `[2, 7, 11, 15]` with target `9` gives `[0, 1]`.

```java
import java.util.HashMap;
import java.util.Map;

public class TwoSum {
    public static int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> seen = new HashMap<>();   // value -> index
        for (int i = 0; i < nums.length; i++) {
            Integer j = seen.get(target - nums[i]);
            if (j != null) {
                return new int[]{j, i};
            }
            seen.put(nums[i], i);
        }
        return new int[0];                              // no pair found
    }

    public static void main(String[] args) {
        System.out.println(java.util.Arrays.toString(twoSum(new int[]{2, 7, 11, 15}, 9))); // [0, 1]
    }
}
```

**Approach:** For each number, look up the complement (`target - number`) in a map of numbers already seen. This replaces the nested loop.

**Complexity:** Time O(n) on average, space O(n).

## Problem 5: Character frequency

**Problem:** Count how many times each character appears in a string. Example: `"banana"` gives `a=3, b=1, n=2`.

```java
import java.util.Map;
import java.util.TreeMap;

public class CharFrequency {
    public static Map<Character, Integer> frequency(String s) {
        Map<Character, Integer> freq = new TreeMap<>();   // sorted keys for readable output
        for (char c : s.toCharArray()) {
            freq.merge(c, 1, Integer::sum);
        }
        return freq;
    }

    public static void main(String[] args) {
        System.out.println(frequency("banana"));   // {a=3, b=1, n=2}
    }
}
```

**Approach:** `merge` inserts 1 for a new key, or adds 1 to the existing count. `TreeMap` gives sorted output; use `HashMap` if order does not matter.

**Complexity:** Time O(n log k) with `TreeMap` (k distinct characters), or O(n) with `HashMap`.

## Problem 6: Anagram check

**Problem:** Return `true` if two lowercase strings contain the same letters with the same counts. Example: `"listen"` and `"silent"` are anagrams.

```java
public class Anagram {
    public static boolean isAnagram(String a, String b) {
        if (a.length() != b.length()) {
            return false;
        }
        int[] counts = new int[26];                  // assumes lowercase a-z
        for (int i = 0; i < a.length(); i++) {
            counts[a.charAt(i) - 'a']++;
            counts[b.charAt(i) - 'a']--;
        }
        for (int c : counts) {
            if (c != 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isAnagram("listen", "silent")); // true
        System.out.println(isAnagram("rat", "car"));       // false
    }
}
```

**Approach:** Increment counts for one string and decrement for the other. Equal strings leave every count at zero.

**Complexity:** Time O(n), space O(1) for a fixed alphabet. Mention how you would handle Unicode or mixed case: use a `HashMap` of counts.

## Problem 7: Fibonacci numbers

**Problem:** Return the n-th Fibonacci number, where F(0) = 0, F(1) = 1. Example: F(10) = 55.

```java
public class Fibonacci {
    public static long fib(int n) {
        if (n < 0) {
            throw new IllegalArgumentException("n must be >= 0");
        }
        long prev = 0, curr = 1;
        for (int i = 0; i < n; i++) {
            long next = prev + curr;
            prev = curr;
            curr = next;
        }
        return prev;
    }

    public static void main(String[] args) {
        System.out.println(fib(10)); // 55
        System.out.println(fib(50)); // 12586269025
    }
}
```

**Approach:** Iterate, keeping only the two previous values. The naive recursive version takes exponential time; mention this and the memoised alternative.

**Complexity:** Time O(n), space O(1). `long` overflows after F(92), so use `BigInteger` for larger values.

## Problem 8: Remove duplicates from a sorted array

**Problem:** Remove duplicates in place from a sorted array and return the number of unique values. Example: `[1, 1, 2, 2, 3]` becomes `[1, 2, 3, ...]` and the length is 3.

```java
public class RemoveDuplicates {
    public static int removeDuplicates(int[] nums) {
        if (nums.length == 0) {
            return 0;
        }
        int write = 1;                               // next position for a unique value
        for (int read = 1; read < nums.length; read++) {
            if (nums[read] != nums[write - 1]) {
                nums[write++] = nums[read];
            }
        }
        return write;
    }

    public static void main(String[] args) {
        int[] data = {1, 1, 2, 2, 3};
        int len = removeDuplicates(data);
        System.out.println(len);                     // 3
        System.out.println(java.util.Arrays.toString(java.util.Arrays.copyOf(data, len))); // [1, 2, 3]
    }
}
```

**Approach:** Two pointers: `read` scans the array, `write` marks where the next unique value goes.

**Complexity:** Time O(n), space O(1).

## Problem 9: Binary search

**Problem:** Return the index of a target in a sorted array, or -1 if it is absent.

```java
public class BinarySearch {
    public static int search(int[] sorted, int target) {
        int lo = 0, hi = sorted.length - 1;
        while (lo <= hi) {
            int mid = lo + (hi - lo) / 2;            // avoids overflow of (lo + hi)
            if (sorted[mid] == target) {
                return mid;
            }
            if (sorted[mid] < target) {
                lo = mid + 1;
            } else {
                hi = mid - 1;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] data = {1, 3, 5, 7, 9};
        System.out.println(search(data, 7));   // 3
        System.out.println(search(data, 4));   // -1
    }
}
```

**Approach:** Halve the search range each step by comparing with the middle element.

**Complexity:** Time O(log n), space O(1). The `lo + (hi - lo) / 2` form is the detail interviewers look for.

## Problem 10: Merge two sorted arrays

**Problem:** Merge two sorted arrays into one sorted array. Example: `[1, 3, 5]` and `[2, 4]` give `[1, 2, 3, 4, 5]`.

```java
import java.util.Arrays;

public class MergeSorted {
    public static int[] merge(int[] a, int[] b) {
        int[] out = new int[a.length + b.length];
        int i = 0, j = 0, k = 0;
        while (i < a.length && j < b.length) {
            out[k++] = a[i] <= b[j] ? a[i++] : b[j++];
        }
        while (i < a.length) {
            out[k++] = a[i++];
        }
        while (j < b.length) {
            out[k++] = b[j++];
        }
        return out;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(merge(new int[]{1, 3, 5}, new int[]{2, 4}))); // [1, 2, 3, 4, 5]
    }
}
```

**Approach:** Compare the heads of both arrays, copy the smaller one, and move that pointer. The final loops copy any remaining elements. This is the merge step of merge sort.

**Complexity:** Time O(m + n), space O(m + n) for the output.

## Problem 11: Maximum subarray sum (Kadane's algorithm)

**Problem:** Find the largest sum of a contiguous subarray. Example: `[-2, 1, -3, 4, -1, 2, 1, -5, 4]` gives `6` (the subarray `4, -1, 2, 1`).

```java
public class MaxSubarray {
    public static int maxSubarraySum(int[] nums) {
        int best = nums[0], current = nums[0];
        for (int i = 1; i < nums.length; i++) {
            current = Math.max(nums[i], current + nums[i]);   // extend or restart
            best = Math.max(best, current);
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(maxSubarraySum(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4})); // 6
    }
}
```

**Approach:** At each position, decide whether to extend the previous subarray or start a new one at the current element. Track the best sum seen.

**Complexity:** Time O(n), space O(1). The array must not be empty; the code assumes at least one element.

## Problem 12: First non-repeating character

**Problem:** Return the first character in a string that appears exactly once, or `null` if none does. Example: `"swiss"` gives `'w'`.

```java
import java.util.LinkedHashMap;
import java.util.Map;

public class FirstUnique {
    public static Character firstUnique(String s) {
        Map<Character, Integer> counts = new LinkedHashMap<>();   // keeps first-seen order
        for (char c : s.toCharArray()) {
            counts.merge(c, 1, Integer::sum);
        }
        for (Map.Entry<Character, Integer> entry : counts.entrySet()) {
            if (entry.getValue() == 1) {
                return entry.getKey();
            }
        }
        return null;
    }

    public static void main(String[] args) {
        System.out.println(firstUnique("swiss"));   // w
        System.out.println(firstUnique("aabb"));    // null
    }
}
```

**Approach:** Count occurrences with a `LinkedHashMap`, which preserves the order in which characters first appear, then return the first entry with count 1.

**Complexity:** Time O(n), space O(k) for k distinct characters.

## Problem 13: Valid parentheses

**Problem:** Given a string containing `()`, `[]` and `{}`, decide whether the brackets are correctly nested. Example: `"()[]{}"` is valid; `"(]"` is not.

```java
import java.util.ArrayDeque;
import java.util.Deque;

public class ValidParentheses {
    public static boolean isValid(String s) {
        Deque<Character> stack = new ArrayDeque<>();
        for (char c : s.toCharArray()) {
            if (c == '(' || c == '[' || c == '{') {
                stack.push(c);
            } else {
                if (stack.isEmpty()) {
                    return false;
                }
                char open = stack.pop();
                if ((c == ')' && open != '(') || (c == ']' && open != '[') || (c == '}' && open != '{')) {
                    return false;
                }
            }
        }
        return stack.isEmpty();
    }

    public static void main(String[] args) {
        System.out.println(isValid("()[]{}")); // true
        System.out.println(isValid("(]"));     // false
        System.out.println(isValid("(("));     // false
    }
}
```

**Approach:** Push opening brackets. For each closing bracket, the top of the stack must be the matching opening bracket.

**Complexity:** Time O(n), space O(n).

## Problem 14: LRU cache

**Problem:** Implement a cache with a fixed capacity that evicts the least recently used entry when full. `get` and `put` should be O(1) on average.

```java
import java.util.LinkedHashMap;
import java.util.Map;

public class LruCache<K, V> extends LinkedHashMap<K, V> {
    private final int capacity;

    public LruCache(int capacity) {
        super(capacity, 0.75f, true);       // accessOrder = true: get() moves entry to the end
        this.capacity = capacity;
    }

    @Override
    protected boolean removeEldestEntry(Map.Entry<K, V> eldest) {
        return size() > capacity;           // evict the head (least recently used)
    }

    public static void main(String[] args) {
        LruCache<String, Integer> cache = new LruCache<>(2);
        cache.put("a", 1);
        cache.put("b", 2);
        cache.get("a");                     // a is now most recently used
        cache.put("c", 3);                  // evicts b
        System.out.println(cache.keySet()); // [a, c]
    }
}
```

**Approach:** The standard library already provides a doubly linked hash map. Access order plus `removeEldestEntry` gives LRU behaviour in a few lines. In an interview without library use, explain a `HashMap` combined with a doubly linked list.

**Complexity:** O(1) average for `get` and `put`, space O(capacity).

## Problem 15: Producer-consumer with a blocking queue

**Problem:** One thread produces the numbers 1 to 10, another consumes them and prints their sum. Use a bounded queue of size 5 and stop cleanly.

```java
import java.util.concurrent.ArrayBlockingQueue;
import java.util.concurrent.BlockingQueue;

public class ProducerConsumer {
    private static final int POISON = -1;   // signals the end of the stream

    public static void main(String[] args) throws InterruptedException {
        BlockingQueue<Integer> queue = new ArrayBlockingQueue<>(5);

        Thread producer = new Thread(() -> {
            try {
                for (int i = 1; i <= 10; i++) {
                    queue.put(i);            // blocks while the queue is full
                }
                queue.put(POISON);
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });

        Thread consumer = new Thread(() -> {
            try {
                int sum = 0;
                while (true) {
                    int item = queue.take(); // blocks while the queue is empty
                    if (item == POISON) {
                        break;
                    }
                    sum += item;
                }
                System.out.println("Sum consumed: " + sum);  // 55
            } catch (InterruptedException e) {
                Thread.currentThread().interrupt();
            }
        });

        producer.start();
        consumer.start();
        producer.join();
        consumer.join();
    }
}
```

**Approach:** `ArrayBlockingQueue` handles all waiting and signalling. A sentinel ("poison pill") value tells the consumer to stop. Restoring the interrupt flag is the correct response to `InterruptedException`.

**Complexity:** O(1) per queue operation. The sum is always 55 because the queue hands off every item exactly once.

## Problem 16: Thread-safe counter with an executor

**Problem:** Four threads each increment a shared counter 1000 times. Print the final total, which should always be 4000.

```java
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicInteger;

public class AtomicCounter {
    public static void main(String[] args) throws InterruptedException {
        AtomicInteger counter = new AtomicInteger();
        ExecutorService pool = Executors.newFixedThreadPool(4);

        for (int t = 0; t < 4; t++) {
            pool.submit(() -> {
                for (int i = 0; i < 1_000; i++) {
                    counter.incrementAndGet();
                }
            });
        }

        pool.shutdown();
        pool.awaitTermination(10, TimeUnit.SECONDS);
        System.out.println(counter.get());   // 4000
    }
}
```

**Approach:** `AtomicInteger.incrementAndGet` performs an atomic compare-and-set, so no update is lost. Always call `shutdown` and wait for termination so that the pool does not keep the JVM alive.

**Complexity:** O(total increments). An equivalent solution uses `synchronized` on an increment method, which is slower under heavy contention.

## Problem 17: Sort students by marks, then name

**Problem:** Sort a list of students by marks in descending order, and by name in ascending order when marks are equal.

```java
import java.util.ArrayList;
import java.util.Comparator;
import java.util.List;

public class StudentSort {
    static class Student {
        final String name;
        final int marks;

        Student(String name, int marks) {
            this.name = name;
            this.marks = marks;
        }

        @Override
        public String toString() {
            return name + "(" + marks + ")";
        }
    }

    public static void main(String[] args) {
        List<Student> students = new ArrayList<>(List.of(
                new Student("Riya", 88),
                new Student("Arjun", 92),
                new Student("Asha", 88)));

        students.sort(Comparator.comparingInt((Student s) -> s.marks).reversed()
                                .thenComparing(s -> s.name));

        System.out.println(students);   // [Arjun(92), Asha(88), Riya(88)]
    }
}
```

**Approach:** Build the comparator from parts: primary key marks (reversed), secondary key name. Each `thenComparing` applies only when the previous comparison is a tie.

**Complexity:** Time O(n log n), the cost of the sort.

## Problem 18: Group anagrams

**Problem:** Group words that are anagrams of each other. Example: `["eat", "tea", "tan", "ate", "nat", "bat"]` gives three groups.

```java
import java.util.ArrayList;
import java.util.Arrays;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

public class GroupAnagrams {
    public static Map<String, List<String>> groupAnagrams(List<String> words) {
        Map<String, List<String>> groups = new LinkedHashMap<>();
        for (String w : words) {
            char[] chars = w.toCharArray();
            Arrays.sort(chars);                       // sorted letters form the key
            groups.computeIfAbsent(new String(chars), k -> new ArrayList<>()).add(w);
        }
        return groups;
    }

    public static void main(String[] args) {
        List<String> words = List.of("eat", "tea", "tan", "ate", "nat", "bat");
        System.out.println(groupAnagrams(words));
        // {aet=[eat, tea, ate], ant=[tan, nat], abt=[bat]}
    }
}
```

**Approach:** Anagrams have identical sorted letters, so the sorted string is a shared key. `computeIfAbsent` creates each group on first use.

**Complexity:** Time O(n · k log k) for n words of maximum length k, space O(n · k).

## Problem 19: Missing number from a range

**Problem:** An array holds n distinct numbers from 0 to n. Find the one missing number. Example: `[3, 0, 1]` gives `2`.

```java
public class MissingNumber {
    public static int missingNumber(int[] nums) {
        int n = nums.length;
        int expected = n * (n + 1) / 2;   // sum of 0..n
        int actual = 0;
        for (int x : nums) {
            actual += x;
        }
        return expected - actual;
    }

    public static void main(String[] args) {
        System.out.println(missingNumber(new int[]{3, 0, 1})); // 2
    }
}
```

**Approach:** The sum of 0 to n is known. The difference between that sum and the array's sum is the missing value. XOR of indices and values works equally well and avoids overflow.

**Complexity:** Time O(n), space O(1). For very large n, `n * (n + 1) / 2` can overflow `int`; use `long`.

## Problem 20: Immutable class

**Problem:** Design an immutable `Order` class that holds an ID and a list of items. Adding an item should return a new order and leave the original unchanged.

```java
import java.util.ArrayList;
import java.util.List;

public final class Order {
    private final String id;
    private final List<String> items;

    public Order(String id, List<String> items) {
        this.id = id;
        this.items = List.copyOf(items);     // defensive, unmodifiable copy
    }

    public String getId() {
        return id;
    }

    public List<String> getItems() {
        return items;                        // already unmodifiable
    }

    public Order withItem(String item) {
        List<String> copy = new ArrayList<>(items);
        copy.add(item);
        return new Order(id, copy);
    }

    public static void main(String[] args) {
        Order first = new Order("A1", new ArrayList<>(List.of("pen")));
        Order second = first.withItem("book");
        System.out.println(first.getItems() + " " + second.getItems()); // [pen] [pen, book]
    }
}
```

**Approach:** Make the class `final`, make fields `private final`, copy inputs in the constructor, expose only unmodifiable views, and return new objects for changes.

**Complexity:** Each `withItem` copies the list, so it costs O(n). This trade-off is normal for immutable designs.

## Problem 21: Custom checked exception in a bank withdrawal

**Problem:** Write a checked exception `InsufficientBalanceException` and a `withdraw` method that throws it when the balance is too low. The caller must handle it.

```java
class InsufficientBalanceException extends Exception {
    InsufficientBalanceException(String message) {
        super(message);
    }
}

public class Bank {
    private double balance;

    Bank(double balance) {
        this.balance = balance;
    }

    void withdraw(double amount) throws InsufficientBalanceException {
        if (amount > balance) {
            throw new InsufficientBalanceException(
                    "Requested " + amount + " but balance is " + balance);
        }
        balance -= amount;
    }

    public static void main(String[] args) {
        Bank bank = new Bank(500);
        try {
            bank.withdraw(200);
            bank.withdraw(400);
        } catch (InsufficientBalanceException e) {
            System.out.println("Error: " + e.getMessage());
            // Error: Requested 400.0 but balance is 300.0
        }
    }
}
```

**Approach:** A checked exception documents a recoverable business rule. The caller can respond by showing a message or asking for a smaller amount.

**Complexity:** O(1). For money, production code would use `BigDecimal` instead of `double`.

## Part B: SQL problems (P22 to P25)

The tables for these problems are shown first. Run them in any SQL client or use the SQLite command line. All four solutions were executed against SQLite during the preparation of this book, and the expected results are listed.

```sql
CREATE TABLE departments (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    salary INTEGER NOT NULL,
    manager_id INTEGER REFERENCES employees(id),
    dept_id INTEGER REFERENCES departments(id)
);
CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id));

INSERT INTO departments VALUES (1, 'Engineering'), (2, 'Sales');
INSERT INTO employees VALUES
    (1, 'Anita', 120000, NULL, 1),
    (2, 'Bharat', 95000, 1, 1),
    (3, 'Chitra', 95000, 1, 2),
    (4, 'Dev', 70000, 2, 2),
    (5, 'Esha', 110000, 2, 1);
INSERT INTO customers VALUES (1, 'Priya'), (2, 'Rohit'), (3, 'Sneha');
INSERT INTO orders VALUES (10, 1), (11, 1), (12, 3);
```

## Problem 22: Second highest salary

**Problem:** Return the second highest distinct salary from `employees`. Expected result: `110000`.

```sql
SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

**Approach:** Find the maximum salary below the overall maximum. The result is `NULL` if there is only one distinct salary. An equivalent approach uses `DENSE_RANK() OVER (ORDER BY salary DESC)` and filters for rank 2.

**Complexity:** One scan for each subquery; with an index on `salary`, both are fast.

## Problem 23: Top two earners in each department

**Problem:** For each department, list the two highest-paid employees. Expected result: Engineering gets Anita and Esha; Sales gets Chitra and Dev.

```sql
SELECT dept_id, name, salary
FROM (
    SELECT dept_id, name, salary,
           ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rn
    FROM employees
) AS ranked
WHERE rn <= 2
ORDER BY dept_id, salary DESC;
```

**Approach:** A window function numbers employees inside each department, and the outer query keeps the first two. A `GROUP BY` cannot return named rows in this way, which is why window functions are the standard answer. Use `RANK` or `DENSE_RANK` instead of `ROW_NUMBER` if ties should both appear.

**Complexity:** O(n log n) for the sort within partitions.

## Problem 24: Employees who earn more than their manager

**Problem:** Find employees whose salary is higher than their manager's salary. Expected result: Esha (110000), whose manager Bharat earns 95000.

```sql
SELECT e.name AS employee, e.salary, m.name AS manager, m.salary AS manager_salary
FROM employees AS e
JOIN employees AS m ON m.id = e.manager_id
WHERE e.salary > m.salary;
```

**Approach:** A self join pairs each employee with the row for their manager, then the filter compares the two salaries. An employee with no manager (`manager_id` is `NULL`) is excluded by the inner join.

**Complexity:** O(n) with an index on the `id` primary key.

## Problem 25: Customers with no orders

**Problem:** List customers who have never placed an order. Expected result: Rohit.

```sql
SELECT c.name
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
WHERE o.id IS NULL;
```

**Approach:** A `LEFT JOIN` keeps every customer. Customers without a match get `NULL` in the order columns, and `IS NULL` selects them. The equivalent `WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.customer_id = c.id)` is also common and avoids the NULL trap of `NOT IN`.

**Complexity:** O(n + m) with an index on `orders.customer_id`.

## Part C: React problems (P26 to P30)

Each React component below is a function component using hooks, and each is written so that it renders correctly with `react-dom/server` as well as in the browser. Put each in its own `.jsx` file in a Vite or Create React App project.

## Problem 26: Todo list with add, toggle and delete

**Problem:** Build a todo list with a form to add tasks, a checkbox to mark tasks done, and a button to delete a task. Each item must have a stable key.

```jsx
import { useRef, useState } from "react";

export default function TodoApp() {
  const [todos, setTodos] = useState([
    { id: 1, text: "Learn hooks", done: false },
    { id: 2, text: "Build a form", done: true },
  ]);
  const [text, setText] = useState("");
  const nextId = useRef(3);

  function addTodo(event) {
    event.preventDefault();
    const trimmed = text.trim();
    if (!trimmed) return;
    const id = nextId.current++;                       // side effect kept out of the updater
    setTodos(prev => [...prev, { id, text: trimmed, done: false }]);
    setText("");
  }

  function toggle(id) {
    setTodos(prev => prev.map(t => (t.id === id ? { ...t, done: !t.done } : t)));
  }

  function remove(id) {
    setTodos(prev => prev.filter(t => t.id !== id));
  }

  return (
    <section>
      <form onSubmit={addTodo}>
        <input value={text} onChange={e => setText(e.target.value)} placeholder="New task" />
        <button type="submit">Add</button>
      </form>
      <ul>
        {todos.map(t => (
          <li key={t.id}>
            <label>
              <input type="checkbox" checked={t.done} onChange={() => toggle(t.id)} />
              <span style={{ textDecoration: t.done ? "line-through" : "none" }}>{t.text}</span>
            </label>
            <button onClick={() => remove(t.id)}>Delete</button>
          </li>
        ))}
      </ul>
    </section>
  );
}
```

**Approach:** Keep the list in state and create new arrays for every change, never mutate. Use the numeric `id` as the key. Compute the new ID in the event handler, not inside the state updater, because updaters must be pure and React may call them twice in Strict Mode.

**Complexity:** Each change is O(n) for n todos, which is fine for typical lists.

## Problem 27: Debounced product search

**Problem:** Filter a product list as the user types, but wait 300 ms after the last keystroke before filtering. Write a reusable `useDebounce` hook.

```jsx
import { useEffect, useState } from "react";

export function useDebounce(value, delayMs = 300) {
  const [debounced, setDebounced] = useState(value);

  useEffect(() => {
    const timer = setTimeout(() => setDebounced(value), delayMs);
    return () => clearTimeout(timer);       // cancel the pending update on change or unmount
  }, [value, delayMs]);

  return debounced;
}

export default function ProductSearch({ products }) {
  const [query, setQuery] = useState("");
  const term = useDebounce(query, 300);

  const matches = products.filter(p =>
    p.name.toLowerCase().includes(term.trim().toLowerCase())
  );

  return (
    <div>
      <input value={query} onChange={e => setQuery(e.target.value)} placeholder="Search products" />
      <ul>
        {matches.map(p => (
          <li key={p.id}>{p.name}</li>
        ))}
      </ul>
    </div>
  );
}
```

**Approach:** Each keystroke starts a timer and cancels the previous one through the effect's cleanup. Only the final value after the pause updates `debounced`, and the filter uses that delayed value.

**Complexity:** O(n) filtering per update; the debounce reduces how often that runs.

## Problem 28: Signup form with validation

**Problem:** Build a controlled signup form with email and password fields. Show an error message under each field that fails validation, and call `onSubmit` only when the data is valid.

```jsx
import { useState } from "react";

function validate(values) {
  const errors = {};
  if (!/^\S+@\S+\.\S+$/.test(values.email)) errors.email = "Enter a valid email";
  if (values.password.length < 8) errors.password = "Use at least 8 characters";
  return errors;
}

export default function SignupForm({ onSubmit }) {
  const [form, setForm] = useState({ email: "", password: "" });
  const [errors, setErrors] = useState({});

  function handleChange(event) {
    const { name, value } = event.target;
    setForm(prev => ({ ...prev, [name]: value }));
  }

  function handleSubmit(event) {
    event.preventDefault();
    const found = validate(form);
    setErrors(found);
    if (Object.keys(found).length === 0) {
      onSubmit(form);
    }
  }

  return (
    <form onSubmit={handleSubmit} noValidate>
      <label>
        Email
        <input name="email" value={form.email} onChange={handleChange} />
      </label>
      {errors.email && <p role="alert">{errors.email}</p>}

      <label>
        Password
        <input type="password" name="password" value={form.password} onChange={handleChange} />
      </label>
      {errors.password && <p role="alert">{errors.password}</p>}

      <button type="submit">Sign up</button>
    </form>
  );
}
```

**Approach:** Both inputs are controlled, so the form state is the single source of truth. Validation runs on submit and returns a map of errors. Setting `noValidate` lets the custom messages appear instead of browser messages.

**Complexity:** O(1) per field validation.

## Problem 29: Filter and sort a product list with useMemo

**Problem:** Show products sorted by price or name, with an option to show only items in stock. Avoid re-sorting on every render unless the inputs change.

```jsx
import { useMemo, useState } from "react";

export default function ProductList({ products }) {
  const [sortBy, setSortBy] = useState("price");
  const [onlyInStock, setOnlyInStock] = useState(false);

  const visible = useMemo(() => {
    const filtered = onlyInStock ? products.filter(p => p.inStock) : products;
    return [...filtered].sort((a, b) =>
      sortBy === "price" ? a.price - b.price : a.name.localeCompare(b.name)
    );
  }, [products, sortBy, onlyInStock]);

  return (
    <div>
      <label>
        <input type="checkbox" checked={onlyInStock} onChange={e => setOnlyInStock(e.target.checked)} />
        In stock only
      </label>
      <select value={sortBy} onChange={e => setSortBy(e.target.value)}>
        <option value="price">Price</option>
        <option value="name">Name</option>
      </select>
      <ul>
        {visible.map(p => (
          <li key={p.id}>
            {p.name} - Rs. {p.price}
          </li>
        ))}
      </ul>
    </div>
  );
}
```

**Approach:** `filter` and `sort` return new arrays, so the spread copy `[...filtered]` avoids sorting the original prop in place. `useMemo` caches the result until one of its three dependencies changes. Measure before adding `useMemo` in real projects; it is most useful when the list is large.

**Complexity:** O(n log n) when the memo recomputes; O(1) for renders where nothing relevant changed.

## Problem 30: Counter with useReducer and limits

**Problem:** A counter must stay between 0 and 10. Implement the logic with `useReducer` and a pure reducer function that you can test on its own.

```jsx
import { useReducer } from "react";

export function counterReducer(state, action) {
  switch (action.type) {
    case "increment":
      return { count: Math.min(state.count + 1, 10) };
    case "decrement":
      return { count: Math.max(state.count - 1, 0) };
    case "reset":
      return { count: 0 };
    default:
      throw new Error(`Unknown action: ${action.type}`);
  }
}

export default function Counter() {
  const [state, dispatch] = useReducer(counterReducer, { count: 0 });

  return (
    <div>
      <p>Count: {state.count}</p>
      <button onClick={() => dispatch({ type: "decrement" })}>-</button>
      <button onClick={() => dispatch({ type: "increment" })}>+</button>
      <button onClick={() => dispatch({ type: "reset" })}>Reset</button>
    </div>
  );
}
```

**Approach:** The reducer describes every state transition in one place and has no side effects, so it can be unit-tested with plain function calls. The component only dispatches actions. Use `useReducer` when several state values or actions depend on each other.

**Complexity:** O(1) per action.

> **Key Takeaways**
> - State your approach and complexity before coding; name the edge cases aloud.
> - Use hash maps for lookups, two pointers for sorted arrays and in-place work, and stacks for nesting.
> - In SQL, use window functions for "top N per group" and `LEFT JOIN ... IS NULL` for missing rows.
> - In React, keep state immutable, keep reducers and updaters pure, and use stable keys.
