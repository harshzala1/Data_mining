# Part 6: Resume and Project Defence

On campus, interviewers often spend more time on your resume than on the technical test. Every line you wrote is a question waiting for you. This part works through each line, shows what each claim needs you to be able to explain, and gives a safer wording where a claim is too strong.

:::verify
This part works from the uploaded PDF, "Harsh Zala Resume.pdf". Before the interview, read your own resume line by line against this chapter. Change any line you cannot defend.
:::

## Your resume, line by line

### Your resume at a glance

This summary follows the uploaded PDF, "Harsh Zala Resume.pdf". Check it against the PDF you bring to the interview.

| Section | What it says |
|---|---|
| Summary | B.Tech CSE student, graduating 2027. "Built and deployed 5 end-to-end projects spanning ML-based prediction systems, enterprise-style APIs, and mobile applications." |
| Education | Darshan University, B.Tech Computer Science Engineering, Rajkot, 2023 to 2027, CGPA 7.80 |
| Skills | Languages: Python, C, C#, JavaScript, Dart. Web: HTML, CSS, React, ASP.NET Core Web API, RESTful APIs. Tools: Flask, Flutter, Git, GitHub, Jupyter, Postman, Swagger. Database: MySQL, SQL Server, MongoDB. ML: scikit-learn, Pandas, NumPy, Matplotlib, classification, regression, NLP, data preprocessing, StandardScaler, model evaluation. Core: DSA, OS, DBMS, Software Engineering, OOP. |
| Projects | Heart Disease Risk Predictor, AI-Powered MCQ Generator, Gym Management System, Hospital Management System, Matrimony Mobile App |
| Certificate | Machine Learning Crash Course: Linear Regression, Google Developers (2025) |

:::study
Read your resume aloud, once, as if you were the interviewer. Stop at every line that makes you want to ask "what does that mean?" Those are the lines to rehearse. Chapter 22 lists the questions for each one.
:::

Q: What will the interviewer ask first?
A: Usually a question about your education or a project, followed by "tell me about yourself". They choose one line from your resume and ask you to go deeper. Expect them to ask about the line you are least confident about.

### Line-by-line review

The table covers the claims most likely to be probed. The risk rating shows how hard the line will be to defend as it is written. Chapter 22 gives the full questions and traps.

| Line on resume (exact or close to exact) | What you must be able to say | Risk | Safer wording, if the detail is not yours to defend |
|---|---|---|---|
| "Built and deployed 5 end-to-end projects" | Which five, and which are live today | High | "Built five projects; two are deployed, [names]; three run locally" |
| "A dataset of 70,000+ patient health records" | The dataset name, its source, and the row count after cleaning | High | "Trained on [dataset name], [N] rows after cleaning" |
| "Deployed the application on Heroku" | Whether the link works today, and where it runs | High | See the Heroku note below |
| "Feature engineering" (Heart Disease) | Which features you created, and why | High | "Prepared input features: [list], after cleaning" |
| "Intelligent text chunking" (MCQ Generator) | The chunking rule and its size | High | "Split extracted text into fixed-size chunks before generating questions" |
| "From any document" (MCQ Generator) | Which file types you tested | High | "Works with [PDF, PPT] files that contain selectable text" |
| "Optimized query performance" (Gym) | The query, the change, and the measured time | High | Remove it, or state the measured change |
| "JWT-authenticated REST APIs with role-based access control (Admin/Member)" | Where the token is issued, what it carries, how the server checks the role | High | "Token-based login with JWT and two roles, Admin and Member" |
| "Enterprise-style APIs" (Summary) | The features you built, such as validation and error handling | Medium | "REST APIs with [list the endpoints]" |
| "A recommendation system for personalized partner matches" (Matrimony) | How the matching rule works | High | "Ranks profiles by how well they match stated preferences" |
| "Robust user profiles" (Matrimony) | Which validation you wrote | Medium | "Profile form with [fields] and validation for [rules]" |
| "Designed a normalized multi-table SQL schema" (Gym) | Which normal form, and one example | Medium | "Split data into [tables] so each fact is stored once" |
| "Referential integrity" (Hospital) | Which foreign keys, and what a delete does | Medium | "Foreign keys link appointments to doctors and patients" |
| "Secure authentication" (Hospital) | What you hashed, and how sessions expire | Medium | "Login with [method]; passwords stored as [hashed or not]" |
| "ML Crash Course: Linear Regression" (Certificate) | Gradient descent, loss, R-squared | Low | Say what the course taught, and where you applied it |

:::trap
Vague words such as "optimized", "enterprise", "intelligent", "robust", "any" and "recommendation system" invite follow-up questions you may not be able to answer. Replace them with what you did and how you know it works.
:::

### About Heroku

Heroku ended its free dynos, free Heroku Postgres and free Redis on 28 November 2022, according to Heroku's own changelog. A project that you deployed on the free tier is no longer hosted there for free. If your predictor is deployed on Heroku now, you must have a paid plan. If it is not, do not claim that it is live. Say where it runs, or say that you deployed it and it now runs locally.

:::verify
Check the live link yourself, in a private browser window, before the interview. If it does not open, say that you deployed it earlier and can run it locally. Do not show a link that does not work.
:::

## Project defence, one project at a time

### The 60-second pitch

Every project needs a short pitch. The pattern has five parts: the problem, your role, the stack, one technical decision, and the result. Fill each blank with facts from your own project. Do not borrow facts from this guide.

:::say
"[Project name] solves [the problem] for [the users]. I built [the parts you built] using [the stack]. The main technical decision was [one decision and why]. The result was [a measurable outcome, or what the app does]. I can walk through [a specific part] if you'd like."
:::

Q: What if I did not build the whole project?
A: Say so, and say exactly which parts you built. Interviewers respect a clear boundary far more than a claim that cannot be checked.

Q: What if the project was a team project?
A: Say how many people worked on it, what each person owned, and what you did yourself. Then describe one feature that you designed or wrote.

:::interviewer
Interviewers often ask "what would you do differently?" Have one honest answer ready for each project. For example: "I would add automated tests, because I tested by hand" or "I would move the secret keys to environment variables, because they were in the code at first."
:::

Each project section has three parts: a pitch frame, questions you should be able to answer, and the things to verify in your own code before the interview.

### 1. Gym Management System (ASP.NET Core Web API)

Pitch frame: a Web API for managing gym members, [what else it manages], built with ASP.NET Core, with login using JWT and access by role.

Q: How does a user log in and get a token?
A: The client sends credentials to a login endpoint. The server checks them, creates a JWT with claims such as user ID and role, signs it, and returns it. The client sends it in the `Authorization: Bearer` header on later requests.

Q: How do you restrict an endpoint to one role?
A: Put `[Authorize(Roles = "Admin")]` on the controller or action. Authorization runs after authentication, so `UseAuthentication()` must come before `UseAuthorization()` in `Program.cs`.

Q: What happens when the token expires?
A: The API returns 401, and the client must log in again or use a refresh token if the project has one.

Q: Where does the client keep the token, and why?
A: Explain your choice, and name the trade-off described in Part 5.

:::verify
Before you describe role-based access control, open your project and find: the list of roles, the attribute that protects each endpoint, and where the roles are stored. If you cannot find all three, say that the feature is partial.
:::

### 2. Hospital Management System (.NET)

Pitch frame: a [describe the main features] application for [who uses it], built with [the .NET technologies you used].

Q: What does the data model look like?
A: Name the main tables or entities, their keys and the relationships between them. Draw them on paper before the interview.

Q: How did you connect the application to the database?
A: Name the data access approach you used, such as Entity Framework Core or ADO.NET, and say why.

:::verify
Your notes do not say what the Hospital Management System does in detail. Write its features in one sentence each, and check each one in your code. Do not describe features you have not built.
:::

### 3. Heart Disease Risk Predictor (Python, Flask, machine learning)

Pitch frame: a web app that takes patient measurements and returns a heart disease risk prediction, built with a Python machine learning model served through Flask.

Q: Which dataset did you use, and where did it come from?
A: Name the dataset, its source and the number of rows. If you do not know, say so and find out before the interview.

Q: Which algorithm did you train, and why?
A: Name the model. Explain the choice in one sentence, such as "I compared a few classifiers and chose the one with the best validation score."

Q: How did you measure the model?
A: Name the metric, such as accuracy, precision, recall or ROC-AUC, and the value you measured. Explain why accuracy alone can mislead when the classes are imbalanced.

Q: How is the model served?
A: The Flask route receives the input, transforms it the same way as in training, calls `predict`, and returns the result as JSON or an HTML page. The model is loaded once at start-up, not on every request.

Q: How is the app hosted?
A: See the Heroku note above. Say the URL, the platform, and whether it is live today.

:::trap
A common mistake is to report the accuracy on the training data. Say which data the reported number comes from, and whether you used a test split.
:::

:::verify
Check your notebook or code for: the train-test split, the metric you reported, and whether the scaler was fitted on the training data only. These three points are the ones interviewers test.
:::

### 4. AI MCQ Generator (PDF and PPT input)

Pitch frame: a tool that reads a PDF or PowerPoint file and produces multiple-choice questions from it, built with [the libraries and model you used].

Q: How does the app read a PDF or PPT file?
A: Name the library that extracts text from each format. Explain that text is pulled out, and that images or tables may need extra handling.

Q: How does it turn text into questions?
A: Describe the step that creates the questions, whether that is a rule-based method, a language model, or a template. Say which one you actually used.

Q: What happens with a long document?
A: Explain how the text is split into sections that fit the model's input size, and how the questions are kept relevant. Only describe chunking if you wrote the splitting code.

Q: What does the app do when the file is unsupported or the text is empty?
A: Describe the error message and the status code returned.

:::verify
"Intelligent chunking" and "any document" are the two most important claims to check. If your app splits text by fixed length, call it fixed-length chunking. If it works on tested file types only, list them.
:::

### 5. Matrimony Mobile App (Flutter)

Pitch frame: a [platform] mobile app built with Flutter and Dart, with [the screens and features you built].

Q: How is the app structured?
A: Name the main screens, the widget tree at a high level, and how state is managed (for example `setState`, Provider or another approach).

Q: Where does the data come from?
A: Name the backend or local storage you used. If the app stores data only on the device, say so.

Q: What would you improve?
A: Give one honest answer, such as adding input validation on the server, or writing tests for the screens.

:::verify
If you followed a tutorial or used a template for this app, say so. Then explain the parts you changed or added yourself.
:::

## Questions about your resume

Q: Why did you choose these projects?
A: Pick one reason for each: a real problem you had, a technology you wanted to learn, or a domain you find interesting. Avoid "the teacher told us to".

Q: Which project are you most proud of, and why?
A: Choose the one you can explain in the most depth. Describe the hardest problem you solved in it.

Q: Which skill on your resume are you weakest in?
A: Be honest, and show what you are doing about it. For example, "I list Spring Boot as something I am learning. I have built a small REST API with Spring Boot tutorials, and I am working through validation and tests."

Q: Your CGPA is 7.80. What is your strongest subject?
A: Name a subject you studied well, such as databases or OOP, and link it to a project you built.

:::key
- Every resume line is a question. Rehearse the ones with high risk first.
- Replace vague words with measured facts or a plain description of what you built.
- Check each live link and each feature in your own code before you describe it.
- Say clearly which parts you built and which you did not.
- Have one honest "what I would do differently" answer for each project.
:::

### Self-test

- [ ] I can read each line of my resume and say what it means in one sentence.
- [ ] I can give a 60-second pitch for each of the five projects, with my own facts.
- [ ] I have checked every live link and deployment claim.
- [ ] I can explain how the token flows in the Gym Management System.
- [ ] I can state the metric I reported for the Heart Disease model and what it measures.
- [ ] I have removed or rewritten every claim I cannot defend.
