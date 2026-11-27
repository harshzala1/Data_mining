"""Executes the SQL used in Chapter 7 and the SQL tricky questions (Chapter 11)
against SQLite and prints the results, so the outputs stated in the book can be checked."""
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()
cur.executescript("""
CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name       TEXT NOT NULL,
    dept       TEXT NOT NULL,
    cgpa       REAL CHECK (cgpa BETWEEN 0 AND 10)
);
INSERT INTO students (student_id, name, dept, cgpa)
VALUES (1, 'Asha', 'CSE', 8.6), (2, 'Ravi', 'ECE', 7.9), (3, 'Meera', 'CSE', 9.1);
CREATE TABLE courses (course_id INTEGER PRIMARY KEY, title TEXT NOT NULL);
CREATE TABLE enrolments (
    student_id INTEGER REFERENCES students(student_id),
    course_id  INTEGER REFERENCES courses(course_id),
    grade      TEXT,
    PRIMARY KEY (student_id, course_id)
);
INSERT INTO courses VALUES (10, 'Databases'), (11, 'Compilers');
INSERT INTO enrolments VALUES (1, 10, 'A'), (3, 10, 'B'), (3, 11, 'A');
""")


def show(title, sql):
    cur.execute(sql)
    cols = [d[0] for d in cur.description]
    rows = cur.fetchall()
    print("--", title)
    print("   ", cols)
    for r in rows:
        print("   ", r)


show("Ch7 join example",
     """SELECT s.name, c.title, e.grade FROM enrolments AS e
        JOIN students AS s ON s.student_id = e.student_id
        JOIN courses  AS c ON c.course_id  = e.course_id ORDER BY s.name""")
show("Ch7 GROUP BY / HAVING",
     """SELECT dept, COUNT(*) AS students, ROUND(AVG(cgpa), 2) AS avg_cgpa
        FROM students GROUP BY dept HAVING COUNT(*) >= 2""")
show("Ch7 window function RANK",
     """SELECT name, dept, cgpa, RANK() OVER (PARTITION BY dept ORDER BY cgpa DESC) AS rank_in_dept
        FROM students""")
try:
    cur.execute("INSERT INTO students VALUES (9, 'X', 'CSE', 11)")
    print("-- Ch7 CHECK constraint NOT enforced (unexpected)")
except sqlite3.IntegrityError as e:
    print("-- Ch7 CHECK constraint enforced:", e)

show("T42 NULL comparisons", "SELECT NULL = NULL, NULL IS NULL")
cur.executescript("CREATE TABLE nums (value INTEGER); INSERT INTO nums VALUES (1), (2), (NULL);")
show("T43 NOT IN with NULL in list (expect 0)",
     "SELECT COUNT(*) FROM nums WHERE value NOT IN (1, NULL)")
show("T44 COUNT(*), COUNT(value), AVG(value)",
     "SELECT COUNT(*), COUNT(value), AVG(value) FROM nums")
cur.executescript("""
CREATE TABLE s2 (id INTEGER, name TEXT);
CREATE TABLE m2 (student_id INTEGER, score INTEGER);
INSERT INTO s2 VALUES (1, 'Asha'), (2, 'Ravi');
INSERT INTO m2 VALUES (1, 80);
""")
show("T45 LEFT JOIN + WHERE on right table (expect Asha only)",
     "SELECT s.name FROM s2 s LEFT JOIN m2 m ON m.student_id = s.id WHERE m.score > 50")
show("T45 fix: condition in ON clause (Ravi kept)",
     "SELECT s.name, m.score FROM s2 s LEFT JOIN m2 m ON m.student_id = s.id AND m.score > 50")
cur.executescript("CREATE TABLE emp (salary INT); INSERT INTO emp VALUES (100),(200),(200),(300);")
show("Ch7 second highest salary (expect 200)",
     "SELECT MAX(salary) FROM emp WHERE salary < (SELECT MAX(salary) FROM emp)")
cur.executescript("CREATE TABLE sc (v INT); INSERT INTO sc VALUES (90),(90),(80);")
show("Ch7 RANK vs DENSE_RANK on 90,90,80 (expect 1,1,3 and 1,1,2)",
     """SELECT v, RANK() OVER (ORDER BY v DESC) r, DENSE_RANK() OVER (ORDER BY v DESC) d FROM sc""")
con.close()
