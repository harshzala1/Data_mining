#!/usr/bin/env python3
"""Runs every SQL example in Parts 4 (chapters 11 to 13) against SQLite and checks results.

SQLite is not MySQL or SQL Server. The queries used here are standard SQL (JOIN, GROUP BY,
window functions, CTEs). Syntax that differs between engines is noted in the guide, not tested.
"""
import sqlite3
import sys

SCHEMA = """
CREATE TABLE departments (dept_id INTEGER PRIMARY KEY, dept_name TEXT NOT NULL);
CREATE TABLE employees (
    emp_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    dept_id INTEGER REFERENCES departments(dept_id),
    salary INTEGER NOT NULL,
    manager_id INTEGER REFERENCES employees(emp_id)
);
INSERT INTO departments VALUES (1, 'Engineering'), (2, 'Sales'), (3, 'HR');
INSERT INTO employees VALUES
 (1, 'Asha',  1,    90000, NULL),
 (2, 'Ravi',  1,    75000, 1),
 (3, 'Meera', 2,    60000, 1),
 (4, 'Karan', 2,    65000, 3),
 (5, 'Priya', NULL, 50000, 1),
 (6, 'Dev',   1,    90000, 1);
"""

QUERIES = {
    "where_vs_having": """
        SELECT dept_id, COUNT(*) AS n
        FROM employees
        WHERE salary > 55000
        GROUP BY dept_id
        HAVING COUNT(*) >= 2
        ORDER BY dept_id
    """,
    "null_equals": "SELECT name FROM employees WHERE dept_id = NULL",
    "null_is": "SELECT name FROM employees WHERE dept_id IS NULL",
    "count_star_vs_col": "SELECT COUNT(*), COUNT(dept_id), COUNT(manager_id) FROM employees",
    "not_in_with_null": """
        SELECT name FROM employees
        WHERE emp_id NOT IN (SELECT manager_id FROM employees)
    """,
    "inner_join": """
        SELECT e.name, d.dept_name
        FROM employees e
        JOIN departments d ON e.dept_id = d.dept_id
        ORDER BY e.emp_id
    """,
    "left_join_count": """
        SELECT d.dept_name, COUNT(e.emp_id) AS headcount
        FROM departments d
        LEFT JOIN employees e ON e.dept_id = d.dept_id
        GROUP BY d.dept_name
        ORDER BY d.dept_name
    """,
    "where_vs_on_outer": """
        SELECT d.dept_name, e.name
        FROM departments d
        LEFT JOIN employees e ON e.dept_id = d.dept_id AND e.salary > 80000
        ORDER BY d.dept_name, e.name
    """,
    "where_after_outer": """
        SELECT d.dept_name, e.name
        FROM departments d
        LEFT JOIN employees e ON e.dept_id = d.dept_id
        WHERE e.salary > 80000
        ORDER BY d.dept_name, e.name
    """,
    "self_join_manager": """
        SELECT e.name AS employee, m.name AS manager
        FROM employees e
        LEFT JOIN employees m ON e.manager_id = m.emp_id
        ORDER BY e.emp_id
    """,
    "second_highest": """
        SELECT MAX(salary) AS second_highest
        FROM employees
        WHERE salary < (SELECT MAX(salary) FROM employees)
    """,
    "rank_vs_dense": """
        SELECT name, salary,
               RANK()       OVER (ORDER BY salary DESC) AS r,
               DENSE_RANK() OVER (ORDER BY salary DESC) AS dr
        FROM employees
        ORDER BY salary DESC, name
    """,
    "top_one_per_dept": """
        WITH ranked AS (
            SELECT name, dept_id, salary,
                   ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC, name) AS rn
            FROM employees
            WHERE dept_id IS NOT NULL
        )
        SELECT name, dept_id, salary FROM ranked WHERE rn = 1 ORDER BY dept_id
    """,
    "earns_more_than_manager": """
        SELECT e.name
        FROM employees e
        JOIN employees m ON e.manager_id = m.emp_id
        WHERE e.salary > m.salary
        ORDER BY e.name
    """,
    "avg_by_dept": """
        SELECT d.dept_name, ROUND(AVG(e.salary), 0) AS avg_salary
        FROM departments d
        JOIN employees e ON e.dept_id = d.dept_id
        GROUP BY d.dept_name
        ORDER BY d.dept_name
    """,
    "distinct_salaries": "SELECT DISTINCT salary FROM employees ORDER BY salary DESC",
    "top_three_limit": "SELECT name, salary FROM employees ORDER BY salary DESC, name LIMIT 3",
}


def run(conn, sql):
    cur = conn.execute(sql)
    return cur.fetchall()


def main():
    conn = sqlite3.connect(":memory:")
    conn.executescript(SCHEMA)
    failures = 0
    for key, sql in QUERIES.items():
        rows = run(conn, sql)
        print("== %s" % key)
        for r in rows:
            print("   ", r)
    # assertions for the claims made in the guide
    checks = {
        "where_vs_having": [(1, 3), (2, 2)],
        "null_equals": [],
        "null_is": [("Priya",)],
        "count_star_vs_col": [(6, 5, 5)],
        "not_in_with_null": [],
        "where_vs_on_outer": [("Engineering", "Asha"), ("Engineering", "Dev"), ("HR", None), ("Sales", None)],
        "where_after_outer": [("Engineering", "Asha"), ("Engineering", "Dev")],
        "second_highest": [(75000,)],
        "earns_more_than_manager": [("Karan",)],
        "distinct_salaries": [(90000,), (75000,), (65000,), (60000,), (50000,)],
    }
    for key, expected in checks.items():
        got = run(conn, QUERIES[key])
        ok = got == expected
        failures += 0 if ok else 1
        print("CHECK %-26s %s" % (key, "PASS" if ok else "FAIL got=%r expected=%r" % (got, expected)))
    rank = run(conn, QUERIES["rank_vs_dense"])
    print("CHECK rank_vs_dense ranks", [(r[2], r[3]) for r in rank])
    if [(r[2], r[3]) for r in rank] != [(1, 1), (1, 1), (3, 2), (4, 3), (5, 4), (6, 5)]:
        failures += 1
        print("CHECK rank_vs_dense FAIL")
    top = run(conn, QUERIES["top_one_per_dept"])
    print("CHECK top_one_per_dept", top)
    if top != [("Asha", 1, 90000), ("Karan", 2, 65000)]:
        failures += 1
    practice = {
        "p1": ("SELECT d.dept_name, SUM(e.salary) AS total FROM departments d JOIN employees e ON e.dept_id = d.dept_id GROUP BY d.dept_name ORDER BY d.dept_name",
               [("Engineering", 255000), ("Sales", 125000)]),
        "p2": ("SELECT d.dept_name FROM departments d JOIN employees e ON e.dept_id = d.dept_id GROUP BY d.dept_name HAVING AVG(e.salary) > 70000",
               [("Engineering",)]),
        "p3": ("SELECT name FROM employees WHERE manager_id IS NULL", [("Asha",)]),
        "p4": ("WITH r AS (SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS dr FROM employees) SELECT DISTINCT salary FROM r WHERE dr = 2",
               [(75000,)]),
        "p5": ("SELECT d.dept_name, COUNT(e.emp_id) AS headcount FROM departments d LEFT JOIN employees e ON e.dept_id = d.dept_id GROUP BY d.dept_name ORDER BY d.dept_name",
               [("Engineering", 3), ("HR", 0), ("Sales", 2)]),
    }
    for key, (sql, expected) in practice.items():
        got = run(conn, sql)
        ok = got == expected
        failures += 0 if ok else 1
        print("CHECK practice %s %s" % (key, "PASS" if ok else "FAIL got=%r" % (got,)))
    print("FAILURES", failures)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
