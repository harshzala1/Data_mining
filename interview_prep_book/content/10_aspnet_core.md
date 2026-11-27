# Chapter 10: ASP.NET Core

ASP.NET Core is Microsoft's open-source, cross-platform framework for building web applications and web APIs in C#. It runs on Windows, Linux and macOS, on the Kestrel web server, and is the usual choice for .NET backend roles. The examples in this chapter use the minimal hosting model introduced in .NET 6 and are valid in .NET 8, 9 and 10. Interviewers commonly ask about the request pipeline, dependency injection, controllers versus minimal APIs, and Entity Framework Core.

## 10.1 The application start-up file

In modern projects, `Program.cs` creates a `WebApplicationBuilder`, registers services in `builder.Services`, builds the app, and then configures the **middleware pipeline** with `app.Use...` calls and endpoints with `app.Map...`.

```csharp
var builder = WebApplication.CreateBuilder(args);

builder.Services.AddControllers();
builder.Services.AddScoped<IStudentService, StudentService>();
builder.Services.AddDbContext<SchoolContext>(o =>
    o.UseSqlServer(builder.Configuration.GetConnectionString("School")));

var app = builder.Build();

app.UseHttpsRedirection();
app.UseAuthentication();
app.UseAuthorization();
app.MapControllers();

app.Run();
```

## 10.2 The middleware pipeline

Each request passes through an ordered chain of **middleware**. Each component can do work before and after calling the next one, can short-circuit the request by returning a response itself, and the response travels back through the same components in reverse order.

```diagram Request pipeline in ASP.NET Core
Request -> Exception handler -> HTTPS redirection -> Static files -> Routing -> Authentication
v
Authorization -> Endpoint (controller action or minimal API handler) -> Response back through the same middleware in reverse
```

Order matters. `UseAuthentication` must come before `UseAuthorization`, because authorisation needs the identity that authentication creates. Exception handling should come early so it can catch errors from later components.

A custom middleware is a small class or inline delegate:

```csharp
app.Use(async (context, next) =>
{
    var watch = System.Diagnostics.Stopwatch.StartNew();
    await next();                                   // call the rest of the pipeline
    Console.WriteLine($"{context.Request.Path} took {watch.ElapsedMilliseconds} ms");
});
```

## 10.3 Dependency injection

ASP.NET Core has a built-in DI container. You register an interface and its implementation, and the framework supplies instances through constructors. Services have one of three **lifetimes**:

```diagram Dependency injection lifetimes
*Singleton: one instance for the whole application | Scoped: one instance per HTTP request | Transient: a new instance every time it is requested
v
Controller constructor receives IStudentService -> StudentService receives SchoolContext (scoped)
```

A common error is a **captive dependency**: a singleton that holds a scoped service keeps that scoped object alive for the whole application. In development, ASP.NET Core validates scopes and throws an exception to reveal this.

## 10.4 Controllers and minimal APIs

A **controller** is a class that derives from `ControllerBase`, decorated with `[ApiController]` and `[Route]`. The `[ApiController]` attribute adds automatic model validation (returning `400 Bad Request` when validation fails) and binds request bodies from JSON.

```csharp
[ApiController]
[Route("api/[controller]")]
public class StudentsController : ControllerBase
{
    private readonly IStudentService _service;

    public StudentsController(IStudentService service) => _service = service;

    [HttpGet("{id:int}")]
    public async Task<ActionResult<StudentDto>> Get(int id, CancellationToken ct)
    {
        var student = await _service.GetAsync(id, ct);
        return student is null ? NotFound() : Ok(student);
    }

    [HttpPost]
    public async Task<ActionResult<StudentDto>> Create(CreateStudentRequest request)
    {
        var created = await _service.CreateAsync(request);
        return CreatedAtAction(nameof(Get), new { id = created.Id }, created);  // 201 + Location
    }
}
```

A **minimal API** defines endpoints directly in `Program.cs` with less ceremony, which suits small services and microservices:

```csharp
app.MapGet("/api/students/{id:int}", async (int id, IStudentService svc) =>
    await svc.GetAsync(id) is { } student ? Results.Ok(student) : Results.NotFound());
```

Both styles use the same pipeline and DI. Controllers are better when many endpoints share filters, conventions or a large team structure; minimal APIs are better for compact services.

## 10.5 Configuration and options

Configuration is read from `appsettings.json`, environment-specific files (`appsettings.Development.json`), environment variables, command-line arguments and user secrets in development. Bind a section to a strongly typed class with the options pattern (`IOptions<T>`), so settings are validated and injected rather than read as strings everywhere. Never commit secrets such as connection strings with passwords to source control; use user secrets locally and a secret store (such as Azure Key Vault) in production.

## 10.6 Entity Framework Core

Entity Framework Core (EF Core) is the standard object-relational mapper. A `DbContext` represents a session with the database; each `DbSet<T>` maps to a table. You query with LINQ, which EF Core translates to SQL, and save changes with `SaveChangesAsync`. Migrations (`dotnet ef migrations add` and `dotnet ef database update`) keep the schema in step with the model.

Use `AsNoTracking()` for read-only queries to save memory, and `Include()` to load related data in one query instead of many. Watch for the N+1 problem, where a loop runs one query per item.

## 10.7 Authentication and authorisation

Authentication is configured in `Program.cs` (for example `AddAuthentication().AddJwtBearer(...)` to validate tokens) and enforced with `[Authorize]` on controllers or actions. Use `[Authorize(Roles = "Admin")]` or policies for finer rules, and `[AllowAnonymous]` to exempt an endpoint. The middleware order described in 10.2 applies.

## 10.8 Logging, validation and documentation

Inject `ILogger<T>` to write structured logs; the category is the class name. Use message templates with placeholders (`_logger.LogInformation("Created student {Id}", id)`) rather than string interpolation, so log tools can index the values. Validation uses data annotations (`[Required]`, `[Range]`) on request DTOs, or FluentValidation for complex rules. Since .NET 9, OpenAPI documents are generated with the built-in `Microsoft.AspNetCore.OpenApi` package; older projects used Swashbuckle.

## 10.9 Async programming

Database and network calls should use `async` and `await` so that the thread is released while waiting. Pass the `CancellationToken` from the request into service and EF Core calls, so work stops when the client disconnects. Do not block with `.Result` or `.Wait()`, which can deadlock in some hosting environments and waste threads.

> **Real-World Example:** A hospital appointment API uses a `ScheduleService` registered as scoped, so each request gets its own `SchoolContext`-style `DbContext`. A background health-check endpoint is registered with `AddHealthChecks()` and polled by the load balancer. When the database is down, the health endpoint returns `503`, and traffic is routed to healthy instances. The team reviews the logs written through `ILogger`, using the appointment ID as a structured property.

> **Common Mistake:** Registering a `DbContext` or other scoped service as a singleton. The context is then shared by concurrent requests, which is not thread-safe, and causes random errors. Let the framework manage the lifetime.

> **Common Mistake:** Returning EF Core entities directly from the API. This exposes database columns, can trigger lazy-loading queries during serialisation, and couples clients to the schema. Map to DTOs instead.

> **Interview Tip:** Describe the pipeline in order from memory: exception handling, HTTPS redirection, routing, authentication, authorisation, endpoint. Interviewers often ask where a custom logging or timing middleware should go, and you can answer by placement in that sequence.

## 10.10 Interview questions: ASP.NET Core

Q: What is ASP.NET Core?
A: A cross-platform, open-source framework from Microsoft for building web applications and APIs in C#. It runs on Windows, Linux and macOS, uses the Kestrel web server by default, and is designed for high performance and modular use of features.

Q: What is middleware in ASP.NET Core?
A: A component in the request pipeline that can inspect or change the request, call the next component, and then inspect or change the response. Examples include authentication, routing, static files and exception handling. Components run in the order they are registered.

Q: Why does the order of middleware matter?
A: Each component only sees what earlier components have done. For example, authorisation needs the user identity that authentication creates, so `UseAuthentication` must come before `UseAuthorization`. Exception handling should be early so it can catch errors from later components.

Q: What does `app.Run` do compared with `app.Use`?
A: `Use` adds a middleware that can call the next component. `Run` adds a terminal middleware that does not call `next`, so it ends the pipeline. Any middleware added after `Run` is never executed.

Q: What is dependency injection, and does ASP.NET Core support it natively?
A: DI supplies an object's dependencies from outside, instead of the object creating them. ASP.NET Core has a built-in container configured in `builder.Services`. Classes request dependencies through constructor parameters, and the framework creates and supplies them.

Q: What are the three service lifetimes?
A: Singleton creates one instance for the whole application. Scoped creates one instance per HTTP request. Transient creates a new instance every time it is requested. Choose the lifetime based on whether the service holds state or is thread-safe.

Q: What is a captive dependency?
A: A longer-lived service, such as a singleton, that depends on a shorter-lived service, such as a scoped one. The scoped instance is captured and kept alive beyond its intended scope, causing stale data or concurrency problems. Development mode detects it by validating scopes.

Q: What is the difference between a controller and a minimal API?
A: A controller is a class derived from `ControllerBase` with action methods and attributes such as `[HttpGet]`. A minimal API maps lambdas directly to routes in `Program.cs`. Both use the same pipeline and DI; controllers suit larger applications with many shared conventions.

Q: What does the `[ApiController]` attribute do?
A: It enables automatic model validation, so an invalid request returns `400 Bad Request` without any code in the action. It also infers binding sources, such as taking complex parameters from the body, and requires attribute routing.

Q: What is the difference between `IActionResult` and `ActionResult<T>`?
A: `IActionResult` can return any HTTP result, such as `Ok`, `NotFound` or `BadRequest`, but gives no type information. `ActionResult<T>` can return either a typed value `T` or an `ActionResult`, which helps tools such as Swagger document the response type.

Q: How do you read configuration values?
A: Through `IConfiguration`, which combines `appsettings.json`, environment-specific files, environment variables and command-line arguments. For structured sections, bind them to a class with the options pattern (`IOptions<T>`) for type safety and validation.

Q: What is Entity Framework Core?
A: An object-relational mapper for .NET. You define entity classes and a `DbContext`, query data with LINQ, and save changes through change tracking. EF Core translates queries to SQL for the chosen database provider and manages schema migrations.

Q: What is the difference between tracking and `AsNoTracking`?
A: By default EF Core tracks entities it loads, so it can detect changes and save them. `AsNoTracking()` skips tracking, which is faster and uses less memory. Use it for read-only queries whose results will not be saved.

Q: What is the N+1 query problem?
A: It occurs when code loads a list with one query and then runs one additional query for each item to load related data. It is fixed by eager loading with `Include` or by a query that joins the data in one round trip.

Q: How do you add JWT authentication to an ASP.NET Core API?
A: Add the JWT Bearer package, call `AddAuthentication(...).AddJwtBearer(...)` with the issuer, audience and signing key, add `UseAuthentication` and `UseAuthorization` to the pipeline, and mark endpoints with `[Authorize]`. The client sends the token in the `Authorization: Bearer` header.

Q: What is the purpose of `CancellationToken` in an action?
A: It signals that the client has disconnected or the request was cancelled. Passing it into database and HTTP calls stops unnecessary work, which saves resources under load.

Q: Why should you not use `.Result` or `.Wait()` on async methods?
A: Blocking on a task holds a thread while it waits. In environments with a synchronisation context, it can deadlock, and under load it exhausts the thread pool. Use `await` throughout the call chain.

Q: What is the purpose of DTOs in ASP.NET Core APIs?
A: Data Transfer Objects define the shape of data sent to and from clients. They prevent over-posting (clients setting fields they should not), hide internal database details, and let the API evolve without changing entities.

Q: What is ILogger, and why use message templates?
A: `ILogger<T>` is the logging abstraction; the category is typically the class name. Message templates with named placeholders keep the values as structured data, so log platforms can filter by them, while string interpolation loses that structure.

Q: How would you add a health check to an ASP.NET Core API?
A: Call `builder.Services.AddHealthChecks()`, optionally add checks such as a database check, and map an endpoint with `app.MapHealthChecks("/health")`. Load balancers or orchestrators such as Kubernetes poll this endpoint to decide whether an instance should receive traffic.

> **Key Takeaways**
> - The pipeline is ordered: exception handling, HTTPS, routing, authentication, authorisation, endpoint.
> - Register services in `Program.cs`; choose singleton, scoped or transient by state and thread safety.
> - Use `[ApiController]` for validation, DTOs for contracts, and `async`/`await` with cancellation tokens.
> - Use `AsNoTracking` for reads and `Include` to avoid N+1 queries.
