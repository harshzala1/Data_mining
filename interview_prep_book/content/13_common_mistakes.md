# Chapter 13: Common Interview Mistakes and Final Checklist

Most fresher candidates are rejected for avoidable reasons, not because they lack knowledge. Interviewers repeatedly report the same patterns: vague answers, memorised definitions that fall apart under one follow-up, and weak handling of problems they have not seen before. This chapter lists the mistakes by category, shows how to correct each one, and ends with a checklist for the day before and the day of the interview.

## 13.1 Technical mistakes

| Mistake | Why it hurts | What to do instead |
|---|---|---|
| Confusing `==` and `equals()` | Shows weak understanding of references | Explain both with one example each |
| Saying "Java is pass-by-reference" | A common, precise-sounding error | "Java is always pass-by-value; for objects, the value is the reference" |
| Using `HashMap` keys without `hashCode` | Causes silent lookup failures | Always override `equals` and `hashCode` together |
| Modifying a list inside a for-each loop | Throws `ConcurrentModificationException` | Use `Iterator.remove()` or `removeIf` |
| Calling `run()` and calling it multithreading | Shows the thread was never started | Use `start()`, or an executor for real work |
| Assuming `volatile` makes `count++` safe | A classic race condition | Use `AtomicInteger` or `synchronized` |
| Writing `WHERE col = NULL` | Returns no rows; the logic is silently wrong | Use `IS NULL` |
| Concatenating user input into SQL | Opens the application to SQL injection | Use parameterised queries |
| Mutating React state (`push`, direct assignment) | The UI does not update reliably | Create new arrays and objects |
| Using array index as the React key for dynamic lists | State attaches to the wrong item | Use a stable ID from the data |
| Missing dependencies in `useEffect` | Stale values or infinite loops | Fix what the lint rule reports; use a cleanup where needed |
| Returning `200 OK` for errors | Breaks clients, monitoring and retries | Use the correct status code and a consistent error body |

## 13.2 Communication mistakes

- **Answering a different question.** Restate the question in your own words in five seconds before answering. "So you want to know how a HashMap resolves collisions?" gives you time to think and confirms the target.
- **Silence while thinking.** Interviewers cannot score reasoning they cannot hear. Say "I am considering two options; the first is a HashMap because lookups must be fast."
- **Bluffing.** If you do not know something, say so, then explain what you do know and how you would find out. Bluffing is detected quickly by a good follow-up question.
- **Over-long answers.** A good fresher answer is 20 to 40 seconds, followed by "Would you like me to go deeper?" This invites the interviewer to guide you.
- **Speaking badly about previous teachers, colleges or employers.** Keep feedback about past experiences professional and specific.

## 13.3 Coding round mistakes

- **Starting to type immediately.** Spend two minutes on examples and edge cases first: empty input, one element, duplicates, negative numbers, very large values.
- **Ignoring complexity.** State the time and space complexity of your solution even if the interviewer does not ask. Offer a better approach if you know one.
- **Using language features you cannot explain.** Do not use `Stream` or a generic trick in a solution you cannot walk through line by line.
- **Forgetting to test.** Trace your code with the given example and one edge case. Say the trace out loud; it often reveals an off-by-one error.
- **Stopping at the first working answer.** Interviewers often ask, "Can you do it in one pass?" or "What if the data does not fit in memory?" Think about follow-ups before the interview.

## 13.4 Resume and project mistakes

- Listing technologies you have only read about.
- Describing a project as "I built a full application" without saying what you personally did. Use specific verbs: "I designed the REST endpoints for...", "I wrote the SQL queries that...".
- Not knowing the numbers in your project: how many users, how many endpoints, how long the build took. Interviewers ask, and a vague answer lowers confidence.
- Hiding weak projects. If a project is a tutorial clone, be honest and explain what you changed or learned.

## 13.5 Behavioural and HR round mistakes

- Saying "I do not have weaknesses." Give a real weakness and the steps you are taking to improve it.
- Giving a salary expectation without researching the range for the role, city and company.
- Asking no questions at the end. Prepare two or three questions about the team's tech stack, onboarding and how success is measured in the first six months.
- Unclear answers about relocation, notice period or joining date. Know these facts before the interview.

> **Real-World Example:** Two candidates applied for the same backend role. Both answered the HashMap question correctly. Candidate A stopped there. Candidate B then said, "A HashMap in Java 8 converts long bucket chains into trees, so the worst case is O(log n) rather than O(n). In a real system I would worry more about a poor `hashCode` that puts most keys in one bucket." The interviewer later wrote that Candidate B "understood the implementation, not just the API". The difference was one extra sentence of depth, prepared in advance.

> **Common Mistake:** Preparing only by reading. Interviewers test recall under pressure. Practise speaking answers aloud, writing code on paper and explaining your reasoning to a friend or in front of a mirror.

## 13.6 The night-before checklist

- [ ] Re-read your own answers to the questions in Chapters 2 to 10, and say the answers aloud.
- [ ] Re-solve three coding problems from Chapter 12 without looking at the solutions.
- [ ] Trace two tricky output questions from Chapter 11 and explain why.
- [ ] Review the mistakes in Section 13.1; for each, write one sentence about how you avoid it.
- [ ] Prepare a 60-second introduction and a 2-minute walkthrough of your best project.
- [ ] Prepare two questions to ask the interviewers.
- [ ] Check the interview time zone, the meeting link or venue, and your internet connection.
- [ ] Keep your resume, certificates and project links ready in one folder.
- [ ] Sleep well. A rested mind solves problems faster than a tired one.

## 13.7 The interview-day checklist

- [ ] Arrive or log in five minutes early with a pen, paper and a glass of water.
- [ ] Greet the interviewer, introduce yourself briefly, and confirm the format of the round.
- [ ] For each question: restate it, give a short answer, then offer depth ("Shall I explain with an example?").
- [ ] For each coding problem: examples, approach, code, trace, complexity.
- [ ] When you are stuck, say what you know, try a small case, and ask a clarifying question.
- [ ] Thank the interviewer and ask your prepared questions.
- [ ] Within 24 hours, send a short thank-you message to the recruiter or interviewer.

> **Key Takeaways**
> - Most rejections come from communication and reasoning gaps, not missing facts.
> - Every concept you list should be explainable with one example and one follow-up.
> - Edge cases, complexity and tracing your code are the easiest ways to stand out in coding rounds.
> - Practise out loud; reading alone does not build interview confidence.
