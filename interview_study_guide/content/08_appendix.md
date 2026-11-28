# Part 8: Appendix

This appendix lists the sources used for the company facts, what was checked by running code, and what was not checked. Read it before you rely on any single claim.

## Sources and verification

### Sources

| Used for | Source | What it says |
|---|---|---|
| Heroku free tier | Heroku Dev Center changelog, "Free Heroku Dynos, Heroku Postgres and Heroku Data for Redis are no longer available" (devcenter.heroku.com/changelog-items/2502) | Free dynos and free hobby databases ended on 28 November 2022 |
| Raapyd address and products | Raapyd locations page (raapyd.com/locations) | Ahmedabad office at 201 Shivam Complex, Science City Road, Sola; list of products |
| Raapyd description | Raapyd LinkedIn page (in.linkedin.com/company/raapyd) | Lists IT services and consulting and mentions an SAP partnership. This conflicts with the company's own site, so the guide does not state the description as fact. |
| Acty group and offices | Acty System India LinkedIn page (in.linkedin.com/company/actysystemindia) | Part of the Japan-headquartered Acty Group; offices in Mumbai, Ahmedabad (Prahladnagar), Pune and Bengaluru |
| Raapyd Ahmedabad listing | Directory listing for Raapyd in Sola | Confirms the same Science City Road address |
| Heart Disease dataset details | Public GitHub analyses of the Kaggle "Cardiovascular Disease" dataset (for example github.com/el-sayedsamir/cardiovascular-disease-svm) and the HyCARD-Net paper (arxiv.org/html/2601.17767) | Describe about 70,000 records, 11 features and a binary target, with age in days and some impossible blood pressure, height and weight values. These are secondary descriptions. Check the Kaggle page yourself. |
| Resume | Your uploaded file "Harsh Zala Resume.pdf", copied to `source/Harsh_Zala_Resume.pdf` | Source for every resume line in Parts 6 and chapter 22 |

:::warning
Company descriptions come from public pages and may change. Read each company's website on the day of the interview before you describe it.
:::

### What was checked by running code

Each check below ran during preparation. The scripts are in the `verify/` folder of this project.

| Area | Method | Result |
|---|---|---|
| SQL, chapters 11 to 13 | `verify/sql_guide_check.py` runs every query against SQLite, using the sample data in Part 4, and asserts the printed results | All 13 assertions passed after corrections to the expected values |
| SQL practice answers, chapter 12 | The five practice-set queries were run on the same data | Results match the answers printed in Part 4 |
| Java, Parts 2 and 3 | Planned: `verify/java_parse_check.py` parses each Java block with the javalang parser | Syntax check only, see limitations |
| Java outputs | Each printed output was traced by hand, and the algorithms were checked against Python equivalents | Limited. Java was not compiled or run. |
| React JSX examples | Planned: compile each JSX block and render the components on the server | See the status note below |

:::warning
Java was not compiled or run, because no JDK was available in the preparation environment. Treat every Java output as hand-traced, and check it in your IDE before you rely on it. The same applies to the Spring Boot code, which was reviewed by reading only.
:::

### What was not checked

- **Spring Boot code** (Part 5) was not compiled or run. It has no Spring project behind it. Check the imports and versions against the project you will discuss.
- **ASP.NET Core and C#** (Part 5) were reviewed against the documentation shape, not run. No .NET SDK was available.
- **Aptitude** is not covered by this guide. Acty's reported rounds include aptitude.
- **Business Analyst and QA** preparation is excluded, as the roadmap specified.
- **Your projects** were not checked against your code. The guide shows how to check each claim, but it cannot tell you what your code does.

### Corrections made to the pasted notes

- The Heroku free-tier claim is confirmed as ended, so any resume line that implies free Heroku hosting needs changing.
- The master notes say Python is interpreted. Python source is compiled to bytecode before the interpreter runs it, so the guide avoids that claim.
- The master notes advise storing JWTs in `localStorage`. Part 5 explains the trade-off between `localStorage` and an HttpOnly cookie instead, because the first is exposed to scripts on the page.
- Public "Raapid" reports are a different company and are not used for Raapyd.

### How this guide was built

The guide is generated from the markdown files in `content/` by `tools/build_guide.py`. Chapter numbers, the contents page and the question and problem counts on the cover are all computed from those files, so they stay consistent when you edit the text. Rebuild the PDF after each change.

:::key
- Company facts from public pages are listed with their source.
- Figures from your notes are marked as unconfirmed until you check them.
- SQL was executed. Java and .NET were not compiled. The ASP.NET demos in Chapter 29 were not compiled, because the sandbox has no .NET SDK.
- Your resume must match what you can show and explain.
:::

## ASP.NET Core CRUD: read the MVC and Web API demos

Create, read, update and delete (CRUD) is the first thing most ASP.NET interviews test. Below are two versions of the same Student CRUD: one for MVC (HTML pages with forms) and one for the Web API (JSON). Read each line, then explain the HTTP verb, the status code and the trap for each action.

### 29.1 Before you read

Both demos define `public class Student`. Put them in separate projects, or rename one class. Two classes with the same name in one project will not compile.

Both demos keep students in a `static List<Student>`. The data lasts only while the app runs. A restart clears it.

The MVC demo also needs three Razor views (`Index.cshtml`, `Create.cshtml` and `Edit.cshtml`). They are not included here. The `Index` view receives a `List<Student>`.

### 29.2 MVC CRUD: HTML pages and forms

The complete file is attached as **Attachment A** at the end of this guide. Read it alongside the table below.

| Action | HTTP | Returns | What the user sees |
|---|---|---|---|
| `Index` | GET | View with the list | Table of students |
| `Create` (form) | GET | View with an empty form | Form to add a student |
| `Create` (save) | POST | Redirect to `Index` | Back on the list |
| `Edit` (form) | GET | View with one student, or 404 | Form filled with the current name |
| `Edit` (save) | POST | Redirect to `Index`, or 404 | Back on the list |
| `Delete` | POST | Redirect to `Index`, or 404 | Back on the list without the student |

Q: Why does the save action redirect instead of returning the view?
A: This is the Post-Redirect-Get pattern. After a successful POST, the browser is sent to a GET page. If the user refreshes, the browser reloads the list and does not submit the form again.

Q: Why does Delete use POST in the MVC version?
A: HTML forms can send only GET and POST. Changing data with GET is unsafe, because links, browser prefetching and crawlers can trigger it. A real Delete should use POST, and the form should include an anti-forgery token.

Q: Why does the Create and Edit pair have two methods with the same name?
A: C# allows overloads when the parameter lists differ. `Create()` has no parameters and shows the form. `Create(Student)` saves the data. The `[HttpGet]` and `[HttpPost]` attributes tell the router which one to call.

:::trap
The MVC save actions have no `[ValidateAntiForgeryToken]` attribute. Without it, another site can make the browser submit a form to your app (cross-site request forgery). Add the attribute to every POST action that changes data, and add `@Html.AntiForgeryToken()` to each form.
:::

:::trap
`Edit(int id, Student student)` updates only `Name`, and it uses the `id` from the route. The `Id` field posted in the form is ignored. Say this out loud if asked, because it is a deliberate choice, not an accident.
:::

### 29.3 Web API CRUD: JSON over HTTP

The complete file is attached as **Attachment B** at the end of this guide. Read it alongside the table below.

| Action | Route | Success | Failure | Body |
|---|---|---|---|---|
| Read | `GET /api/StudentApi` | 200 OK | none | JSON array of students |
| Create | `POST /api/StudentApi` | 200 OK | 400 if the JSON is invalid | Student as JSON, with the `Id` the client sent |
| Update | `PUT /api/StudentApi/{id}` | 200 OK | 404 Not Found | Updated student |
| Delete | `DELETE /api/StudentApi/{id}` | 200 OK | 404 Not Found | Empty |

Q: What is the route for this controller?
A: `[Route("api/[controller]")]` replaces `[controller]` with the class name without the word "Controller". The class is `StudentApiController`, so the route is `api/StudentApi`, not `api/Student`. Check the route in Swagger or Postman before the interview.

Q: How does `Create` get the student from the request?
A: `[ApiController]` binds the method parameter from the JSON body. The client sends `{"id": 1, "name": "Asha"}`, and ASP.NET Core creates the `Student` object.

Q: Who sets the `Id` when a student is created?
A: The client does, in this demo. The server stores whatever `Id` arrives. Two POST requests with the same `Id` both succeed, and `FirstOrDefault` then finds only the first. A real API generates the `Id` (for example, a database identity column) and returns `201 Created` with a `Location` header.

Q: Which status code should Delete return?
A: `204 No Content` is the usual choice, because the request succeeded and there is nothing to send back. `Ok()` also works, but it sends `200` with no body. Say which one you chose and why.

Q: What does `Update` change, and why is that a problem?
A: It changes only `Name`. `PUT` normally replaces the whole resource, so a client that omits a field would expect it to be cleared. Either copy every field, or use `PATCH` for partial updates and say so.

### 29.4 Traps that apply to both demos

:::trap
**Shared mutable state.** The `static` list is shared by every request. ASP.NET Core handles requests on several threads, so two requests can change the list at the same time and corrupt it. In a real app, move the data into a service class and then into a database with EF Core. Register the service with dependency injection.
:::

:::trap
**No validation.** `Name` defaults to `""`, but a client can send `"name": null`, and that value is stored. Add `[Required]` to the property. With `[ApiController]`, a failed check returns `400 Bad Request` automatically. In MVC, check `ModelState.IsValid` before saving.
:::

:::trap
**Duplicate class names.** Both demos define `Student`. Their files cannot be in one project as written. Say how you would organise the project if the interviewer asks.
:::

:::trap
**Data is lost on restart.** A static list is not a database. If the interviewer asks where the data is stored, say "in memory, for the lifetime of the process", then say what you would use instead.
:::

:::warning
These demos were checked by reading them, not by compiling them, because the sandbox has no .NET SDK. Before you rely on them, create the projects and run them. Check that the routes, status codes and views match what you say in the interview.
:::

### 29.5 Real-world example

A college office runs two screens over the same student records. The staff use an MVC page to add and correct students. A mobile app uses the Web API to show the same list. If both controllers keep their own static list, a student added on the web page never reaches the app. The first refactor is to move the list into one service that both controllers call, then to replace the service with a database.

### 29.6 Self-check

- [ ] I can name the HTTP verb and the route for each CRUD action in the Web API demo.
- [ ] I can explain why the MVC Delete uses POST and why the save actions redirect.
- [ ] I can say which status codes Create, Update and Delete should return, and why the demo differs.
- [ ] I can explain what goes wrong when two users change the static list at the same time.
- [ ] I can say how I would replace the static list with EF Core and dependency injection.


## Attachments: complete CRUD code

These are the two files you asked to attach. Each one is complete. Create a separate project for each file, because both define a `Student` class.

### Attachment A: MVC CRUD (`StudentController.cs`)

Saved as `code/StudentController.cs` in this project.

```csharp
using Microsoft.AspNetCore.Mvc;
using System.Collections.Generic;
using System.Linq;

public class StudentController : Controller
{
    static List<Student> students = new List<Student>();

    // READ
    public IActionResult Index()
    {
        return View(students);
    }

    // CREATE: Show form
    [HttpGet]
    public IActionResult Create()
    {
        return View();
    }

    // CREATE: Save data
    [HttpPost]
    public IActionResult Create(Student student)
    {
        students.Add(student);
        return RedirectToAction("Index");
    }

    // UPDATE: Show form
    [HttpGet]
    public IActionResult Edit(int id)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        return View(s);
    }

    // UPDATE: Save data
    [HttpPost]
    public IActionResult Edit(int id, Student student)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        s.Name = student.Name;
        return RedirectToAction("Index");
    }

    // DELETE
    [HttpPost]
    public IActionResult Delete(int id)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        students.Remove(s);
        return RedirectToAction("Index");
    }
}

public class Student
{
    public int Id { get; set; }
    public string Name { get; set; } = "";
}
```

### Attachment B: Web API CRUD (`StudentApiController.cs`)

Saved as `code/StudentApiController.cs` in this project.

```csharp
using Microsoft.AspNetCore.Mvc;
using System.Collections.Generic;
using System.Linq;

[ApiController]
[Route("api/[controller]")]
public class StudentApiController : ControllerBase
{
    static List<Student> students = new List<Student>();

    // READ
    [HttpGet]
    public IActionResult Get()
    {
        return Ok(students);
    }

    // CREATE
    [HttpPost]
    public IActionResult Create(Student student)
    {
        students.Add(student);
        return Ok(student);
    }

    // UPDATE
    [HttpPut("{id}")]
    public IActionResult Update(int id, Student student)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        s.Name = student.Name;

        return Ok(s);
    }

    // DELETE
    [HttpDelete("{id}")]
    public IActionResult Delete(int id)
    {
        var s = students.FirstOrDefault(x => x.Id == id);

        if (s == null)
            return NotFound();

        students.Remove(s);

        return Ok();
    }
}

public class Student
{
    public int Id { get; set; }
    public string Name { get; set; } = "";
}
```
