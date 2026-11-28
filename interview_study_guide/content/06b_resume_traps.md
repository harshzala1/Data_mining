## Resume traps and tough questions

Interviewers do not read your resume to confirm it. They read it to find the line you cannot explain. This chapter takes each line of your resume, lists the questions an interviewer is likely to ask about it, names the trap in each question, and gives an answer you can adapt. Only use an answer where it matches your own work. Where a fact is unclear, the answer says what to check.

:::say
The rule for every answer: say what you did, how you know it works, and where your limit is. A limit you name is a strength. A claim you cannot explain is the trap.
:::

### How interviewers pick questions from a resume

Interviewers usually pick the line with the most detail, then ask "how", "why", "what if" and "what would break". The table lists the trap types you will meet most often.

| Trap type | How it sounds | What to do |
|---|---|---|
| Depth probe | "How did you implement that?" | Describe the steps in order, then name one decision and why |
| Number probe | "What was the accuracy? On which data?" | Give the number and say which data it came from |
| Scope probe | "Which part did you write?" | Name your part precisely |
| Definition probe | "What does 'intelligent' or 'optimized' mean here?" | Replace the adjective with the concrete step |
| Failure probe | "What would break if the input was empty?" | Name one failure you handled, and one you did not |
| Currency probe | "Is it still live?" | Check it before the interview, and answer honestly |

:::trap
The most common trap is a vague adjective on your resume: optimised, intelligent, robust, enterprise, any document, deployed. Each one invites "define it". Decide what you would say before the interview, or remove the word.
:::

### Summary line: "Built and deployed 5 end-to-end projects"

Q: Name the five projects and tell me which ones are deployed.
A: List the five, then say for each whether it is deployed, runs locally, or only exists as code. Give a link only for a deployment you have opened yourself today.

:::trap
This is the first thing a strict interviewer checks. If only two are live, say "two are deployed and three run locally", not "five deployed".
:::

Q: What does "end-to-end" mean for your projects?
A: Say it covers the path from data or user input through the back end to the screen. Name the layers for one project, such as database, API and front end.

Q: What are "enterprise-style APIs"?
A: Say what the API actually has. For example: validated input, consistent error responses, role checks, and a Swagger page. List only what your code does. If it has none of these, say it is a basic REST API and describe what you would add.

:::trap
"Enterprise-style" is an adjective with no fixed meaning. Do not defend it. Replace it with the features you built.
:::

### Skills section

Q: You list C, Python, C# and JavaScript. Rate yourself on each.
A: Give an honest rating, for example "Python: used daily for the ML and Flask projects. C: learned in coursework, used in small programs." Use only the level you can demonstrate.

:::trap
"Proficient" is a strong word. If an interviewer asks you to write a loop in C and you hesitate, the rest of the interview becomes harder. Use the word only for languages you have used in a project.
:::

Q: Why does your resume list C, when your projects use C#, Python and JavaScript?
A: C is a programming language you learned for the fundamentals, such as pointers and memory. Say so, and do not claim you built anything in C.

Q: The skills list has no Java. Raapyd asks for Java and OOP. What will you say?
A: Be direct. "I have not used Java in a project. I know OOP from C# and Python: classes, inheritance, interfaces and polymorphism. I started learning Java and Spring Boot, and I can write a small REST API in Java." Only say the last line once you have done it.

:::verify
Before the Raapyd interview, write and run one small Java class with a class, an interface and an overridden method. Then you can say you wrote Java, not just that you read about it.
:::

Q: You list MongoDB. Where did you use it?
A: Name the project and the collection. If you only installed it or completed a tutorial, say that.

Q: You list Flutter and Dart. Is the Matrimony app your only Flutter work?
A: Say yes or no, and name the other work if any.

Q: What does "Classification, Regression, NLP" mean for you in practice?
A: Name one project for each. For example, classification for the Heart Disease predictor, and NLP for the MCQ Generator if you used text processing there. If you have no project for a term, do not claim it as experience.

:::study
For each term in the ML skills list, prepare one sentence that names the project and what you did. Terms without a project are your weak spots. Study them before the interview.
:::

Q: Explain StandardScaler. Why do you use it?
A: It transforms each feature to mean zero and standard deviation one, using (value minus mean) divided by standard deviation. Models that depend on distance or gradient steps, such as SVM and logistic regression, work better on scaled features.

Q: Where did you fit the scaler?
A: On the training data only, then applied to the test data. Fitting it on the full data leaks information from the test set into training.

:::trap
This is the most common data-leakage question for ML projects. If you fitted the scaler before the split, say so, and explain that you would fix it.
:::

Q: What does "Model Evaluation" mean in your project?
A: Name the split, the metric and the value. Say why accuracy alone can mislead, and what other metric you looked at, such as precision, recall or ROC-AUC.

### Core subjects: DSA, OS, DBMS, SE, OOP

Q: Your resume lists operating systems and DBMS as core subjects. Explain deadlock.
A: A deadlock needs four conditions at once: mutual exclusion, hold and wait, no preemption, and circular wait. Prevent it by breaking one condition, for example by acquiring locks in a fixed order.

Q: What is the difference between a process and a thread?
A: A process has its own memory space. Threads inside one process share its memory, so they are lighter to create but need synchronisation when they share data.

Q: What is 3NF?
A: A table is in third normal form when it is in 2NF and no non-key column depends on another non-key column. Example: if `customer_city` depends on `customer_id` rather than on the order, move it to a customers table.

Q: Name one data structure you used in a project, and its complexity.
A: Pick a real one, such as a dictionary or hash set, and state average lookup O(1) and worst case O(n). Say where you used it.

:::trap
Core subject questions are asked as quick checks. A short, correct answer is better than a long one that drifts.
:::

### Project 1: Heart Disease Risk Predictor

Your resume says you worked with "a dataset of 70,000+ patient health records", did "data preprocessing, feature engineering and model training", built a Flask REST API, and deployed it on Heroku.

Q: Which dataset did you use, and where did it come from?
A: Name the source and the exact file. Published descriptions of the widely used Kaggle "Cardiovascular Disease" dataset list about 70,000 records, 11 input features and a binary `cardio` target. If that is your dataset, say so and name the source. If it is another one, name that instead.

:::verify
Open the dataset page or your CSV file before the interview. Check the row count, the column names, and the target column. The interviewer may ask for a column by name.
:::

Q: The dataset has impossible values. How did you clean them?
A: Published analyses of this dataset report negative blood pressure values, systolic readings in the thousands, and implausible height and weight values. Say what you found in your data, which rules you used (for example, dropping rows where systolic is below diastolic), and how many rows you removed. Give the number from your own run.

:::trap
"I removed outliers" is a weak answer. Say which rule you used, why, and how many rows it removed.
:::

Q: What does "age" mean in this dataset?
A: In the common version of this dataset, age is recorded in days, not years. If your model used the raw value, say so. If you converted it, say you divided by 365.25 to get years.

Q: What is "feature engineering" in your project? Name two features you created.
A: Name the features and the reason for each. For example, BMI from height and weight, or a blood pressure category from systolic and diastolic readings. If you only used the original columns, do not claim feature engineering. Say "I used the original features after cleaning, and I'd like to add derived features like BMI next."

Q: How did you choose the model?
A: Name the models you compared, the validation score for each, and the one you chose and why. Logistic regression is a fair baseline. If you only trained one model, say that.

Q: What accuracy did you get, and on which split?
A: Give the number, say it came from the test split, and say whether you used cross-validation. Check the class counts in your own run, then say whether accuracy alone is a fair metric. Also say whether you checked precision and recall.

:::trap
Reporting training accuracy as the result is the most common error. Always say "test set".
:::

Q: The app is deployed on Heroku. Is it live now?
A: Check the link before the interview. Heroku's free tier ended on 28 November 2022, so an app that was free before may not run now. If it runs only on your machine, say so.

:::verify
If the link does not open, say: "I deployed it earlier; it is currently running locally, and here is the code." Never show a link that fails.
:::

Q: Why Flask, and how does the API work?
A: Flask is a small framework, which suits one prediction endpoint. Explain the route, the JSON input, the validation step, and the response. Say how the model is loaded: once at start-up, not on every request.

Q: What happens if the input is missing a field?
A: Describe the validation you wrote and the status code it returns, which should be 400 with a clear message. If you wrote no validation, say that, and name what you would add.

### Project 2: AI-Powered MCQ Generator

Your resume says the app "parses uploaded PDF and PPT study materials", uses "intelligent text chunking", and produces questions "from any document".

Q: Which libraries read the PDF and PPT files?
A: Name them, such as a PDF text extractor and a PowerPoint reader. Say that the app extracts text, so images and scanned pages need extra work.

Q: The resume says "any document". Can the app read a scanned PDF?
A: If you did not add OCR, the answer is no. Say: "It reads PDFs that contain selectable text. Scanned documents would need OCR, which I did not add."

:::trap
"Any document" is the most likely trap on this resume. If you tested only a few files, say which ones. Do not repeat "any".
:::

Q: What does "intelligent text chunking" mean in your code?
A: Describe the exact method: fixed number of characters, a number of sentences, or headings. If you split by a fixed size, say "fixed-size chunks with overlap", which is a real and standard method. Do not call it intelligent unless you can explain the rule.

Q: How do you generate the questions?
A: Name the method you used: a rule-based approach, an NLP library, or an external language model API. If you called an external API, be ready to say what you sent, the cost, and the privacy risk of uploading study material.

Q: How do you create the wrong options, the distractors?
A: Explain the method. Examples include taking answers from other questions on the same topic, or using words from the same passage. Be ready for the interviewer to ask whether a distractor could also be correct.

:::trap
Distractor generation is where generated quizzes go wrong, because a wrong option can be a correct answer in another context. Mention the check you did, or say you did not check it and would.
:::

Q: How did you check that the generated questions are good?
A: Describe the test you ran, such as reviewing 20 questions by hand and counting the usable ones. If you did no check, say so, and say how you would do it.

### Project 3: Gym Management System (ASP.NET Core Web API)

Your resume says you designed "a normalized multi-table SQL schema", wrote "complex queries with joins, GROUP BY and aggregations" for "revenue, retention and peak usage", built "JWT-authenticated REST APIs with role-based access control (Admin/Member)", and "optimized query performance for high-frequency data operations".

Q: Which normal form did your schema reach?
A: Name it, and show one table and the dependency you removed. If you did not check formally, say the tables were split so that each fact is stored once, and that you would check for 3NF in review.

Q: Write the query for revenue per month, with the table names you used.
A: Use `SUM` with a date function and `GROUP BY` the month. Check that the join is on the right key, and that you aggregate the amount column from the payments table, not a count of rows.

:::trap
Interviewers test join and aggregate logic with a simple question, then change one condition. Be ready to explain what changes if a member has no payments in a month.
:::

Q: How do you calculate "retention"?
A: Give the definition you used, for example the share of members in one month who renewed in the next. If you did not define it formally, say so. Do not defend a number whose definition you cannot state.

Q: What did "optimized query performance" mean in this project?
A: Give the query, the change, and the before and after time you measured. Common real changes are an index on the column used in the `WHERE` clause, or removing a query inside a loop. If you did not measure, say you improved the query by reducing joins, or you would measure it now.

:::verify
Before you use the words "query performance", open the query and run it with and without the change. Write down the time. If you have no measurement, remove the phrase.
:::

Q: How does the JWT login work in your project?
A: The user sends credentials to a login endpoint. The server checks them against a hashed password, signs a token with a secret key, and includes the user ID and role as claims. The client sends the token in the `Authorization: Bearer` header on later requests.

Q: Where is the signing key stored, and why does it matter?
A: It must not be in source code or in Git. Store it in configuration secrets or an environment variable. If the key leaks, anyone can sign tokens with any role.

Q: How do you stop a Member from calling an Admin endpoint?
A: Add `[Authorize(Roles = "Admin")]` on the endpoint, and make sure the API checks the role on the server. The browser hiding a button is not security.

Q: Can a Member edit another Member's record?
A: This is the insecure direct object reference trap. Check that the record belongs to the logged-in user on every request. Say that you check ownership, or that you would add the check.

:::trap
Authorisation is a separate question from authentication. Being logged in does not mean you may read or change any record.
:::

Q: A user logs out. Is the JWT still valid?
A: Yes, until it expires, because JWTs are not stored on the server. Mitigations are a short expiry, a refresh token that can be revoked, or a denylist of revoked token IDs. Say which one you used, or that you used the default expiry only.

Q: How are passwords stored?
A: Hashed, never in plain text. ASP.NET Core Identity uses PBKDF2 with a salt by default. If you wrote your own login, say which hashing function you used. If you stored plain text, say so and say you would fix it first.

Q: How do you protect the SQL queries from injection?
A: Use parameterised queries or EF Core. Never join user input into a SQL string.

Q: What does "high-frequency data operations" mean?
A: Give a real example, such as many reads of member status during check-in. If you cannot name one, drop the phrase.

### Project 4: Hospital Management System (.NET)

Your resume says you built "referential integrity, CRUD operations and secure authentication", and wrote "analytical queries to track appointment load per doctor and department utilisation".

Q: What is referential integrity, and where did you enforce it?
A: Every appointment refers to an existing doctor and patient. Name the foreign keys in your schema, and say what happens when a doctor with appointments is deleted: block the delete, or set a status. Choose the rule and say why.

:::trap
Ask yourself what your app does when a doctor with future appointments is removed. Interviewers often ask this.
:::

Q: Write the query for appointments per doctor, including doctors with no appointments.
A: Use a LEFT JOIN from doctors to appointments and COUNT a column from the appointments table, so a doctor with no appointments shows 0. This is the same pattern as the headcount example in Part 4.

:::trap
An INNER JOIN drops the doctors with no appointments. Count `appointment_id`, not `*`, from the right-hand table.
:::

Q: Two receptionists book the same doctor at the same time. What happens?
A: Without protection, both bookings can succeed. Prevent it with a unique constraint on the doctor and time slot, or a transaction that checks and inserts in one step. Name the one you used, or say you would add it.

Q: What does "secure authentication" mean in your project?
A: Passwords are hashed, the login endpoint has validation, and sessions or tokens expire. Name what you did. If the project only checks a username and password, say "basic authentication" and name what you would add next.

Q: Which roles does the system have?
A: List them. If there are only doctors and admins, say so.

### Project 5: Matrimony Mobile App (Flutter)

Your resume says you built "robust user profiles", "search and filter functionality", and "a recommendation system for personalised partner matches based on user preferences".

Q: How does your recommendation system work?
A: Describe the rule or algorithm. If it matches users to profiles by preference values, say so: "It filters and ranks profiles by how well they match stated preferences." That is content-based matching. Collaborative filtering uses the behaviour of other users, and you may not have built that.

:::trap
Calling a filter a "recommendation system" is the most likely trap here. If the logic is a set of filters and a sort order, say that. Interviewers respect a precise description more than an inflated term.
:::

Q: How is search implemented?
A: Name the query and the filters. Say whether the filtering runs in the database or on the device. Filtering on the device works for a few records, not thousands.

Q: Where is the data stored?
A: Name the back end or local storage. If it is local-only, say so, and say what you would need for multiple users.

Q: Did you test on Android and on iOS?
A: Name the platform you tested on. "Cross-platform" means Flutter can build for both, and it is not proof that you tested both.

Q: How do you handle personal data in a matrimony app?
A: Explain what you store, whether passwords are hashed, and what a user can delete. Interviewers ask this because the data is sensitive.

Q: What state management did you use?
A: Name it, for example `setState` or Provider, and say why you chose it for this app size.

### Certificate: Machine Learning Crash Course: Linear Regression (Google, 2025)

Q: What is gradient descent?
A: An iterative method that adjusts the model's weights in the direction that reduces the loss. The learning rate controls the size of each step. Too large a rate overshoots, too small a rate is slow.

Q: What loss function did the course use for linear regression?
A: Mean squared error: the average of the squared differences between predicted and actual values.

Q: What does R-squared tell you?
A: The share of the variation in the target that the model explains. It is not a measure of whether predictions are accurate in absolute terms, so pair it with an error measure.

:::trap
A certificate is a course, not a project. If asked "what did you build with it?", point to the project where you applied linear regression, or say you learned it and have not yet used it in a project.
:::

### Education, location and availability

Q: You are graduating in 2027. Are you available now?
A: Answer with the plan. For example, "I am in my third year and I am available for the role from [date], with the final exams in [month]." Use your own dates.

Q: You are from Rajkot. Can you work from Ahmedabad?
A: Be direct. Say whether you can relocate or commute. Acty and Raapyd both have Ahmedabad offices, which the interviewer knows.

Q: Any backlogs?
A: Answer truthfully. If you have none, say so. If you have one, say which subject, and when it is cleared.

Q: What is your strongest subject at Darshan University, with your CGPA of 7.80?
A: Name a subject where you scored well and link it to a project. Do not comment on the CGPA unless asked.

### Tell me about yourself, from this resume

A three-part answer, about 90 seconds:

1. "I am a B.Tech Computer Science student at Darshan University in Rajkot, graduating in 2027."
2. "I have built machine learning and web projects. The Heart Disease predictor uses a Flask API. The Gym Management System is an ASP.NET Core Web API with JWT and role-based access."
3. "I want to work on software development in a team. I am learning Java and Spring Boot for the roles that use them." Say the second sentence only if it is true when you say it.

:::say
End on a question about the work, not on your skills. For example: "What would a fresher be working on in the first three months?"
:::

:::key
- Every claim on your resume is a question. Prepare the risky lines first: "deployed 5 projects", "any document", "intelligent chunking", "optimized query performance", "recommendation system", "enterprise-style".
- Replace vague words with what you did and how you checked it.
- Know the dataset, its size, its impossible values and your cleaning rule.
- Know the difference between authentication and authorisation, and where your JWT key lives.
- Never claim a deployment, a metric or a measurement you cannot show today.
:::

## Self-test for resume traps

- [ ] I can list the live links and deployment status for all five projects.
- [ ] I can state the dataset, the record count and one impossible value I found.
- [ ] I can say where I fitted the scaler and why.
- [ ] I can explain JWT logout and the trade-off of a short expiry.
- [ ] I can say what my "recommendation system" does in one sentence, without the word "AI".
- [ ] I can answer the graduation-date and location questions with my own dates.
