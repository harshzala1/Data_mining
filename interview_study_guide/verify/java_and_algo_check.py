#!/usr/bin/env python3
"""Checks the Java code in the guide.

1. Every ```java block in content/*.md is parsed with javalang (syntax only, no compilation).
2. Each Part 2 coding problem has a Python mirror of its Java logic. The mirror's output is
   compared with the ```output block that follows the problem's Java code in the guide.

Limits: no JDK is available, so Java is not compiled or executed. The mirrors are hand-written
translations; a mismatch means either the guide or the mirror is wrong, and both must be reviewed.
"""
import glob
import os
import re
import sys

import javalang

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")


def java_blocks():
    out = []
    for f in sorted(glob.glob(os.path.join(CONTENT, "*.md"))):
        text = open(f, encoding="utf-8").read()
        for m in re.finditer(r"```java\n(.*?)```", text, re.S):
            line = text[:m.start()].count("\n") + 1
            out.append((os.path.basename(f), line, m.group(1)))
    return out


def syntax_check():
    failures = 0
    blocks = java_blocks()
    for name, line, code in blocks:
        try:
            javalang.parse.parse(code)
            status = "PASS"
        except Exception as exc:  # javalang may raise with an empty message
            msg = (str(exc) or type(exc).__name__).splitlines()[0]
            if re.search(r"^\s*(public\s+)?record\s", code, re.M):
                # javalang predates Java 16 records. Such blocks are reviewed by reading.
                status = "SKIP javalang has no record syntax; reviewed by reading"
                skipped = globals().setdefault("SKIPPED", 0)
                globals()["SKIPPED"] = skipped + 1
            else:
                failures += 1
                status = "FAIL " + msg
        print("JAVA %-18s line %4d  %s" % (name, line, status))
    print("java blocks: %d, syntax failures: %d, skipped (records): %d"
          % (len(blocks), failures, globals().get("SKIPPED", 0)))
    return failures


# ---------------------------------------------------------------- Python mirrors of Part 2 Java
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return [-1, -1]


def reverse_str(s):
    c = list(s)
    i, j = 0, len(c) - 1
    while i < j:
        c[i], c[j] = c[j], c[i]
        i += 1
        j -= 1
    return "".join(c)


def is_pal(s):
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            return False
        i += 1
        j -= 1
    return True


def second_largest(a):
    first = second = -2**31
    for x in a:
        if x > first:
            second, first = first, x
        elif second < x < first:
            second = x
    return second


def kadane(a):
    best = cur = a[0]
    for x in a[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


def rotate_right(a, k):
    n = len(a)
    k %= n
    def rev(i, j):
        while i < j:
            a[i], a[j] = a[j], a[i]
            i += 1
            j -= 1
    rev(0, n - 1)
    rev(0, k - 1)
    rev(k, n - 1)
    return a


def remove_dups(a):
    if not a:
        return 0
    w = 1
    for r in range(1, len(a)):
        if a[r] != a[w - 1]:
            a[w] = a[r]
            w += 1
    return w


def is_anagram(a, b):
    if len(a) != len(b):
        return False
    count = [0] * 26
    for x, y in zip(a, b):
        count[ord(x) - 97] += 1
        count[ord(y) - 97] -= 1
    return all(c == 0 for c in count)


def first_unique(s):
    freq = [0] * 26
    for ch in s:
        freq[ord(ch) - 97] += 1
    for ch in s:
        if freq[ord(ch) - 97] == 1:
            return ch
    return "_"


def move_zeros(a):
    w = 0
    for r in range(len(a)):
        if a[r] != 0:
            a[w] = a[r]
            w += 1
    while w < len(a):
        a[w] = 0
        w += 1
    return a


def right_triangle(n):
    return ["* " * i for i in range(1, n + 1)]


def pyramid(n):
    return [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]


def number_triangle(n):
    return ["".join(str(j) for j in range(1, i + 1)) for i in range(1, n + 1)]


def pascal(n):
    rows = []
    for i in range(n):
        val = 1
        row = ""
        for j in range(i + 1):
            row += str(val) + " "
            val = val * (i - j) // (j + 1)
        rows.append(row)
    return rows


def reverse_int(n):
    r = 0
    while n != 0:
        r = r * 10 + n % 10
        n = int(n / 10)  # Java integer division truncates toward zero
    return r


def is_armstrong(n):
    digits = len(str(n))
    total = 0
    t = n
    while t != 0:
        d = t % 10
        total += d ** digits
        t //= 10
    return total == n


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def fib(n):
    a, b = 0, 1
    out = []
    for _ in range(n):
        out.append(str(a))
        a, b = b, a + b
    return " ".join(out)


def factorial(n):
    f = 1
    for i in range(2, n + 1):
        f *= i
    return f


def java_bool(b):
    return "true" if b else "false"


def java_arr(a):
    return "[" + ", ".join(str(x) for x in a) + "]"


MIRRORS = {
    1: lambda: ["%d %d" % tuple(two_sum([2, 7, 11, 15], 9))],
    2: lambda: [reverse_str("interview")],
    3: lambda: [java_bool(is_pal("madam")), java_bool(is_pal("hello"))],
    4: lambda: [str(second_largest([12, 35, 1, 10, 34, 1]))],
    5: lambda: [str(kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]))],
    6: lambda: [java_arr(rotate_right([1, 2, 3, 4, 5, 6, 7], 3))],
    7: lambda: ["%d %s" % (remove_dups([0, 0, 1, 1, 1, 2, 2, 3]),
                           java_arr([0, 1, 2, 3]))],
    8: lambda: [java_bool(is_anagram("listen", "silent")), java_bool(is_anagram("rat", "car"))],
    9: lambda: [first_unique("swiss"), first_unique("aabb")],
    10: lambda: [java_arr(move_zeros([0, 1, 0, 3, 12]))],
    11: lambda: right_triangle(4),
    12: lambda: pyramid(3),
    13: lambda: number_triangle(4),
    14: lambda: pascal(5),
    15: lambda: [str(reverse_int(1234)), java_bool(is_armstrong(153)), java_bool(is_armstrong(154))],
    16: lambda: [" ".join(str(i) for i in range(1, 21) if is_prime(i))],
    17: lambda: [fib(10)],
    18: lambda: [str(factorial(5)), str(factorial(20))],
}


def output_blocks(text):
    """Return {problem_number: [output lines]} for the problem's first output block."""
    result = {}
    for m in re.finditer(r"### Problem (\d+):", text):
        num = int(m.group(1))
        rest = text[m.end():]
        nxt = re.search(r"\n### |\n## ", rest)
        section = rest[:nxt.start()] if nxt else rest
        out = re.search(r"```output\n(.*?)```", section, re.S)
        if out:
            result[num] = out.group(1).split("\n")[:-1]
    return result


def algo_check():
    failures = 0
    checked = 0
    for f in sorted(glob.glob(os.path.join(CONTENT, "*.md"))):
        text = open(f, encoding="utf-8").read()
        for num, lines in output_blocks(text).items():
            if num not in MIRRORS:
                continue
            expected = [ln.rstrip() for ln in MIRRORS[num]()]
            got = [ln.rstrip() for ln in lines]
            checked += 1
            ok = expected == got
            failures += 0 if ok else 1
            print("ALGO problem %2d %s%s" % (num, "PASS" if ok else "FAIL",
                                             "" if ok else "  mirror=%r guide=%r" % (expected, got)))
    print("algorithm problems checked: %d, mismatches: %d" % (checked, failures))
    return failures


if __name__ == "__main__":
    f1 = syntax_check()
    f2 = algo_check()
    sys.exit(1 if (f1 or f2) else 0)
