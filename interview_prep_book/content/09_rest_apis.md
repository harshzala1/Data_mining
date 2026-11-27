# Chapter 9: REST APIs

An API (Application Programming Interface) lets one program use the features of another. A **REST API** (Representational State Transfer) exposes resources over HTTP: each resource has a URL, and standard HTTP methods such as `GET` and `POST` act on it. REST APIs connect React front ends to backend services, mobile apps to servers, and microservices to each other. Fresher interviews test the HTTP basics (methods, status codes, idempotency), resource design, and security fundamentals such as authentication and CORS.

## 9.1 REST and its constraints

REST is an architectural style, not a protocol or a standard. An API is described as RESTful when it follows these constraints:

- **Client-server:** the client and server evolve independently.
- **Stateless:** each request contains all the information needed to process it. The server does not store session context between requests (authentication tokens are sent with each request).
- **Cacheable:** responses declare whether they can be cached.
- **Uniform interface:** resources are identified by URIs, manipulated through representations (usually JSON), and described with standard methods and status codes.
- **Layered system:** clients do not know whether they talk to the server directly or through a gateway, cache or load balancer.

```diagram Typical request flow in a REST backend
Client (React app, mobile app) -> HTTPS request -> API gateway or load balancer
v
Controller (routing, validation, HTTP mapping) -> Service (business rules) -> Repository (data access)
v
Database; the response travels back as JSON with an HTTP status code
```

## 9.2 Resources and URL design

Use **nouns** for resources and let HTTP methods express the action. Use plural names and hierarchies for relationships.

| Action | Method and URL | Success status |
|---|---|---|
| List students | `GET /api/students` | 200 OK |
| Get one student | `GET /api/students/42` | 200 OK |
| Create a student | `POST /api/students` | 201 Created, with `Location` header |
| Replace a student | `PUT /api/students/42` | 200 OK or 204 No Content |
| Partially update | `PATCH /api/students/42` | 200 OK |
| Delete a student | `DELETE /api/students/42` | 204 No Content |
| Courses of a student | `GET /api/students/42/courses` | 200 OK |

Avoid verbs in URLs such as `/api/getStudents` or `/api/deleteStudent`. Keep URLs lowercase, use hyphens for multi-word names, and do not expose database table names blindly.

## 9.3 HTTP methods, safety and idempotency

- **Safe** methods do not change server state: `GET`, `HEAD`, `OPTIONS`.
- **Idempotent** methods give the same server state if repeated: `GET`, `PUT`, `DELETE`, `HEAD`, `OPTIONS`.
- `POST` is neither safe nor idempotent: sending it twice may create two records. `PATCH` is not guaranteed to be idempotent, depending on the operation.

For operations such as payments, clients send an **Idempotency-Key** header with `POST`. The server stores the result for that key and returns the same response for a retry, instead of charging the customer twice.

## 9.4 Status codes

| Range | Meaning | Common codes |
|---|---|---|
| 2xx | Success | 200 OK, 201 Created, 202 Accepted (processing later), 204 No Content |
| 3xx | Redirect or cache | 301 Moved Permanently, 304 Not Modified |
| 4xx | Client error | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found, 409 Conflict, 422 Unprocessable Content, 429 Too Many Requests |
| 5xx | Server error | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable, 504 Gateway Timeout |

The most-confused pair is **401 vs 403**: 401 means the request is not authenticated (no valid credentials), while 403 means the caller is authenticated but not allowed to perform the action.

## 9.5 Request and response example

```http
POST /api/students HTTP/1.1
Host: api.example.edu
Content-Type: application/json
Accept: application/json
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...

{ "name": "Asha", "dept": "CSE", "cgpa": 8.6 }
```

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /api/students/101

{ "id": 101, "name": "Asha", "dept": "CSE", "cgpa": 8.6 }
```

## 9.6 Filtering, sorting and pagination

Collections should never return unlimited data. Use query parameters: `GET /api/students?dept=CSE&sort=-cgpa&page=2&size=20`. **Offset pagination** (`page` and `size`) is simple but can skip or repeat items when data changes. **Cursor pagination** (`after=<last id>`) is stable for large or changing datasets, and is preferred for feeds.

## 9.7 Errors

Return errors in a consistent format. The IETF standard **Problem Details** (RFC 9457, which replaces RFC 7807) defines a JSON shape with `type`, `title`, `status`, `detail` and `instance`. Include field-level validation errors in an `errors` extension. Never return stack traces or database messages to clients; log them on the server with a correlation ID that you can also return.

## 9.8 Authentication, authorisation and JWT

**Authentication** answers "who are you?"; **authorisation** answers "what may you do?". A common pattern is a login endpoint that returns a **JSON Web Token (JWT)**. A JWT has three Base64URL parts separated by dots: a header (algorithm), a payload (claims such as user ID and expiry), and a signature. The server verifies the signature on each request, so no session store is needed. The payload is **encoded, not encrypted**, so never put secrets in it.

OAuth 2.0 is an authorisation framework that lets a user grant an app limited access to their data, for example "sign in with Google". OpenID Connect adds identity on top of OAuth 2.0.

## 9.9 CORS

Browsers block a web page from calling an API on a different origin (scheme, host or port) unless the server allows it. For non-simple requests, the browser first sends a **preflight** `OPTIONS` request. The server responds with headers such as `Access-Control-Allow-Origin` and `Access-Control-Allow-Methods`. CORS is enforced by the browser, not by the server, so it does not protect APIs from non-browser clients.

## 9.10 Caching and versioning

Use `Cache-Control` to declare cache lifetime. Use `ETag` for conditional requests: the client sends `If-None-Match` with the stored tag, and the server returns `304 Not Modified` with no body if nothing changed. For versioning, the common options are a URL prefix (`/api/v1/students`), a custom header, or a media type. URL versioning is the most visible and the easiest to route.

## 9.11 Rate limiting and long-running work

Protect APIs from abuse with rate limits. When a client exceeds the limit, return `429 Too Many Requests` with a `Retry-After` header. For work that takes longer than a normal request, accept it with `202 Accepted`, return a job URL, and let the client poll for the status or receive a webhook.

> **Real-World Example:** A university portal exposes `GET /api/courses?dept=CSE&page=3`. When students register during peak time, the mobile app sends `POST /api/registrations` with an Idempotency-Key. A network glitch causes a retry, but the server returns the stored `201 Created` response rather than creating a second registration. The same API returns `409 Conflict` when the course is full, so the app can show "Course is full" instead of a generic error.

> **Common Mistake:** Returning `200 OK` for every response, with an error flag in the body. Clients and monitoring tools rely on status codes; a `200` with `"success": false` hides failures from caches, retries and dashboards.

> **Common Mistake:** Using `GET` for actions that change data, such as `GET /api/students/42/delete`. Browsers, crawlers and prefetchers may call `GET` freely, which can delete data by accident.

> **Interview Tip:** When asked to design an endpoint, state the resource, the method, the request body, the success status, and two error cases with their codes. This takes thirty seconds and shows that you think about the contract, not just the happy path.

## 9.12 Interview questions: REST APIs

Q: What is a REST API?
A: An API that follows the REST architectural style: resources are identified by URLs, represented in formats such as JSON, and manipulated with standard HTTP methods. The server is stateless, so each request carries the information needed to process it.

Q: What does "stateless" mean in REST?
A: The server does not keep client session information between requests. Every request includes its own authentication token and parameters. This makes it easy to scale horizontally, because any server instance can handle any request.

Q: What is the difference between REST and SOAP?
A: SOAP is a protocol with a strict XML message format, a formal contract (WSDL) and built-in standards for security and transactions. REST is an architectural style that usually uses JSON over HTTP with less ceremony. REST is simpler and more common for web and mobile APIs; SOAP remains common in some enterprise and banking systems.

Q: What are the main HTTP methods, and what does each do?
A: `GET` reads a resource, `POST` creates a resource or triggers an action, `PUT` replaces a resource completely, `PATCH` updates part of a resource, and `DELETE` removes it. `HEAD` returns headers only, and `OPTIONS` describes what is allowed, which browsers use for CORS.

Q: What is the difference between `PUT` and `PATCH`?
A: `PUT` sends the full representation and replaces the resource; fields omitted from the request are cleared or reset. `PATCH` sends only the fields to change. `PUT` is idempotent by definition; `PATCH` may or may not be, depending on the operation.

Q: What does idempotent mean?
A: An operation is idempotent if performing it several times has the same effect on the server as performing it once. `GET`, `PUT` and `DELETE` are idempotent. Idempotency matters when networks retry requests, because a retried `POST` may create duplicates.

Q: How do you make a `POST` request safe to retry?
A: Use an idempotency key: the client sends a unique value in a header, and the server stores the first result for that key and returns it for any retry. Payment and order APIs use this pattern.

Q: What is the difference between 401 and 403?
A: `401 Unauthorized` means the request lacks valid authentication credentials, so the client should log in or refresh a token. `403 Forbidden` means the server recognised the caller, but the caller is not allowed to perform the action.

Q: What is the difference between 400 and 422?
A: `400 Bad Request` means the request is malformed, such as invalid JSON or a missing required header. `422 Unprocessable Content` means the syntax is valid but the content fails validation, such as an email address in the wrong format or a date in the past.

Q: When would you return 409 Conflict?
A: When the request conflicts with the current state of the resource, such as creating a user whose email already exists, or updating a record that has changed since the client last read it (optimistic concurrency).

Q: What is the difference between authentication and authorisation?
A: Authentication verifies the identity of the caller, for example with a password, token or certificate. Authorisation decides whether that identity can perform a specific action on a specific resource, such as whether a student can view only their own grades.

Q: What is a JWT, and what are its parts?
A: A JSON Web Token has three Base64URL-encoded parts separated by dots: a header describing the algorithm, a payload with claims such as subject, roles and expiry, and a signature computed over the first two parts. The server validates the signature to trust the claims. The payload is readable by anyone, so it must not contain secrets.

Q: What is the difference between OAuth 2.0 and OpenID Connect?
A: OAuth 2.0 is an authorisation framework that issues access tokens so a client can call APIs on behalf of a user without seeing the user's password. OpenID Connect is an identity layer built on OAuth 2.0 that adds an ID token describing who the user is.

Q: What is CORS, and why does a browser block requests?
A: Cross-Origin Resource Sharing is a browser security mechanism. A page served from one origin is blocked from reading responses from a different origin unless the server sends the appropriate `Access-Control-Allow-*` headers. The browser sends a preflight `OPTIONS` request first for non-simple requests.

Q: How do you handle versioning in a REST API?
A: The common approaches are a URL version (`/api/v1/...`), a custom header, or a media type such as `application/vnd.company.v2+json`. Keep old versions running for clients that cannot upgrade, and document deprecations with a clear timeline.

Q: What is pagination, and why is it needed?
A: Pagination returns large collections in pages to limit memory use, latency and bandwidth. Offset pagination uses `page` and `size`. Cursor pagination uses a reference to the last item seen and is more stable when data changes between requests.

Q: What is an ETag?
A: An identifier for a specific version of a resource, usually a hash. The server sends it in a response. The client can send it back in `If-None-Match`, and the server returns `304 Not Modified` if the resource has not changed, which saves bandwidth.

Q: How should an API report errors?
A: With the correct status code and a consistent body. Problem Details (RFC 9457) provides a standard shape with `type`, `title`, `status` and `detail`. Include field-level validation errors, and never expose stack traces or internal messages to clients.

Q: What is rate limiting, and how is it communicated?
A: Rate limiting restricts how many requests a client can make in a time window to protect the service. When the limit is exceeded, the server returns `429 Too Many Requests` and often a `Retry-After` header with the number of seconds to wait.

Q: How do you design an API for a long-running operation, such as generating a report?
A: Accept the request with `202 Accepted`, create a job, and return a URL where the status can be checked, such as `GET /api/jobs/{id}`. When the job completes, the status resource returns the result location. Alternatively, notify the client with a webhook.

> **Key Takeaways**
> - Use nouns for resources and HTTP methods for actions; never use GET to change data.
> - Know idempotency: GET, PUT and DELETE are idempotent; POST needs an idempotency key to be retry-safe.
> - 401 means unauthenticated; 403 means not permitted; 400 is malformed; 422 fails validation.
> - JWT payloads are readable; sign them, never encrypt secrets into them.
> - Return consistent error bodies and correct status codes.
