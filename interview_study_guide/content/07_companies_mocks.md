# Part 7: Companies, Mock Interviews and Final Checklist

This part brings everything together. It gives company notes you can use on the day, a bank of mock questions with short answers, a timed mock script, and the final checklist.

## Company notes: Acty System India

Acty is the first of the two interviews. Use these notes on the day.

| Item | Note | Status |
|---|---|---|
| Parent group | Acty Group, headquartered in Japan | Public company pages |
| Indian base | Mumbai, with offices in Ahmedabad, Pune and Bengaluru | Public company pages |
| Ahmedabad office | Prahladnagar, Ahmedabad | Public company pages |
| Reported rounds | Coding with arrays, strings and patterns; OOP; Java exceptions; SQL; aptitude | Candidate reports in your notes |

Q: What should I prepare for Acty specifically?
A: Coding with arrays, strings and patterns (Part 2), OOP and Java exceptions (Part 3), SQL (Part 4). Practise aptitude separately, because this guide does not cover it.

:::say
"I'm interested in Acty because the group works with Japanese enterprises, and I want to learn how software is delivered to that kind of client. I'd like to understand how the Ahmedabad team works on that."
:::

Questions to ask the interviewer at Acty:

1. What does the Ahmedabad team build, and what technologies do freshers work on?
2. What does a typical first six months look like for a fresher?
3. How does the company support learning, such as code reviews or training?
4. What is the next step in the hiring process after this round?

## Company notes: Raapyd

Raapyd is the second of the two interviews.

| Item | Note | Status |
|---|---|---|
| Ahmedabad office | 201 Shivam Complex, Science City Road, Sola, Ahmedabad 380060 | Raapyd's website and a directory listing |
| Products listed on the website | Vendor management, dealer management, field service management, digital retail, real estate management, subscription and billing, asset management, sales force automation | Raapyd's website |
| How it describes itself | Website: AI-driven digital transformation platform. LinkedIn: IT services and consulting, with SAP partnership mentioned. | Descriptions differ. Read the website on the day. |
| Fresher requirements | Java and OOP, basic Spring Boot and REST, MySQL or MongoDB, problem solving | Your notes. Verify the original posting. |
| Not the same company | "Raapid" in some public reports | Different entity |

:::warning
Do not say Raapyd is an "SAP company" or a "SaaS company" as fact. Say what its website says, and ask the interviewer how the Ahmedabad team works.
:::

Questions to ask the interviewer at Raapyd:

1. Which of the products does the Ahmedabad team work on most?
2. What is the main technology stack behind those products, and which parts are Java and Spring Boot?
3. How is the team organised: are freshers paired with senior engineers, and how are tasks assigned?
4. What does a fresher learn in the first three months?

:::say
"I've read that Raapyd's products include subscription billing and asset management. I've been learning Java and Spring Boot to contribute to that kind of product, and I'd like to know which part of the stack the Ahmedabad team uses most."
:::

## Mock interview bank and timed mock

Use these questions for timed practice. Say each answer aloud before you read it. Two minutes each is the target.

The bank covers the topics from Parts 2 to 6, with a few behavioural questions. Answers are short, so you can check your own answer against the key points.

### Java and OOP

Q: What is the difference between JDK, JRE and JVM?
A: The JVM runs bytecode. The JRE adds the standard libraries. The JDK adds development tools such as `javac`.

Q: Is Java compiled or interpreted?
A: Both. `javac` compiles to bytecode, and the JVM interprets it and compiles hot code to machine code at run time.

Q: Why are strings immutable?
A: Safety, sharing and hashing. Changes create new objects, so `StringBuilder` is used for loops.

Q: What is the difference between `==` and `equals()`?
A: `==` compares references for objects and values for primitives. `equals()` compares content if overridden.

Q: What is overloading?
A: Same name, different parameter list, chosen at compile time.

Q: What is overriding?
A: A subclass redefines a method with the same signature, chosen at run time by the object's type.

Q: Can you override a static method?
A: No. A matching static method in a subclass hides the parent method.

Q: Abstract class or interface?
A: Abstract class for shared state and partial implementation; interface for a contract that many classes can implement.

Q: Why must `hashCode` be overridden with `equals`?
A: Hash collections find the bucket with `hashCode`. Equal objects must share a hash code, or the collection stores duplicates.

Q: What is the difference between `ArrayList` and `LinkedList`?
A: `ArrayList` gives fast index access. `LinkedList` gives cheap insertion and deletion at a known node.

Q: Why does `HashMap` give O(1) average lookups?
A: Keys are hashed to buckets, so each lookup checks a short bucket. Long buckets become trees since Java 8.

Q: What is `ConcurrentModificationException`?
A: An exception thrown when a collection changes during iteration. Use `Iterator.remove()` or `removeIf`.

Q: Checked versus unchecked exception?
A: Checked exceptions must be caught or declared and are enforced by the compiler. Unchecked exceptions extend `RuntimeException`.

Q: Does `finally` always run?
A: Almost always. It does not run if the JVM exits or the thread is killed.

Q: What is a race condition?
A: Two threads access shared data at the same time, so the result depends on timing. Use `synchronized` or an atomic type.

Q: What is a lambda?
A: A short implementation of a single-method interface, such as `n -> n * n`.

### SQL and DBMS

Q: What is the difference between `WHERE` and `HAVING`?
A: `WHERE` filters rows before grouping. `HAVING` filters groups after aggregation.

Q: Why does `WHERE dept_id = NULL` return nothing?
A: Comparisons with `NULL` are unknown. Use `IS NULL`.

Q: What does `COUNT(*)` count that `COUNT(column)` does not?
A: All rows, including those where the column is `NULL`.

Q: Why can `NOT IN` return no rows?
A: If the list contains `NULL`, the comparison becomes unknown for every row that is not in the list.

Q: What is the difference between `INNER JOIN` and `LEFT JOIN`?
A: `INNER JOIN` keeps only matching rows. `LEFT JOIN` keeps every row from the left table.

Q: What happens when a condition moves from `ON` to `WHERE` in a left join?
A: `ON` keeps unmatched left rows with `NULL` on the right. `WHERE` removes them if the condition is not true.

Q: What is a self join used for?
A: Comparing rows within the same table, such as an employee and their manager.

Q: What is the difference between `RANK` and `DENSE_RANK`?
A: `RANK` skips numbers after ties; `DENSE_RANK` does not.

Q: How do you find the top row per group?
A: Partition by the group column, order within it, number with `ROW_NUMBER`, and keep row 1.

Q: What are the normal forms?
A: 1NF for atomic values, 2NF for no partial dependency on a composite key, and 3NF for no transitive dependency.

Q: What does ACID mean?
A: Atomicity, consistency, isolation and durability of transactions.

Q: What does an index do?
A: It speeds up lookups by a column, at the cost of writes and storage.

Q: What is the difference between `DELETE`, `TRUNCATE` and `DROP`?
A: `DELETE` removes chosen rows, `TRUNCATE` removes all rows, and `DROP` removes the table.

### React

Q: What is the difference between props and state?
A: Props come from the parent and are read-only. State is owned by the component and changes through its setter.

Q: Why use `setCount(count + 1)` instead of changing `count`?
A: The setter tells React to re-render. Changing the variable directly does not.

Q: When does `useEffect` run?
A: After render. With `[]` it runs once; with a list, it runs when those values change.

Q: Why do list items need keys?
A: React matches items between renders using keys. Stable keys avoid bugs when items move.

Q: What does `{items.length && <p />}` show when the array is empty?
A: The number `0`, because `0` is falsy but React renders numbers.

Q: What is lifting state up?
A: Moving shared state to the nearest common parent, and passing it down as props.

### REST and Spring Boot

Q: What is the difference between PUT and PATCH?
A: `PUT` replaces the whole resource. `PATCH` updates only the fields sent.

Q: What does idempotent mean?
A: Repeating the request leaves the same final state. GET, PUT and DELETE are idempotent by design.

Q: 401 or 403?
A: 401 means not authenticated. 403 means authenticated but not allowed.

Q: When do you return 201?
A: When a POST creates a new resource. Include its location.

Q: What does `@RestController` do?
A: Marks a class whose methods return data that is written as JSON, not view names.

Q: What is dependency injection?
A: The framework supplies dependencies, usually through the constructor, so the class does not create them.

Q: What is the role of a `@Service` class?
A: It holds business rules, between the controller and the repository.

Q: What does `JpaRepository` provide?
A: Standard CRUD methods, and query methods generated from the method name.

### ASP.NET Core and C#

Q: What order should authentication and authorisation middleware follow?
A: `UseAuthentication` before `UseAuthorization`, both before `MapControllers`.

Q: What is the difference between transient, scoped and singleton services?
A: One new instance each time, one per request, and one for the whole application.

Q: Why must a singleton not depend on a scoped service?
A: The singleton would keep one scoped instance alive for the whole application.

Q: Is a JWT encrypted?
A: No. It is signed, so anyone can read its claims. Do not place secrets in it.

Q: What does `await` do?
A: It waits for the operation to finish without blocking the thread, so the thread can serve other work.

### Behavioural and HR

Q: Tell me about yourself.
A: Two minutes: education, one or two projects with a result, your skills, and why this role. Practise it aloud until it fits.

Q: Why do you want to work here?
A: Name one product or area of the company you read about, and link it to something you want to learn.

Q: What is your biggest weakness?
A: A real weakness with a plan. For example: "I used to start coding before I had a plan. I now write the example and the approach first."

Q: Describe a time you solved a hard bug.
A: Use the STAR pattern: situation, task, action, result. Choose a real bug from your project.

Q: Are you comfortable working in Ahmedabad?
A: Answer honestly. If you are willing to relocate or travel, say so clearly.

Q: Do you have any questions for us?
A: Yes. Use one of the questions prepared for this company.

### Timed mock script

Use this script for a 30-minute mock with a friend, or in front of a mirror. Set a timer for each block.

| Minutes | Block | What to do |
|---|---|---|
| 0 to 2 | Introduction | Say your two-minute "tell me about yourself", without notes |
| 2 to 5 | Resume | Pick one project and give the 60-second pitch, then answer two follow-up questions |
| 5 to 15 | Coding | Solve one problem from Part 2 using the five steps, aloud, on paper |
| 15 to 22 | OOP and Java | Answer five random questions from the bank above |
| 22 to 27 | SQL | Write one query with a join and `GROUP BY`, then explain the `HAVING` clause |
| 27 to 30 | Questions | Ask two questions from your company list |

:::tip
Record the mock on your phone, then listen back. Note every filler word and every answer that ran over two minutes.
:::

## Final checklist and self-test

### Before you go to bed

- [ ] Documents are in one folder: resume (printed and PDF), marksheets, ID card, certificates, and the offer or call letter if any.
- [ ] Laptop charged, and any code you may need is open in a clean editor.
- [ ] Your three most important project pitches are written on one page.
- [ ] You have checked every live link on your resume in a private window.
- [ ] Alarm set with time to travel and arrive early.

### On the day

- [ ] Arrive 15 minutes early and bring two printed resumes.
- [ ] Turn off notifications on your phone.
- [ ] Read the company website once more, and note two product names.
- [ ] Take a few seconds to breathe before each answer. Asking for a moment to think is acceptable.
- [ ] For coding, talk through your steps before you type.
- [ ] Say "I don't know, but here is how I would find out" rather than guessing.

### Aptitude

This guide does not cover aptitude. Acty's reported rounds include an aptitude test. Use a separate practice set for the quantitative, logical and verbal sections, and time yourself.

:::key
- Prepare the company's specific questions, not just general ones.
- Know your resume better than the interviewer does.
- Practise out loud. Silent reading does not build speaking speed.
- Be honest about what you did not build. That answer is worth more than an inflated one.
:::

### Self-test

- [ ] I can state the reported interview rounds for each company and say which are unconfirmed.
- [ ] I can ask at least three questions for each company.
- [ ] I finished one full timed mock without notes.
- [ ] I can answer ten random questions from the bank in under two minutes each.
- [ ] My checklist is complete for the night before and the day of.
