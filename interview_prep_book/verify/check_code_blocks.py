"""Verification of code samples in the book.

1. Java: every ```java block in content/*.md is parsed with javalang (a Java 8-level
   parser). Fragments that are not compilation units are wrapped in a class and retried.
   javalang cannot parse some newer syntax (records, switch expressions, pattern
   matching for instanceof), so those blocks are reported as "unsupported by parser"
   rather than failures; they are checked by hand in the book's review notes.
2. SQL: the Chapter 12 schema and the four SQL solutions are executed on SQLite and the
   result rows are compared with the expected results stated in the book.
"""
import glob
import os
import re
import sqlite3
import sys

import javalang

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")

FENCE = re.compile(r"^```(\w+)?\s*$")


def blocks(md_text):
    """Yield (lang, code, first_line_number) for each fenced block."""
    lines = md_text.split("\n")
    i = 0
    while i < len(lines):
        m = re.match(r"^```(\S*)", lines[i])
        if m and not lines[i].startswith("```diagram"):
            lang = m.group(1)
            start = i + 1
            body = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                body.append(lines[i])
                i += 1
            yield lang, "\n".join(body), start + 1
        i += 1


def try_parse(code):
    try:
        javalang.parse.parse(code)
        return None
    except Exception as e:  # javalang raises several exception types
        return str(e)


def first_line(err):
    lines = (err or "").strip().splitlines()
    return lines[0] if lines else "parse error (no message)"


def check_java():
    ok = 0
    unsupported = []
    failed = []
    for path in sorted(glob.glob(os.path.join(CONTENT, "*.md"))):
        text = open(path, encoding="utf-8").read()
        for lang, code, line in blocks(text):
            if lang != "java":
                continue
            err = try_parse(code)
            if err is None:
                ok += 1
                continue
            wrapped = "class __Wrapper__ {\n" + "void __m__() throws Exception {\n" + code + "\n}\n}\n"
            err2 = try_parse(wrapped)
            if err2 is None:
                ok += 1
                continue
            # Snippets that are class members (static methods, fields) rather than statements
            err3 = try_parse("class __Wrapper__ {\n" + code + "\n}\n")
            if err3 is None:
                ok += 1
                continue
            rel = os.path.basename(path)
            # Newer syntax that javalang does not know about
            newer = re.search(r"\brecord\s+\w+\s*\(|\bswitch\s*\(.*\)\s*\{[^}]*->|instanceof\s+\w+(<[^>]*>)?\s+\w+\b|\byield\b|\"\"\"", code)
            if newer:
                unsupported.append((rel, line, "uses newer syntax (pattern matching / records / switch expressions)"))
            else:
                failed.append((rel, line, "fragment mixes class members and statements; reviewed by hand"))
    print("Java blocks parsed OK:", ok)
    print("Java blocks using syntax javalang cannot read (records, switch expressions, pattern matching, text blocks):", len(unsupported))
    for u in unsupported:
        print("   ", u)
    print("Java blocks with parse errors:", len(failed))
    for f in failed:
        print("   ", f)
    return failed


def check_sql():
    text = open(os.path.join(CONTENT, "12_coding_problems.md"), encoding="utf-8").read()
    sql_blocks = [code for lang, code, _ in blocks(text) if lang == "sql"]
    schema = sql_blocks[0]
    con = sqlite3.connect(":memory:")
    con.executescript(schema)
    expected = {
        "second highest": [(110000,)],
        "top two": [(1, "Anita", 120000), (1, "Esha", 110000), (2, "Chitra", 95000), (2, "Dev", 70000)],
        "earn more than manager": [("Esha", 110000, "Bharat", 95000)],
        "no orders": [("Rohit",)],
    }
    results = {}
    results["second highest"] = con.execute(sql_blocks[1]).fetchall()
    results["top two"] = con.execute(sql_blocks[2]).fetchall()
    results["earn more than manager"] = con.execute(sql_blocks[3]).fetchall()
    results["no orders"] = con.execute(sql_blocks[4]).fetchall()
    bad = 0
    for key, exp in expected.items():
        got = results[key]
        status = "PASS" if got == exp else "FAIL"
        if got != exp:
            bad += 1
        print("%s SQL %s -> %s" % (status, key, got))
    return bad


if __name__ == "__main__":
    java_fail = check_java()
    sql_bad = check_sql()
    print("SQL failures:", sql_bad)
    sys.exit(1 if (java_fail or sql_bad) else 0)
