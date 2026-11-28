# Part 5: React, REST and Backend Frameworks

Your resume lists React, ASP.NET Core, Flask and REST work. Raapyd's fresher post asks for basic Spring Boot and REST. This part covers React and REST in depth, a Spring Boot track for Raapyd, and an ASP.NET Core section that matches your projects.

:::verify
Confirm how each project in your resume uses React, ASP.NET Core and REST before you answer questions about them. The examples here show the standard way to do each thing. They do not describe your code.
:::

## React essentials

React builds user interfaces from components. A component is a function that returns JSX, which looks like HTML inside JavaScript.

Q: What is the difference between props and state?
A: Props are inputs passed from a parent component, and they are read-only inside the child. State is data owned by a component that can change over time. When state changes, React re-renders that component.

Q: What does `useState` return?
A: An array with two items: the current value, and a setter function. Calling the setter schedules a re-render with the new value. Do not change the value directly.

```jsx
import { useState } from "react";

export default function Counter() {
  const [count, setCount] = useState(0);
  return (
    <button onClick={() => setCount(count + 1)}>
      Clicked {count} times
    </button>
  );
}
```

Q: Why does this code use `setCount(count + 1)` and not `count++`?
A: `count++` changes the variable directly and does not tell React to re-render. The setter is the only way React learns about the change.

### useEffect and the dependency array

`useEffect` runs code after a render, for side effects such as fetching data, starting a timer or changing the document title. The dependency array controls when it runs.

| Dependency array | When the effect runs |
|---|---|
| Omitted | After every render |
| `[]` | Once, after the first render |
| `[count]` | After the first render, and again whenever `count` changes |

```jsx
import { useEffect, useState } from "react";

export default function Title() {
  const [count, setCount] = useState(0);
  useEffect(() => {
    document.title = `Count: ${count}`;
  }, [count]);
  return <button onClick={() => setCount(count + 1)}>Add</button>;
}
```

:::trap
The most common bug is forgetting a value that the effect uses. React's lint rule `react-hooks/exhaustive-deps` warns about it. Add the missing value to the array, or move the value inside the effect.
:::

Q: How do you clean up an effect?
A: Return a function from the effect. React calls it before the effect runs again, and when the component unmounts. Use it to clear timers or remove event listeners.

### Conditional rendering: the `0` trap

```jsx
function Cart({ items }) {
  return <div>{items.length && <p>You have {items.length} items</p>}</div>;
}
```

When `items` is an empty array, `items.length` is `0`. The expression `0 && <p>` evaluates to `0`, and React renders the number `0` on the screen. The fix is a boolean comparison: `items.length > 0 && ...`.

```output
Rendered text when items = []:
0
```

:::interviewer
"Why does `{0 && <p>...}` show a zero?" Answer: `&&` returns the first falsy operand. React renders numbers, so `0` appears. It does not render `false`, `null`, `undefined` or `true`, which is why those values show nothing.
:::

### Lists and keys

Each item in a list needs a stable `key`. React uses keys to match old and new elements when the list changes. Using the array index as the key works for static lists, but it causes bugs when items are inserted, removed or reordered.

```jsx
export default function StudentList({ students }) {
  return (
    <ul>
      {students.map((s) => (
        <li key={s.id}>{s.name}</li>
      ))}
    </ul>
  );
}
```

:::say
"I give each list item a stable key, such as a database ID, because React uses keys to match items between renders. I avoid array indexes when the list can change."
:::

### Controlled inputs and lifting state

A controlled input takes its value from state, and updates the state on every change. Two components that need the same data should share the state in their closest common parent, which is called lifting state up.

```jsx
import { useState } from "react";

export default function SearchBox() {
  const [query, setQuery] = useState("");
  return (
    <div>
      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Search students"
      />
      <p>You typed: {query}</p>
    </div>
  );
}
```

### useMemo, useCallback and Context

Q: When do you need `useMemo` or `useCallback`?
A: Only when a calculation is expensive or when a function is passed to a memoised child that re-renders too often. Most components do not need them. Measure before you add them.

Q: What is Context for?
A: Sharing a value, such as the logged-in user or the theme, across many levels of components without passing props through every level. Do not put fast-changing data in Context, because every consumer re-renders when it changes.

### Architecture of a React app

:::flow Typical data flow in a React app
Browser event (click, type) -> Event handler calls setState -> React re-renders the component
React updates the DOM -> Effects run if their dependencies changed -> Fetch data from the API
:::

:::verify
If you used a state library such as Redux or a data-fetching library, name it and explain what it stores. Do not name a library you did not use.
:::

:::key
- Props flow down and are read-only. State belongs to one component and changes through its setter.
- `useEffect` runs after render. The dependency array decides when.
- Avoid `count && ...` when `count` can be zero.
- Use stable keys for list items.
- Lift state to the nearest common parent when two components share data.
:::

## REST APIs

REST is an architectural style for web APIs. In practice, you design resources, use HTTP methods to act on them, and return status codes that describe the outcome.

Q: What makes an API RESTful?
A: It is organised around resources with stable URLs, such as `/api/students/42`. It uses HTTP methods for actions, returns meaningful status codes, and is stateless, so each request carries what the server needs to process it.

### HTTP methods

| Method | Purpose | Safe | Idempotent | Typical success status |
|---|---|---|---|---|
| GET | Read a resource | Yes | Yes | 200 OK |
| POST | Create a resource | No | No | 201 Created |
| PUT | Replace a whole resource | No | Yes | 200 OK or 204 No Content |
| PATCH | Update some fields | No | Not necessarily | 200 OK |
| DELETE | Remove a resource | No | Yes | 204 No Content |

Q: What does idempotent mean?
A: Sending the same request many times leaves the server in the same state as sending it once. Repeating a `PUT` gives the same result. Repeating a `POST` can create duplicates, so retry logic for POST needs care.

Q: PUT or PATCH?
A: `PUT` sends the complete resource, and missing fields are cleared or defaulted. `PATCH` sends only the fields to change.

### Status codes you must know

| Code | Name | When to use |
|---|---|---|
| 200 | OK | Successful read or update that returns a body |
| 201 | Created | A new resource was created; return its location |
| 204 | No Content | Success with no body, such as after DELETE |
| 400 | Bad Request | The request is malformed or fails validation |
| 401 | Unauthorized | The caller is not authenticated (missing or invalid token) |
| 403 | Forbidden | The caller is authenticated but not allowed to do this |
| 404 | Not Found | The resource does not exist |
| 409 | Conflict | The request clashes with current state, such as a duplicate email |
| 500 | Internal Server Error | An unhandled error on the server |

:::trap
Interviewers often confuse 401 and 403. Say it like this: 401 means "I do not know who you are", and 403 means "I know who you are, and you cannot do this".
:::

### An example request and response

The example below is a typical exchange. The headers and JSON are standard. The field names are illustrative.

```http
POST /api/students HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer <token>

{"name": "Asha", "course": "B.Tech CSE"}
```

```output
HTTP/1.1 201 Created
Location: /api/students/42
Content-Type: application/json

{"id": 42, "name": "Asha", "course": "B.Tech CSE"}
```

### Other points interviewers ask

- **Path versus query parameters:** `/students/42` identifies one resource. `/students?course=CSE&page=2` filters or pages a collection.
- **Validation:** check input on the server, even if the browser also checks. Return 400 with a clear message.
- **Pagination:** return a page of results and a way to get the next page, rather than the whole table.
- **CORS:** a browser blocks a call to another origin unless the server sends the right `Access-Control-Allow-Origin` header.
- **Authentication:** send a token in the `Authorization` header. Never put a password or token in the URL, because URLs are logged.

:::tip
When you are asked to design an endpoint, say the resource, the method, the status codes for success and failure, and the request body. Four lines answer most REST questions.
:::

:::key
- Resources are nouns; methods are verbs.
- GET is safe and idempotent. POST creates. PUT replaces. PATCH updates some fields. DELETE removes.
- Know 200, 201, 204, 400, 401, 403, 404, 409 and 500.
- Keep tokens in the `Authorization` header, not in the URL.
:::

## Spring Boot for Raapyd

Raapyd's fresher post asks for basic Spring Boot. Spring Boot runs a Java web application with sensible defaults, and it is organised in layers. The code in this chapter shows the standard shape. It has not been compiled, because no JDK or Spring project was available when this guide was prepared. Check it against the Spring Boot version your Raapyd project uses.

:::flow Spring Boot layers
HTTP request -> Controller (@RestController) -> Service (@Service, business rules)
Service -> Repository (JpaRepository, data access) -> Database
:::

Q: What does Spring Boot add to plain Spring?
A: Auto-configuration, which sets up beans based on the libraries on the classpath, an embedded server such as Tomcat, and starter dependencies that bring in the right versions together.

### Core annotations

| Annotation | Where | Purpose |
|---|---|---|
| `@SpringBootApplication` | Main class | Enables auto-configuration and component scanning |
| `@RestController` | Class | A controller whose return values are written as JSON |
| `@RequestMapping("/api/...")` | Class or method | Base URL path |
| `@GetMapping`, `@PostMapping`, `@PutMapping`, `@DeleteMapping` | Method | Maps an HTTP method to a handler |
| `@PathVariable` | Parameter | Reads a value from the URL path |
| `@RequestBody` | Parameter | Reads the JSON request body into an object |
| `@Service` | Class | Marks business logic |
| `@Repository` | Interface or class | Marks data access |
| `@Entity`, `@Id` | Class, field | Maps a class to a database table |

Q: What is dependency injection?
A: The framework creates the objects and passes them in, usually through the constructor. The class declares what it needs, and does not create it with `new`. This makes classes easier to test, because a test can pass a fake.

Q: Why prefer constructor injection over `@Autowired` on a field?
A: The dependency is explicit, the field can be `final`, and the class can be created in a unit test without Spring. Spring recommends constructor injection for required dependencies.

### A minimal layered example

```java
package com.example.students;

import java.util.List;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/students")
public class StudentController {
    private final StudentService service;

    public StudentController(StudentService service) {
        this.service = service;
    }

    @GetMapping
    public List<StudentDto> list() {
        return service.findAll();
    }

    @GetMapping("/{id}")
    public StudentDto get(@PathVariable long id) {
        return service.findById(id);
    }
}
```

```java
package com.example.students;

import java.util.List;
import org.springframework.stereotype.Service;

@Service
public class StudentService {
    private final StudentRepository repository;

    public StudentService(StudentRepository repository) {
        this.repository = repository;
    }

    public List<StudentDto> findAll() {
        return repository.findAll().stream()
                .map(s -> new StudentDto(s.getId(), s.getName(), s.getCourse()))
                .toList();
    }

    public StudentDto findById(long id) {
        Student s = repository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Student " + id + " not found"));
        return new StudentDto(s.getId(), s.getName(), s.getCourse());
    }
}
```

:::trap
`Stream.toList()` is available from Java 16. Before that, use `collect(Collectors.toList())`. Ask which Java version the project uses.
:::

```java
package com.example.students;

import jakarta.persistence.Entity;
import jakarta.persistence.Id;

@Entity
public class Student {
    @Id
    private Long id;
    private String name;
    private String course;

    protected Student() {
        // JPA needs a no-argument constructor
    }

    public Long getId() {
        return id;
    }

    public String getName() {
        return name;
    }

    public String getCourse() {
        return course;
    }
}
```

```java
package com.example.students;

import java.util.List;
import org.springframework.data.jpa.repository.JpaRepository;

public interface StudentRepository extends JpaRepository<Student, Long> {
    List<Student> findByCourse(String course);
}
```

```java
package com.example.students;

public record StudentDto(Long id, String name, String course) {
}
```

Some Spring Boot 3 projects use `jakarta.persistence`. Earlier projects use `javax.persistence`. Say which one your project uses.

Q: What does `JpaRepository` give you without writing SQL?
A: Methods such as `findAll`, `findById`, `save` and `deleteById`. Spring generates the implementation at run time. Derived queries such as `findByCourse` are written from the method name.

### Configuration

```properties
server.port=8080
spring.datasource.url=jdbc:mysql://localhost:3306/students
spring.datasource.username=app_user
spring.datasource.password=${DB_PASSWORD}
spring.jpa.hibernate.ddl-auto=validate
```

:::verify
Never put a real password in `application.properties` and commit it to Git. Read it from an environment variable, as shown with `${DB_PASSWORD}`. Check whether your project already does this.
:::

:::key
- Controller handles HTTP, service holds business rules, repository talks to the database.
- Inject dependencies through the constructor.
- `@RestController` returns JSON; `@PathVariable` reads the URL; `@RequestBody` reads the body.
- `JpaRepository` gives standard CRUD methods; derived method names create queries.
:::

## ASP.NET Core and C#

Your resume lists ASP.NET Core, C# and a Gym Management System built as a Web API. Interviewers at both companies may ask about it, because C# is close to Java. Learn the request pipeline, dependency injection and authentication well enough to explain your own project.

Q: What is the difference between a controller-based and a minimal API?
A: Both handle HTTP requests in ASP.NET Core. Controllers group actions in classes with attributes such as `[ApiController]` and `[Route]`. Minimal APIs define routes directly in `Program.cs`. Controllers suit larger projects with many endpoints.

```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllers();
builder.Services.AddScoped<IStudentService, StudentService>();

var app = builder.Build();

app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();

app.Run();
```

### The request pipeline

:::flow Middleware order in ASP.NET Core
Request -> Exception handler -> HTTPS redirection -> Authentication -> Authorization
Authorization -> Routing and controller action -> Response returned back through the middleware
:::

Q: Why does order matter?
A: Each middleware sees the request in the order it was registered. Authentication must run before authorization, because authorization needs to know who the user is. Put `UseAuthentication` before `UseAuthorization`, and both before `MapControllers`.

:::trap
Calling `UseAuthorization` before `UseAuthentication` makes every authenticated check fail, because the user identity is not set yet. Name the order in the interview answer.
:::

### Dependency injection lifetimes

| Lifetime | One instance per | Typical use |
|---|---|---|
| Transient | Each time it is requested | Light stateless services |
| Scoped | HTTP request | Database context, unit of work |
| Singleton | Application | Configuration, caches that are thread-safe |

Q: Why should you not inject a scoped service into a singleton?
A: The singleton lives for the whole application, so it would hold on to one scoped instance forever. Scoped services such as a database context are meant for one request. In development, the default host checks for this mismatch and throws an error, which makes the problem visible early.

### Authentication with JWT

A JSON Web Token (JWT) is a signed token that a client sends with each request. The server checks the signature and reads the claims, such as the user ID and role.

:::flow Typical JWT login flow
Client sends username and password -> Server checks them and signs a token
Client sends the token in the Authorization header -> Server validates the signature and roles
:::

Q: Where should a browser app store a JWT?
A: This is a trade-off. Storing it in `localStorage` is simple, but any script on the page can read it, so a cross-site scripting bug exposes it. Storing it in an HttpOnly cookie is harder to steal with scripts, but it needs protection against cross-site request forgery. Say which trade-off you chose and why.

:::verify
If your Gym Management System uses JWT and role-based access control, be able to say: where the token is issued, which claims it carries, which role can call which endpoint, and where the token is stored on the client. If you cannot say all four, do not describe JWT as a strength on your resume.
:::

### C# and Java, side by side

| Topic | Java | C# |
|---|---|---|
| Properties | Getter and setter methods by convention | Built-in `property { get; set; }` |
| Asynchronous code | `CompletableFuture`, or threads | `async` and `await` |
| Collection queries | Streams | LINQ |
| Null safety | `Optional`, null checks | Nullable reference types (`string?`) |
| Records | `record` (Java 16 and later) | `record` (C# 9 and later) |

:::tip
The `async` and `await` keywords are a common C# question. Say that `await` releases the thread while the operation runs, so the server can handle other requests. It is not the same as starting a new thread.
:::

:::key
- Middleware runs in the order you register it. Authentication before authorisation.
- Choose the right DI lifetime. Do not inject scoped services into singletons.
- A JWT is signed, not encrypted. Do not put secrets in its claims.
- Know where your own project stores tokens, and why.
:::

### Self-test

- [ ] I can explain props versus state with an example.
- [ ] I can predict the rendered text of `{items.length && ...}` when the array is empty.
- [ ] I can state the dependency array rules for `useEffect`.
- [ ] I can explain idempotency and say which methods are idempotent.
- [ ] I can explain the difference between 401 and 403.
- [ ] I can draw the Spring layers and name the annotation at each layer.
- [ ] I can list the order of ASP.NET Core middleware for authentication and authorisation.
