# Part 2: Coding Practice

Your notes put coding first. Acty's reported rounds include arrays, strings and patterns, and Raapyd tests problem solving. Each problem below has a Java solution, the expected output, and the reasoning an interviewer will want to hear.

## How to approach a coding round

Interviewers care about how you think as much as whether the code runs. Use the same five steps every time, and say each one aloud.

Q: What are the five steps?
A: Restate the problem in your own words. Work through one small example by hand. Describe a brute-force solution and its cost. Improve it, usually with a hash map, two pointers, or a single pass. Then dry-run your final code on the example and on an edge case.

| Step | What to say | Typical time |
|---|---|---|
| 1. Restate | "Input is an array of integers, output is two indices whose values add to the target." | 30 seconds |
| 2. Example | "Take [2, 7, 11, 15] with target 9. The answer is 0 and 1." | 1 minute |
| 3. Brute force | "Check every pair. That is O(n squared) time and O(1) space." | 1 minute |
| 4. Improve | "Store each value's index in a hash map, so each lookup takes O(1) average time." | 2 minutes |
| 5. Dry run | Trace the variables line by line, then state the edge cases | 2 minutes |

:::trap
Do not start typing before step 3. Interviewers see candidates who type straight away fix the wrong idea, then rewrite the whole solution under pressure.
:::

### Complexity cheat sheet

| Pattern | Typical cost | Example |
|---|---|---|
| Single loop over the input | O(n) time, O(1) extra space | Reverse, largest value |
| Nested loops over the input | O(n squared) time | Brute-force pairs |
| Hash map or hash set lookup | O(n) time, O(n) space | Two Sum, first unique character |
| Two pointers from both ends | O(n) time, O(1) space | Palindrome, reverse |
| Sorted input and binary search | O(log n) per lookup | Search in sorted array |
| Fixed-size count array | O(n) time, O(1) space for 26 letters | Anagram |

Q: Why is the frequency array O(1) space?
A: Its size depends on the alphabet, not the input. For lowercase English letters it is always 26 entries, so the extra space does not grow with the input.

Q: What does O(n) time mean in plain words?
A: Doubling the input size roughly doubles the work. Ignore constant factors, and say which input variable n refers to.

## Arrays and strings

Each problem gives the statement, a Java solution, and the expected output. Try the problem on paper before reading the code. Type the solution yourself afterwards.

### Problem 1: Two Sum

Return the indices of two numbers in the array that add up to the target. Assume exactly one answer exists.

Q: Why does the hash map version work in one pass?
A: At each index it asks whether the complement, target minus the current value, has already been seen. If so, the earlier index and the current index form the answer. The map stores only earlier indices, so a pair is never matched with itself.

```java
import java.util.HashMap;
import java.util.Map;

public class Main {
    static int[] twoSum(int[] nums, int target) {
        Map<Integer, Integer> seen = new HashMap<>();
        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];
            if (seen.containsKey(need)) {
                return new int[] {seen.get(need), i};
            }
            seen.put(nums[i], i);
        }
        return new int[] {-1, -1};
    }

    public static void main(String[] args) {
        int[] r = twoSum(new int[] {2, 7, 11, 15}, 9);
        System.out.println(r[0] + " " + r[1]);
    }
}
```

```output
0 1
```

Complexity: O(n) time, O(n) space.

### Problem 2: Reverse a string

Reverse the characters of a string without using `reverse()` from a library.

```java
public class Main {
    static String reverse(String s) {
        char[] c = s.toCharArray();
        int i = 0;
        int j = c.length - 1;
        while (i < j) {
            char t = c[i];
            c[i] = c[j];
            c[j] = t;
            i++;
            j--;
        }
        return new String(c);
    }

    public static void main(String[] args) {
        System.out.println(reverse("interview"));
    }
}
```

```output
weivretni
```

Complexity: O(n) time, O(n) space for the character array. Strings are immutable in Java, so you cannot swap characters in place inside a `String`.

### Problem 3: Palindrome check

Return true if the string reads the same forwards and backwards.

```java
public class Main {
    static boolean isPalindrome(String s) {
        int i = 0;
        int j = s.length() - 1;
        while (i < j) {
            if (s.charAt(i) != s.charAt(j)) {
                return false;
            }
            i++;
            j--;
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isPalindrome("madam"));
        System.out.println(isPalindrome("hello"));
    }
}
```

```output
true
false
```

:::verify
If the interviewer asks about phrases such as "A man, a plan, a canal: Panama", say that you would first remove non-letter characters and lower-case the rest, then apply the same two-pointer check.
:::

### Problem 4: Second largest value

Find the second largest value in an array. State how you handle duplicates before you code.

```java
public class Main {
    static int secondLargest(int[] a) {
        int first = Integer.MIN_VALUE;
        int second = Integer.MIN_VALUE;
        for (int x : a) {
            if (x > first) {
                second = first;
                first = x;
            } else if (x > second && x < first) {
                second = x;
            }
        }
        return second;
    }

    public static void main(String[] args) {
        System.out.println(secondLargest(new int[] {12, 35, 1, 10, 34, 1}));
    }
}
```

```output
34
```

:::trap
This version treats the second largest as a value that is strictly less than the largest. For `{5, 5}` it returns `Integer.MIN_VALUE`, which means "not found". Ask whether duplicates count, then say which answer you are giving.
:::

### Problem 5: Maximum subarray sum (Kadane)

Find the largest sum of any contiguous part of the array.

Q: What is the key idea of Kadane's algorithm?
A: At each position, decide whether to extend the running sum or start afresh from the current value. Keep the best sum seen so far. A negative running sum is never worth keeping.

```java
public class Main {
    static int maxSubarray(int[] a) {
        int best = a[0];
        int cur = a[0];
        for (int i = 1; i < a.length; i++) {
            cur = Math.max(a[i], cur + a[i]);
            best = Math.max(best, cur);
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(maxSubarray(new int[] {-2, 1, -3, 4, -1, 2, 1, -5, 4}));
    }
}
```

```output
6
```

Complexity: O(n) time, O(1) space. The subarray is 4, -1, 2, 1.

### Problem 6: Rotate an array to the right

Rotate the array right by `k` positions in place. For example, rotating `[1, 2, 3, 4, 5, 6, 7]` by 3 gives `[5, 6, 7, 1, 2, 3, 4]`.

```java
import java.util.Arrays;

public class Main {
    static void rotateRight(int[] a, int k) {
        int n = a.length;
        k = k % n;
        reverse(a, 0, n - 1);
        reverse(a, 0, k - 1);
        reverse(a, k, n - 1);
    }

    static void reverse(int[] a, int i, int j) {
        while (i < j) {
            int t = a[i];
            a[i] = a[j];
            a[j] = t;
            i++;
            j--;
        }
    }

    public static void main(String[] args) {
        int[] a = {1, 2, 3, 4, 5, 6, 7};
        rotateRight(a, 3);
        System.out.println(Arrays.toString(a));
    }
}
```

```output
[5, 6, 7, 1, 2, 3, 4]
```

Complexity: O(n) time, O(1) extra space. Reverse the whole array, then reverse each of the two parts.

### Problem 7: Remove duplicates from a sorted array

Remove duplicates in place and return the new length. Duplicates are adjacent because the array is sorted.

```java
import java.util.Arrays;

public class Main {
    static int removeDuplicates(int[] a) {
        if (a.length == 0) {
            return 0;
        }
        int w = 1;
        for (int r = 1; r < a.length; r++) {
            if (a[r] != a[w - 1]) {
                a[w] = a[r];
                w++;
            }
        }
        return w;
    }

    public static void main(String[] args) {
        int[] a = {0, 0, 1, 1, 1, 2, 2, 3};
        int len = removeDuplicates(a);
        System.out.println(len + " " + Arrays.toString(Arrays.copyOf(a, len)));
    }
}
```

```output
4 [0, 1, 2, 3]
```

The variable `w` is the write position and `r` is the read position. This two-pointer pattern appears in many variations.

### Problem 8: Anagram check

Return true if two strings contain the same letters with the same counts.

```java
public class Main {
    static boolean isAnagram(String a, String b) {
        if (a.length() != b.length()) {
            return false;
        }
        int[] count = new int[26];
        for (int i = 0; i < a.length(); i++) {
            count[a.charAt(i) - 'a']++;
            count[b.charAt(i) - 'a']--;
        }
        for (int c : count) {
            if (c != 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        System.out.println(isAnagram("listen", "silent"));
        System.out.println(isAnagram("rat", "car"));
    }
}
```

```output
true
false
```

:::trap
This code assumes lower-case letters `a` to `z`. If the interviewer mentions capitals, spaces or digits, say that you would switch to a `HashMap<Character, Integer>` or sort both strings. Sorting is O(n log n) time.
:::

### Problem 9: First non-repeating character

Return the first character that appears exactly once in the string, or `_` if none does.

```java
public class Main {
    static char firstUnique(String s) {
        int[] freq = new int[26];
        for (int i = 0; i < s.length(); i++) {
            freq[s.charAt(i) - 'a']++;
        }
        for (int i = 0; i < s.length(); i++) {
            if (freq[s.charAt(i) - 'a'] == 1) {
                return s.charAt(i);
            }
        }
        return '_';
    }

    public static void main(String[] args) {
        System.out.println(firstUnique("swiss"));
        System.out.println(firstUnique("aabb"));
    }
}
```

```output
w
_
```

The second pass goes in the original order, so it finds the first unique character rather than the first character that has a count of one in some other order.

### Problem 10: Move zeros to the end

Move all zeros to the end of the array and keep the order of the other values.

```java
import java.util.Arrays;

public class Main {
    static void moveZeros(int[] a) {
        int w = 0;
        for (int r = 0; r < a.length; r++) {
            if (a[r] != 0) {
                a[w] = a[r];
                w++;
            }
        }
        while (w < a.length) {
            a[w] = 0;
            w++;
        }
    }

    public static void main(String[] args) {
        int[] a = {0, 1, 0, 3, 12};
        moveZeros(a);
        System.out.println(Arrays.toString(a));
    }
}
```

```output
[1, 3, 12, 0, 0]
```

Complexity: O(n) time, O(1) extra space. The order of non-zero values is preserved because the write pointer never overtakes the read pointer.

:::study
Solve Problems 1 to 10 without looking at the code. Time yourself. Aim for 15 minutes per problem on the first attempt, and for under 8 minutes on the second.
:::

## Patterns

Pattern questions test loops and nested loops. Work out the number of rows first, then the number of items in each row. Write the loop bounds on paper before you type them.

Q: How do I approach a pattern question quickly?
A: Describe the row number `i` and the column number `j`. Write the number of items in row `i` as a formula, such as `i`, `2i - 1`, or `n - i` spaces. Then check the first and last row by hand.

### Problem 11: Right triangle of stars

Print a right triangle with `n` rows, where row `i` has `i` stars.

```java
public class Main {
    public static void main(String[] args) {
        int n = 4;
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {
                System.out.print("* ");
            }
            System.out.println();
        }
    }
}
```

```output
* 
* * 
* * * 
* * * * 
```

### Problem 12: Centred pyramid of stars

Print a pyramid of `n` rows. Row `i` has `n - i` leading spaces and `2i - 1` stars.

```java
public class Main {
    public static void main(String[] args) {
        int n = 3;
        for (int i = 1; i <= n; i++) {
            for (int s = 1; s <= n - i; s++) {
                System.out.print(" ");
            }
            for (int j = 1; j <= 2 * i - 1; j++) {
                System.out.print("*");
            }
            System.out.println();
        }
    }
}
```

```output
  *
 ***
*****
```

:::tip
The formula `2i - 1` gives 1, 3, 5 stars. Say this aloud. It is the sort of reasoning an interviewer wants to hear, and it stops you guessing.
:::

### Problem 13: Number triangle

Print rows where row `i` contains the digits 1 to `i`.

```java
public class Main {
    public static void main(String[] args) {
        int n = 4;
        for (int i = 1; i <= n; i++) {
            for (int j = 1; j <= i; j++) {
                System.out.print(j);
            }
            System.out.println();
        }
    }
}
```

```output
1
12
123
1234
```

### Problem 14: Pascal's triangle

Print the first `n` rows of Pascal's triangle. Each value is the binomial coefficient `C(i, j)`.

```java
public class Main {
    public static void main(String[] args) {
        int n = 5;
        for (int i = 0; i < n; i++) {
            int val = 1;
            for (int j = 0; j <= i; j++) {
                System.out.print(val + " ");
                val = val * (i - j) / (j + 1);
            }
            System.out.println();
        }
    }
}
```

```output
1 
1 1 
1 2 1 
1 3 3 1 
1 4 6 4 1 
```

Q: Why can `val * (i - j) / (j + 1)` be computed with integers?
A: At each step the product `val * (i - j)` is always divisible by `j + 1`, because it equals the next binomial coefficient times `(j + 1)`. Integer division therefore loses nothing for these row sizes.

### Problem 15: Reverse digits, Armstrong number

Reverse the digits of an integer. Then check whether a number is an Armstrong number, which is a number equal to the sum of its digits each raised to the number of digits. For example, 153 is `1^3 + 5^3 + 3^3`.

```java
public class Main {
    static int reverse(int n) {
        int r = 0;
        while (n != 0) {
            r = r * 10 + n % 10;
            n /= 10;
        }
        return r;
    }

    static boolean isArmstrong(int n) {
        int digits = String.valueOf(n).length();
        int sum = 0;
        int t = n;
        while (t != 0) {
            int d = t % 10;
            int p = 1;
            for (int i = 0; i < digits; i++) {
                p *= d;
            }
            sum += p;
            t /= 10;
        }
        return sum == n;
    }

    public static void main(String[] args) {
        System.out.println(reverse(1234));
        System.out.println(isArmstrong(153));
        System.out.println(isArmstrong(154));
    }
}
```

```output
4321
true
false
```

:::trap
`reverse` overflows for large inputs, because the result can be larger than `Integer.MAX_VALUE`. Say that you would use `long` or check for overflow before multiplying by ten.
:::

### Problem 16: Primes up to 20

Print every prime from 1 to 20. Test each number by trying divisors up to its square root.

```java
public class Main {
    static boolean isPrime(int n) {
        if (n < 2) {
            return false;
        }
        for (int d = 2; d * d <= n; d++) {
            if (n % d == 0) {
                return false;
            }
        }
        return true;
    }

    public static void main(String[] args) {
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= 20; i++) {
            if (isPrime(i)) {
                sb.append(i).append(" ");
            }
        }
        System.out.println(sb.toString().trim());
    }
}
```

```output
2 3 5 7 11 13 17 19
```

### Problem 17: First n Fibonacci numbers

Print the first `n` Fibonacci numbers, starting from 0.

```java
public class Main {
    public static void main(String[] args) {
        int n = 10;
        long a = 0;
        long b = 1;
        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < n; i++) {
            sb.append(a);
            if (i < n - 1) {
                sb.append(" ");
            }
            long next = a + b;
            a = b;
            b = next;
        }
        System.out.println(sb);
    }
}
```

```output
0 1 1 2 3 5 8 13 21 34
```

### Problem 18: Factorial and overflow

Compute `n!` with a `long` and test it for `n = 5` and `n = 20`.

```java
public class Main {
    static long factorial(int n) {
        long f = 1;
        for (int i = 2; i <= n; i++) {
            f *= i;
        }
        return f;
    }

    public static void main(String[] args) {
        System.out.println(factorial(5));
        System.out.println(factorial(20));
    }
}
```

```output
120
2432902008176640000
```

Q: What happens with `factorial(21)`?
A: The result is larger than `Long.MAX_VALUE`, so it overflows silently. Java does not throw an exception for integer overflow. Use `BigInteger` if the interviewer asks for large values.

:::key
- Restate, example, brute force, improve, dry run. Say each step.
- Hash maps trade space for time. Two pointers and single passes trade complexity for simplicity.
- Name the edge cases: empty input, one element, duplicates, negative values, overflow.
- Java strings are immutable. Convert to `char[]` to change characters in place.
:::

### Self-test

- [ ] I can state the five steps of the method without notes.
- [ ] I can solve Two Sum, Kadane and Move Zeros from memory in under 15 minutes each.
- [ ] I can explain why the anagram code needs lower-case input.
- [ ] I can derive the number of spaces and stars for the centred pyramid.
- [ ] I can say when `int` overflow matters and what I would use instead.
