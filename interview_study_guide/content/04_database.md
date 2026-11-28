# Part 4: SQL and DBMS

SQL is tested in almost every campus interview. Acty's reported round includes SQL. Raapyd lists MySQL or MongoDB in its fresher requirements. Every query in this part was run against SQLite and the printed results match what the guide shows. Dialect differences, such as `LIMIT` in MySQL against `TOP` in SQL Server, are marked.

### Sample data for this part

All queries in chapters 11 to 13 use these two tables.

| emp_id | name | dept_id | salary | manager_id |
|---|---|---|---|---|
| 1 | Asha | 1 | 90000 | NULL |
| 2 | Ravi | 1 | 75000 | 1 |
| 3 | Meera | 2 | 60000 | 1 |
| 4 | Karan | 2 | 65000 | 3 |
| 5 | Priya | NULL | 50000 | 1 |
| 6 | Dev | 1 | 90000 | 1 |

| dept_id | dept_name |
|---|---|
| 1 | Engineering |
| 2 | Sales |
| 3 | HR |

:::study
Create these two tables in MySQL Workbench, SQL Server Management Studio, or any SQLite browser. Run the queries yourself. Writing them is faster to learn than reading them.
:::

## SQL essentials

Chapter 11 covers the statements that come up in every round: the language groups, the order in which a SELECT is evaluated, `WHERE` versus `HAVING`, aggregates, and `NULL`.

### The language groups

| Group | Stands for | Statements | Purpose |
|---|---|---|---|
| DDL | Data Definition Language | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` | Define or change structure |
| DML | Data Manipulation Language | `SELECT`, `INSERT`, `UPDATE`, `DELETE` | Read and change rows |
| DCL | Data Control Language | `GRANT`, `REVOKE` | Permissions |
| TCL | Transaction Control Language | `COMMIT`, `ROLLBACK`, `SAVEPOINT` | Group changes into transactions |

### The order a SELECT is evaluated

You write `SELECT ... FROM ... WHERE ... GROUP BY ... HAVING ... ORDER BY ... LIMIT`. The database evaluates these in a different order, which explains many surprises.

:::flow Logical order of evaluation
FROM and JOIN -> WHERE (filter rows) -> GROUP BY (form groups) -> HAVING (filter groups)
SELECT (compute columns) -> ORDER BY (sort) -> LIMIT or TOP (keep first rows)
:::

Q: Why can't I use a column alias from `SELECT` in the `WHERE` clause?
A: Because `WHERE` is evaluated before `SELECT`. The alias does not exist yet. Repeat the expression in `WHERE`, or use a subquery or CTE.

### WHERE versus HAVING

Q: What is the difference between `WHERE` and `HAVING`?
A: `WHERE` filters individual rows before grouping. `HAVING` filters groups after aggregation, so it can use `COUNT`, `SUM` and `AVG`.

```sql
SELECT dept_id, COUNT(*) AS n
FROM employees
WHERE salary > 55000
GROUP BY dept_id
HAVING COUNT(*) >= 2
ORDER BY dept_id;
```

```output
dept_id | n
1       | 3
2       | 2
```

Only employees earning more than 55,000 are counted. The `HAVING` clause keeps the groups with at least two of them.

:::trap
`WHERE COUNT(*) > 1` is an error. The aggregate is not known yet at the `WHERE` stage. Move the condition to `HAVING`.
:::

### NULL: the most common trap

`NULL` means unknown, not zero and not an empty string. Any comparison with `NULL`, including `=` and `<>`, gives `NULL`, which is not true. Only `WHERE` keeps rows where the condition is true.

```sql
SELECT name FROM employees WHERE dept_id = NULL;
SELECT name FROM employees WHERE dept_id IS NULL;
```

```output
(no rows)

name
Priya
```

Q: Why does the first query return nothing?
A: `dept_id = NULL` evaluates to unknown, so no row is kept. Use `IS NULL` or `IS NOT NULL`.

### COUNT(*) versus COUNT(column)

`COUNT(*)` counts rows. `COUNT(column)` counts rows where that column is not `NULL`.

```sql
SELECT COUNT(*), COUNT(dept_id), COUNT(manager_id) FROM employees;
```

```output
6 | 5 | 5
```

:::trap
`dept_id` has one `NULL` (Priya) and `manager_id` has one (Asha). `COUNT(*)` is 6, but the other two counts are 5.
:::

### NOT IN with NULL

Q: Why does `NOT IN` return nothing here?
A: The subquery returns the manager IDs, and one of them is `NULL`. For each employee, `x NOT IN (..., NULL)` is unknown when `x` is not in the list, so no row is returned. Use `NOT EXISTS`, or exclude the nulls inside the subquery.

```sql
SELECT name FROM employees
WHERE emp_id NOT IN (SELECT manager_id FROM employees);
```

```output
(no rows)
```

:::say
"`NOT IN` is dangerous when the list can contain `NULL`. I use `NOT EXISTS` for that case, because it handles nulls the way I expect."
:::

### Aggregates, DISTINCT, LIMIT and TOP

Q: What do `COUNT`, `SUM`, `AVG`, `MIN` and `MAX` ignore?
A: They ignore `NULL` values. `COUNT(*)` is the exception, because it counts rows.

Q: What is the difference between `DISTINCT` and `GROUP BY`?
A: Both remove duplicates. `GROUP BY` groups rows so you can aggregate them. `DISTINCT` simply returns unique rows of the selected columns.

```sql
SELECT DISTINCT salary FROM employees ORDER BY salary DESC;
SELECT name, salary FROM employees ORDER BY salary DESC, name LIMIT 3;
```

```output
90000
75000
65000
60000
50000

name | salary
Asha | 90000
Dev  | 90000
Ravi | 75000
```

:::tip
`LIMIT 3` is MySQL and SQLite syntax. SQL Server uses `SELECT TOP 3`. Say which dialect you know and that the logic is the same. Always add a second sort column, such as `name`, so ties are ordered predictably.
:::

### String and pattern matching

- `LIKE 'A%'` matches strings starting with `A`. `LIKE '%a'` matches strings ending in `a`.
- `_` matches exactly one character.
- Case sensitivity depends on the database and collation. MySQL is usually case-insensitive for default collations, while SQL Server depends on its collation.

:::key
- Know the logical order of a SELECT. It explains why `WHERE` cannot use aggregates or aliases.
- `WHERE` filters rows and `HAVING` filters groups.
- Compare with `IS NULL`, never `= NULL`.
- `COUNT(*)` counts rows; `COUNT(column)` skips nulls.
- Beware `NOT IN` when the list may contain `NULL`.
:::

## Joins and subqueries

Chapter 12 covers joins, which are the most common SQL question after `WHERE` and `GROUP BY`.

### Join types

| Join | Keeps | Example result on this data |
|---|---|---|
| `INNER JOIN` | Rows with a match on both sides | 5 employees, because Priya has no department |
| `LEFT JOIN` | Every row from the left table, plus matches | Every department, including HR with no employees |
| `RIGHT JOIN` | Every row from the right table, plus matches | Same as LEFT JOIN with the tables swapped. Supported in MySQL and SQL Server. |
| `FULL OUTER JOIN` | Every row from both tables | Not supported in MySQL; use `UNION` of LEFT and RIGHT |
| `CROSS JOIN` | Every combination of rows | 3 departments times 6 employees = 18 rows |

### INNER and LEFT JOIN

```sql
SELECT e.name, d.dept_name
FROM employees e
JOIN departments d ON e.dept_id = d.dept_id
ORDER BY e.emp_id;
```

```output
Asha   | Engineering
Ravi   | Engineering
Meera  | Sales
Karan  | Sales
Dev    | Engineering
```

Priya is missing, because her `dept_id` is `NULL` and does not match any department.

```sql
SELECT d.dept_name, COUNT(e.emp_id) AS headcount
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id
GROUP BY d.dept_name
ORDER BY d.dept_name;
```

```output
Engineering | 3
HR          | 0
Sales       | 2
```

:::trap
`COUNT(e.emp_id)` gives 0 for HR, but `COUNT(*)` would give 1, because a LEFT JOIN row exists with NULLs on the right. Always count a column from the right-hand table.
:::

### Where the condition goes in an outer join

This is one of the most important join questions. A condition in `ON` filters which rows are matched. A condition in `WHERE` runs after the join and can remove the unmatched rows.

```sql
-- Condition in ON: keeps every department
SELECT d.dept_name, e.name
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id AND e.salary > 80000
ORDER BY d.dept_name, e.name;

-- Condition in WHERE: removes departments with no match
SELECT d.dept_name, e.name
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id
WHERE e.salary > 80000
ORDER BY d.dept_name, e.name;
```

```output
-- ON version
Engineering | Asha
Engineering | Dev
HR          | NULL
Sales       | NULL

-- WHERE version
Engineering | Asha
Engineering | Dev
```

:::interviewer
"Why does moving the condition from `ON` to `WHERE` change the result?" Answer: in an outer join, `WHERE` runs after the join. Rows where the right-hand side is `NULL` fail the comparison and disappear. The `ON` version keeps those rows and only fills their right-hand columns with `NULL`.
:::

### Self join

A self join joins a table to itself. It is the standard way to query a manager hierarchy.

```sql
SELECT e.name AS employee, m.name AS manager
FROM employees e
LEFT JOIN employees m ON e.manager_id = m.emp_id
ORDER BY e.emp_id;
```

```output
Asha   | NULL
Ravi   | Asha
Meera  | Asha
Karan  | Meera
Priya  | Asha
Dev    | Asha
```

Use `LEFT JOIN` here. An `INNER JOIN` would hide Asha, because she has no manager.

### Subqueries

Q: What is the difference between a correlated and a non-correlated subquery?
A: A non-correlated subquery runs once and does not refer to the outer query. A correlated subquery refers to a column of the outer row, so it runs once for each outer row. `EXISTS` is usually a correlated subquery.

```sql
-- Second highest salary, without window functions
SELECT MAX(salary) AS second_highest
FROM employees
WHERE salary < (SELECT MAX(salary) FROM employees);
```

```output
75000
```

```sql
-- Employees who earn more than their manager
SELECT e.name
FROM employees e
JOIN employees m ON e.manager_id = m.emp_id
WHERE e.salary > m.salary
ORDER BY e.name;
```

```output
Karan
```

Karan earns 65,000 and his manager Meera earns 60,000.

### CTEs

A common table expression, written with `WITH`, names an intermediate result. Use it when a query is hard to read in one step. It also makes the window function examples in chapter 13 much easier to follow.

:::key
- `WHERE` filters rows, `ON` decides matches. The difference matters in outer joins.
- Use LEFT JOIN when you need every row from one side.
- Count a column from the right-hand table, not `*`, to get zero for empty groups.
- A self join is how you query a hierarchy such as employee and manager.
:::

## Window functions and practice problems

Window functions compute a value for each row using a set of related rows, without collapsing the rows the way `GROUP BY` does. This is the topic that separates good SQL answers from average ones.

### RANK, DENSE_RANK and ROW_NUMBER

| Function | Ties | Gap after a tie | Typical use |
|---|---|---|---|
| `ROW_NUMBER()` | Gives every row a different number | No gaps | Pick exactly one row per group |
| `RANK()` | Tied rows share a number | Yes, the next number is skipped | Competition ranking, 1, 1, 3 |
| `DENSE_RANK()` | Tied rows share a number | No, the next number is consecutive | Ranking distinct levels, 1, 1, 2 |

```sql
SELECT name, salary,
       RANK()       OVER (ORDER BY salary DESC) AS r,
       DENSE_RANK() OVER (ORDER BY salary DESC) AS dr
FROM employees
ORDER BY salary DESC, name;
```

```output
Asha  | 90000 | 1 | 1
Dev   | 90000 | 1 | 1
Ravi  | 75000 | 3 | 2
Karan | 65000 | 4 | 3
Meera | 60000 | 5 | 4
Priya | 50000 | 6 | 5
```

Q: What is the difference between `RANK` and `DENSE_RANK` for 90, 90, 75?
A: `RANK` gives 1, 1, 3, skipping 2 because two rows share first place. `DENSE_RANK` gives 1, 1, 2 with no gap.

### Top one row per group

Q: How do you get the highest-paid employee in each department?
A: Partition by department, order by salary descending, number the rows with `ROW_NUMBER`, and keep row 1. Add a second sort key such as `name` so ties are broken the same way every time.

```sql
WITH ranked AS (
    SELECT name, dept_id, salary,
           ROW_NUMBER() OVER (PARTITION BY dept_id ORDER BY salary DESC, name) AS rn
    FROM employees
    WHERE dept_id IS NOT NULL
)
SELECT name, dept_id, salary
FROM ranked
WHERE rn = 1
ORDER BY dept_id;
```

```output
Asha  | 1 | 90000
Karan | 2 | 65000
```

:::trap
Priya is excluded by `WHERE dept_id IS NOT NULL`. Without that filter, she would be the only member of a partition with a `NULL` key. Decide what your query should do with missing keys, and say so.
:::

### Practice set: write these without looking

Each problem is worded as an interviewer would ask it. Solutions follow the sample data above.

1. Find the total salary for each department, sorted by department name.
2. List departments with an average salary above 70,000.
3. Find the employees who have no manager.
4. Find the second highest distinct salary using `DENSE_RANK`.
5. Count the employees in each department, including departments with none.

```sql
-- 1. Total salary per department
SELECT d.dept_name, SUM(e.salary) AS total
FROM departments d
JOIN employees e ON e.dept_id = d.dept_id
GROUP BY d.dept_name
ORDER BY d.dept_name;

-- 2. Departments with average salary above 70,000
SELECT d.dept_name
FROM departments d
JOIN employees e ON e.dept_id = d.dept_id
GROUP BY d.dept_name
HAVING AVG(e.salary) > 70000;

-- 3. Employees with no manager
SELECT name FROM employees WHERE manager_id IS NULL;

-- 4. Second highest distinct salary
WITH r AS (
    SELECT salary, DENSE_RANK() OVER (ORDER BY salary DESC) AS dr
    FROM employees
)
SELECT DISTINCT salary FROM r WHERE dr = 2;

-- 5. Headcount per department, including empty ones
SELECT d.dept_name, COUNT(e.emp_id) AS headcount
FROM departments d
LEFT JOIN employees e ON e.dept_id = d.dept_id
GROUP BY d.dept_name
ORDER BY d.dept_name;
```

```output
1. Engineering | 255000
   Sales       | 125000
2. Engineering
3. Asha
4. 75000
5. Engineering | 3
   HR          | 0
   Sales       | 2
```

:::study
Write each answer on paper before typing it. For problem 4, try `RANK() = 2` instead of `DENSE_RANK() = 2`. It returns nothing here, because two employees share first place and `RANK` skips second place. That is the reason to choose `DENSE_RANK` for "second highest".
:::

## DBMS fundamentals

Chapter 14 covers the theory that interviewers ask in addition to SQL: keys, normalisation, transactions, indexes and the choice between SQL and NoSQL.

### Keys

| Key | Meaning | Example |
|---|---|---|
| Primary key | Uniquely identifies each row. Cannot be `NULL`. Only one per table. | `emp_id` |
| Unique key | Unique values, but may allow one `NULL` (depends on the database). | `email` |
| Foreign key | Refers to a primary key in another table, enforcing valid references. | `employees.dept_id` |
| Candidate key | Any column set that could be a primary key | `emp_id`, or `email` if it is unique |
| Composite key | A key made of two or more columns | `(order_id, product_id)` |

Q: What does a foreign key enforce?
A: That every non-null value in the child column exists in the parent table. It also prevents deleting a parent row that children still refer to, unless you define a cascade.

### Normalisation

Normalisation removes repeated data and the update problems that come with it. Here is a table that is not normalised.

```text
order_id | customer | customer_city | product | price
1        | Asha     | Ahmedabad     | Laptop  | 60000
2        | Asha     | Ahmedabad     | Mouse   | 800
```

Q: What goes wrong with this design?
A: `customer_city` is repeated. If Asha moves, you must update every row, and you might miss one. That is an update anomaly.

| Form | Rule | Fix for the example |
|---|---|---|
| 1NF | Each column holds atomic values, and rows are unique | Split multi-value cells into rows |
| 2NF | 1NF, plus no partial dependency on part of a composite key | Move product details out of the order-line table |
| 3NF | 2NF, plus no transitive dependency through a non-key column | Move `customer_city` into a `customers` table |

:::tip
Say what you gain: fewer update anomalies, less storage for repeated values, and simpler inserts. Also say what you lose: some queries need more joins. Real systems sometimes denormalise for read speed, and you should be ready to explain when.
:::

### ACID properties

Q: What does ACID stand for?
A: Atomicity, Consistency, Isolation and Durability. A transaction is a group of operations that either all succeed or all fail.

| Property | Plain meaning | Example |
|---|---|---|
| Atomicity | All or nothing | A bank transfer debits one account and credits the other, or neither happens |
| Consistency | Rules hold before and after | A balance cannot go negative if a constraint says so |
| Isolation | Concurrent transactions do not see each other's half-finished work | Two people booking the last seat |
| Durability | Committed data survives a crash | After `COMMIT`, a power cut does not lose the transfer |

Q: What are the isolation levels?
A: From weakest to strongest: read uncommitted, read committed, repeatable read and serializable. Weaker levels allow dirty reads, non-repeatable reads or phantom rows. Serializable is the strongest and can be slower.

### Indexes

Q: What is an index and what does it cost?
A: An index is an extra data structure, usually a B-tree, that lets the database find rows without scanning the whole table. It speeds up reads on the indexed columns but slows down inserts and updates, and it uses extra storage.

Q: When would you add an index?
A: On columns that appear often in `WHERE`, `JOIN` or `ORDER BY`, and that have many distinct values. A primary key is indexed automatically in most databases.

:::verify
If your resume says you "optimised query performance", you must be able to name the query, the index or change you made, and the measured before and after time. Do not claim an optimisation you did not measure.
:::

### DELETE, TRUNCATE and DROP

| Command | Removes | Can be rolled back? | Triggers `DELETE` triggers? | Typical use |
|---|---|---|---|---|
| `DELETE FROM t WHERE ...` | Chosen rows | Yes, inside a transaction | Yes | Remove specific rows |
| `TRUNCATE TABLE t` | All rows, keeps the structure | Depends on the database; MySQL commits implicitly | No | Empty a table quickly |
| `DROP TABLE t` | The table and its structure | Depends on the database | No | Remove the table entirely |

Q: Why is `TRUNCATE` faster than `DELETE` without a `WHERE`?
A: It removes all rows at once without logging each row deletion, and it resets identity counters in most databases.

### SQL or MongoDB?

Q: When would you choose MongoDB over MySQL?
A: When the data has a flexible structure that changes often, such as product attributes that differ for each category, and when reads are mostly whole documents. Choose MySQL when relationships, transactions across several tables and strict constraints matter, such as orders, payments and inventory.

:::say
"I would use MySQL for orders and payments, because I need transactions and foreign keys. I would use MongoDB for a catalogue with changing fields, because each product document can have different attributes."
:::

:::key
- Primary keys identify rows; foreign keys protect references.
- Normalise to remove update anomalies. Denormalise only with a reason.
- ACID is the promise of a transaction. Name all four letters.
- An index speeds up reads and slows down writes.
- `DELETE` removes chosen rows, `TRUNCATE` empties a table, `DROP` removes the table.
:::

### Self-test

- [ ] I can write a GROUP BY query with HAVING from memory.
- [ ] I can explain why `= NULL` returns nothing.
- [ ] I can predict the output of the outer join with the condition in `ON` and in `WHERE`.
- [ ] I can write a self join for the manager table.
- [ ] I can explain RANK, DENSE_RANK and ROW_NUMBER with an example.
- [ ] I can name the four ACID properties and give an example of atomicity.
- [ ] I can explain why `NOT IN` fails when the list contains `NULL`.
