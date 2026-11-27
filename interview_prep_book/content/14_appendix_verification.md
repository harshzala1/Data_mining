# Appendix A: Verification Notes

This appendix explains how the technical content was checked, what was executed, and what was reviewed by reading. Interview preparation material is only useful if it is correct, so the limits of the checking are stated plainly.

## A.1 Versions assumed

| Area | Version used for the examples | Notes |
|---|---|---|
| Java | Java 11 to 21 syntax; Java 21 and 25 are LTS releases | Records, switch expressions and pattern matching need Java 16 to 21 |
| SQL | Standard SQL with SQLite execution; notes where MySQL, PostgreSQL or SQL Server differ | `FULL OUTER JOIN` is not supported by MySQL; `LIMIT` and `TOP` differ by database |
| React | React 18 and React 19 APIs; hooks | `ref` as a regular prop and `use` are React 19 features |
| ASP.NET Core | Minimal hosting model from .NET 6; valid for .NET 8, 9 and 10 | Built-in OpenAPI generation from .NET 9 |
| HTTP and REST | RFC 9110 status codes and methods; RFC 9457 Problem Details | Status code meanings follow the RFC definitions |

## A.2 What was executed and what was reviewed

| Area | Checking method | Result |
|---|---|---|
| Java code samples in Chapters 2 to 12 (64 blocks) | Parsed with a Java syntax parser (`javalang`, Java 8 grammar) | 60 blocks parsed; 1 block uses Java 16+ pattern matching that the parser cannot read; 3 fragments mix class members and statements and were reviewed by hand |
| Java coding solutions (Problems 1 to 21) | Syntax parse plus manual trace of the examples in the comments | Reviewed by hand; **not compiled or run** in the preparation environment, because no Java compiler was available |
| Java tricky output questions (T1 to T41, T50) | Manual trace against the Java Language Specification rules for evaluation order, overload resolution, initialisation order and the Integer cache | **Not executed**; the expected outputs are the standard, well-known results, but please run them in an IDE to confirm |
| SQL examples in Chapter 7 | Executed on SQLite; the results were compared with the text | All results confirmed, including the CHECK constraint behaviour |
| SQL coding solutions (Problems 22 to 25) | Executed on SQLite with the sample data; results compared with the expected output | All four pass |
| SQL tricky outputs (T42 to T45) | Executed on SQLite | All four outputs confirmed (`NULL`/`1`, `0`, `3`/`2`/`1.5`, and the LEFT JOIN result) |
| React code samples in Chapters 8 and 12 (8 blocks) | Compiled with esbuild (JSX transform) | All compile without errors |
| React coding solutions (Problems 26 to 30) | Rendered with react-dom 19 server rendering; the reducer in Problem 30 tested directly | Rendered output matches the expected results; effects and interactions were not run in a browser |
| React tricky outputs (T46 and T47) | Rendered with react-dom 19 server rendering | `<div>0</div>` and `<div>123</div>` confirmed |
| ASP.NET Core code samples in Chapter 10 | Reviewed against the framework's documented APIs | **Not compiled**; the .NET SDK was not available in the preparation environment |
| REST and HTTP content in Chapter 9 | Reviewed against the HTTP semantics and status code definitions | Reviewed by hand |

## A.3 Known limits

- The Java tricky-output answers and the Java coding solutions were not executed. Before the book is used for a formal test preparation, run them in a JDK 21 environment. Each output answer is accompanied by its reasoning so a difference is easy to diagnose.
- The ASP.NET Core chapter has no executed checks. Build a small project with `dotnet new webapi` and run the samples to confirm the behaviour on the .NET version your company uses.
- Interviewers may use different terminology or depth. The answers are written to be correct and clear; adapt the wording to the job description.
- Technology changes. Check the current documentation for the framework versions named in A.1 before a specific interview.

## A.4 Sources used to frame the content

- Java Language Specification and Java SE API documentation (`java.util`, `java.util.concurrent`).
- React documentation for hooks, rendering and Strict Mode.
- Microsoft documentation for ASP.NET Core middleware, dependency injection and Entity Framework Core.
- IETF RFC 9110 (HTTP semantics), RFC 9457 (Problem Details for HTTP APIs) and RFC 6749 (OAuth 2.0).

> **Key Takeaways**
> - Most code samples were checked mechanically, but not every Java output was run.
> - Verify the Java and ASP.NET samples in your own environment before a formal assessment.
