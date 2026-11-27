# Chapter 7: SQL and Database Basics

Relational databases store data in tables made of rows and columns, and SQL (Structured Query Language) is the standard way to define, change and query that data. Nearly every fresher role touches a database, so SQL questions are common in both written tests and technical rounds. This chapter covers the language, the design ideas behind it, and the query patterns interviewers ask for. The examples use standard SQL that runs on SQLite, MySQL, PostgreSQL and SQL Server, with notes where dialects differ.

## 7.1 SQL command families

| Family | Purpose | Commands |
|---|---|---|
| **DDL** (Data Definition) | Define structure | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| **DML** (Data Manipulation) | Change or read rows | `SELECT`, `INSERT`, `UPDATE`, `DELETE` |
| **DCL** (Data Control) | Grant or revoke access | `GRANT`, `REVOKE` |
| **TCL** (Transaction Control) | Group changes | `BEGIN`, `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

```sql
CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    dept       TEXT NOT NULL,
    cgpa       REAL CHECK (cgpa BETWEEN 0 AND 10)
);

INSERT INTO students (student_id, name, dept, cgpa)
VALUES (1, 'Asha', 'CSE', 8.6), (2, 'Ravi', 'ECE', 7.9), (3, 'Meera', 'CSE', 9.1);
```

## 7.2 Keys and constraints

- **Primary key:** uniquely identifies each row; cannot be `NULL`; one per table (it can span several columns).
- **Foreign key:** a column that references the primary key of another table, enforcing referential integrity.
- **Unique:** values must be distinct. Rules for multiple `NULL` values differ between databases.
- **NOT NULL, CHECK, DEFAULT:** restrict values at the column level.

## 7.3 Normalisation

Normalisation removes redundant data so updates do not create inconsistencies. The first three normal forms are the ones usually asked:

| Form | Rule | Typical violation |
|---|---|---|
| **1NF** | Each column holds atomic values; no repeating groups | A `phone_numbers` column holding "9800012345, 9800099999" |
| **2NF** | 1NF, and every non-key column depends on the whole primary key | In a composite key (course, student), storing `student_name` depends only on the student |
| **3NF** | 2NF, and no non-key column depends on another non-key column | Storing `dept_name` next to `dept_id` in the students table |

Normalising too far can make reads slow because of many joins. Denormalisation is a deliberate trade-off for reporting workloads.

## 7.4 Query execution order

Written order and execution order differ. Knowing the logical order explains why you cannot use a `SELECT` alias in a `WHERE` clause.

```diagram Logical order of a SELECT statement
FROM (tables) -> JOIN (combine rows) -> WHERE (filter rows) -> GROUP BY (form groups)
v
HAVING (filter groups) -> SELECT (compute columns and aliases) -> DISTINCT -> ORDER BY -> LIMIT / OFFSET
```

## 7.5 Joins

A join combines rows from two or more tables based on a condition. The table below shows the most common types. Assume table `A` has rows that match table `B` on one key, and some rows that do not match.

```diagram Join types
*INNER JOIN: only rows that match in both tables | LEFT JOIN: all rows of the left table plus matches | RIGHT JOIN: all rows of the right table plus matches | FULL OUTER JOIN: all rows from both, with NULLs where there is no match
```

```sql
CREATE TABLE courses (course_id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE enrolments (
    student_id INTEGER REFERENCES students(student_id),
    course_id  INTEGER REFERENCES courses(course_id),
    grade      TEXT,
    PRIMARY KEY (student_id, course_id)
);

SELECT s.name, c.title, e.grade
FROM enrolments AS e
JOIN students AS s ON s.student_id = e.student_id
JOIN courses  AS c ON c.course_id  = e.course_id
ORDER BY s.name;
```

A `CROSS JOIN` returns every combination of rows (a Cartesian product). A **self join** joins a table to itself, for example to find employees and their managers.

## 7.6 Aggregates, GROUP BY and HAVING

Aggregate functions (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) compute one value from a group of rows. `WHERE` filters individual rows before grouping; `HAVING` filters the groups after aggregation. `COUNT(*)` counts all rows, while `COUNT(column)` counts non-NULL values in that column.

```sql
SELECT dept, COUNT(*) AS students, ROUND(AVG(cgpa), 2) AS avg_cgpa
FROM students
GROUP BY dept
HAVING COUNT(*) >= 2;
```

## 7.7 Subqueries, set operators and NULL

A **subquery** is a query nested inside another. A **correlated subquery** refers to a column of the outer query and runs once per outer row. `EXISTS` checks whether a subquery returns any row. `UNION` combines results and removes duplicates; `UNION ALL` keeps them and is faster.

`NULL` means "unknown", not zero or empty text. Any comparison with `NULL` (including `= NULL`) yields `UNKNOWN`, so use `IS NULL` or `IS NOT NULL`. Aggregates ignore `NULL` values except `COUNT(*)`.

## 7.8 DELETE, TRUNCATE and DROP

| Command | Removes | Can use WHERE? | Rollback in transaction | Typical use |
|---|---|---|---|---|
| `DELETE` | Selected rows | Yes | Yes | Remove specific rows; fires triggers |
| `TRUNCATE` | All rows, usually resetting identity counters | No | Depends on the database | Empty a table quickly |
| `DROP` | The table and its definition | No | Depends on the database | Remove a table entirely |

## 7.9 Indexes, views and transactions

An **index** is a separate structure, usually a B-tree, that lets the database find rows without scanning the whole table. Indexes speed up `WHERE`, `JOIN` and `ORDER BY`, but each insert, update or delete must also update the indexes, and they use storage. Index foreign-key columns and frequently filtered columns.

A **view** is a saved query that behaves like a virtual table. A **transaction** groups statements into one unit of work. Transactions follow the **ACID** properties: **A**tomicity (all or nothing), **C**onsistency (constraints hold), **I**solation (concurrent transactions do not see each other's partial work), and **D**urability (committed data survives a crash).

Isolation levels trade consistency for concurrency: Read Uncommitted allows dirty reads; Read Committed prevents dirty reads; Repeatable Read prevents non-repeatable reads; Serializable prevents phantom reads too. The default level depends on the database.

## 7.10 Window functions

Window functions compute a value for each row using a set of related rows, without collapsing them into one row as `GROUP BY` does. `ROW_NUMBER()` gives unique sequential numbers, `RANK()` leaves gaps after ties, and `DENSE_RANK()` does not leave gaps.

```sql
SELECT name, dept, cgpa,
       RANK() OVER (PARTITION BY dept ORDER BY cgpa DESC) AS rank_in_dept
FROM students;
```

## 7.11 Preventing SQL injection

Never build SQL by concatenating user input, because input such as `' OR '1'='1` changes the meaning of the query. Use **parameterised queries** or prepared statements, where the database receives the SQL text and the values separately. Every mainstream language and ORM supports this.

> **Real-World Example:** An online admissions portal lets applicants search colleges by city. A developer first wrote `"SELECT * FROM colleges WHERE city = '" + city + "'"`. A tester entered `' OR '1'='1` and saw every record. The fix was a parameterised query, `WHERE city = ?`, plus a unit test that includes a malicious input. The same lesson applies to every search box in a real product.

> **Common Mistake:** Writing `WHERE cgpa = NULL` or `WHERE manager_id <> 5` and expecting NULL rows to be included. Use `IS NULL`, and remember that `<>` also excludes rows where the column is NULL.

> **Interview Tip:** For a join question, draw the two tables on the whiteboard, mark the matched rows, and write the result. Interviewers often ask "what is the row count?" next, so be ready to count the NULLs that LEFT JOIN produces.

## 7.12 Interview questions: SQL and databases

Q: What is the difference between DDL, DML, DCL and TCL?
A: DDL defines structure (`CREATE`, `ALTER`, `DROP`). DML manipulates data (`SELECT`, `INSERT`, `UPDATE`, `DELETE`). DCL controls access (`GRANT`, `REVOKE`). TCL manages transactions (`COMMIT`, `ROLLBACK`, `SAVEPOINT`).

Q: What is a primary key, and how is it different from a unique key?
A: A primary key uniquely identifies each row and cannot contain `NULL`. A table has one primary key. A unique key also requires distinct values but is allowed to be `NULL` in most databases, and a table can have several unique keys.

Q: What is a foreign key?
A: A column that references the primary key (or a unique key) of another table. It guarantees referential integrity: you cannot insert an enrolment for a student who does not exist, and by default you cannot delete a student who still has enrolments.

Q: What is normalisation?
A: The process of organising tables to remove redundancy and update anomalies. First normal form requires atomic values. Second normal form removes partial dependencies on a composite key. Third normal form removes transitive dependencies between non-key columns.

Q: What is the difference between `WHERE` and `HAVING`?
A: `WHERE` filters individual rows before grouping and cannot use aggregate functions. `HAVING` filters groups after aggregation and can use aggregates such as `COUNT(*) > 3`.

Q: What is the difference between `INNER JOIN` and `LEFT JOIN`?
A: `INNER JOIN` returns only rows where the join condition matches in both tables. `LEFT JOIN` returns all rows from the left table, and fills the right-side columns with `NULL` where there is no match.

Q: What is a `FULL OUTER JOIN`, and when do you use it?
A: It returns all rows from both tables, with `NULL`s on whichever side has no match. It is useful for reconciliation, such as finding records present in one system but missing in another. MySQL does not support it directly and needs a `UNION` of two outer joins.

Q: What is a self join?
A: Joining a table to itself, using two different aliases. For example, `employees e JOIN employees m ON e.manager_id = m.employee_id` returns each employee with their manager's name.

Q: What is the difference between `DELETE`, `TRUNCATE` and `DROP`?
A: `DELETE` removes selected rows, can use `WHERE`, fires triggers and can be rolled back. `TRUNCATE` removes all rows quickly and resets identity values; it cannot take a `WHERE` clause. `DROP` removes the table definition and its data entirely.

Q: What is the difference between `UNION` and `UNION ALL`?
A: Both combine the results of two queries with the same column structure. `UNION` removes duplicate rows, which requires a sort or hash step. `UNION ALL` keeps every row and is faster, so use it when duplicates are impossible or acceptable.

Q: How do `NULL` values behave in comparisons?
A: `NULL` represents an unknown value, so `NULL = NULL` evaluates to unknown rather than true. Use `IS NULL` and `IS NOT NULL`. In aggregates, `COUNT(column)` and `AVG` skip NULLs, but `COUNT(*)` counts rows.

Q: What is the difference between `COUNT(*)` and `COUNT(column)`?
A: `COUNT(*)` counts all rows in the group, including rows with `NULL` values. `COUNT(column)` counts only the rows where that column is not `NULL`.

Q: What is an index, and what are the trade-offs?
A: An index is an auxiliary data structure, typically a B-tree, that allows the database to locate rows quickly without a full table scan. It speeds up reads that filter or sort on the indexed columns. The costs are extra storage and slower writes, because every insert, update or delete must maintain the index.

Q: What is a clustered and non-clustered index?
A: A clustered index determines the physical order of rows in the table, so a table can have only one. A non-clustered index is a separate structure that points to the rows. In MySQL InnoDB the primary key is the clustered index; SQL Server makes the primary key clustered by default.

Q: What is a view?
A: A named, saved query that can be selected from like a table. Views simplify complex queries and restrict which columns users see. A view does not store data itself, unless it is a materialised view, which some databases support.

Q: What does ACID mean?
A: Atomicity: a transaction completes entirely or not at all. Consistency: each transaction moves the database from one valid state to another. Isolation: concurrent transactions behave as if they ran one at a time, at the chosen isolation level. Durability: committed changes survive a crash.

Q: What are the transaction isolation levels?
A: From weakest to strongest: Read Uncommitted (dirty reads possible), Read Committed (no dirty reads), Repeatable Read (no non-repeatable reads), and Serializable (no phantom reads either). Stronger levels reduce concurrency and can increase lock waits or retries.

Q: What is the difference between `ROW_NUMBER`, `RANK` and `DENSE_RANK`?
A: All three are window functions. `ROW_NUMBER` assigns a unique sequence even among ties. `RANK` gives tied rows the same number and skips the next numbers. `DENSE_RANK` gives ties the same number without skipping. For scores 90, 90, 80, `RANK` gives 1, 1, 3 and `DENSE_RANK` gives 1, 1, 2.

Q: How do you find the second highest salary in a table?
A: Use `SELECT MAX(salary) FROM employees WHERE salary < (SELECT MAX(salary) FROM employees);`. An alternative is `DENSE_RANK() OVER (ORDER BY salary DESC)` and selecting rank 2. Using `LIMIT 1 OFFSET 1` on a sorted distinct list also works in databases that support it.

Q: What is SQL injection, and how do you prevent it?
A: It is an attack in which user input alters the structure of a SQL query, for example to bypass a login. Prevent it with parameterised queries or prepared statements, validate inputs, apply least-privilege database accounts, and never concatenate user text into SQL.

Q: What is a stored procedure, and what are its benefits?
A: A named set of SQL statements stored in the database and executed by name with parameters. Benefits include reusable logic, fewer network round trips, and centralised permissions. The drawbacks are that logic becomes harder to version and test, and it ties the application to one database dialect.

Q: What is the difference between a condition in the `WHERE` clause and one in the `ON` clause of an outer join?
A: In an outer join, the `ON` clause decides which rows match, and unmatched left rows are still kept with `NULL`s. A condition in `WHERE` is applied after the join, and it removes rows whose right-side values are `NULL`, which turns the outer join into an inner join.

Q: What is a composite primary key?
A: A primary key made of two or more columns whose combination is unique, such as `(student_id, course_id)` in an enrolment table. It prevents the same student enrolling in the same course twice, and it needs no separate surrogate ID.

Q: How is `EXISTS` different from `IN`?
A: `EXISTS` returns true if the subquery produces at least one row, and it can stop at the first match. `IN` compares a value against a list of values. `EXISTS` is safe when the subquery can return `NULL`, whereas `NOT IN` returns no rows if its list contains a `NULL`, so `NOT EXISTS` is the safer choice for "does not have" queries.

Q: What is a deadlock in a database, and how is it handled?
A: A deadlock occurs when two transactions each hold a lock the other needs, so neither can proceed. The database detects the cycle, chooses one transaction as the victim, rolls it back and returns an error, so the other transaction can finish. The application should retry the rolled-back transaction.

> **Key Takeaways**
> - Know the logical order of a SELECT; it explains alias and HAVING rules.
> - Choose joins by which unmatched rows you want to keep.
> - `WHERE` filters rows, `HAVING` filters groups; `NULL` needs `IS NULL`.
> - Index foreign keys and filtered columns; be ready to explain the write cost.
> - Use parameterised queries every time user input is involved.
