# Security Report — Bug API-404

**Reviewed by**: security-verifier agent
**Date**: 2026-03-17
**Files reviewed**:
- `demo-bug-fix/src/controllers/userController.js`
- `demo-bug-fix/src/routes/users.js`
- `demo-bug-fix/server.js`
- `demo-bug-fix/package.json`
- `context/bugs/API-404/fix-summary.md`

---

## Executive Summary

The codebase is a small Express.js demo API with an in-memory user store and no persistent database or authentication layer. A total of 6 findings were identified: 0 CRITICAL, 0 HIGH, 2 MEDIUM, 2 LOW, and 2 INFO. The most notable issues are the absence of explicit input validation on the `:id` route parameter and the complete lack of rate limiting or global error-handling middleware, both of which pose real (if moderate) risk in any environment beyond local development. The fix applied for bug API-404 (`Number()` conversion before strict equality) is functionally correct and does not introduce new security vulnerabilities.

---

## Findings

### Finding 1 — No Explicit Input Validation on `:id` Route Parameter
- **Severity**: MEDIUM
- **File**: `demo-bug-fix/src/controllers/userController.js:19`
- **Category**: Missing Input Validation
- **Description**: `req.params.id` is consumed directly with no validation that it is a positive integer before being passed to `Number()`. While `Number("abc")` safely yields `NaN` (which never matches a record), there are edge cases worth noting: `Number("")` yields `0`, `Number(" ")` yields `0`, `Number("0x1F")` parses as hexadecimal `31`, `Number("1e308")` yields `Infinity`, and very large numeric strings can produce imprecise floats beyond `Number.MAX_SAFE_INTEGER`. None accidentally match existing IDs in the current dataset, but the absence of explicit validation is a latent risk if IDs change or logic is extended.
- **Evidence**:
  ```js
  const userId = req.params.id;                          // line 19 — no format validation
  const user = users.find(u => u.id === Number(userId)); // line 24 — Number() applied directly
  ```
- **Remediation**: Validate that `req.params.id` matches `/^\d+$/` (positive integer digits only) before calling `Number()`. Return a `400 Bad Request` with a generic message for invalid formats instead of silently falling through to a `404`:
  ```js
  if (!/^\d+$/.test(req.params.id)) {
    return res.status(400).json({ error: 'Invalid user ID' });
  }
  const userId = Number(req.params.id);
  ```

---

### Finding 2 — No Rate Limiting on API Endpoints
- **Severity**: MEDIUM
- **File**: `demo-bug-fix/server.js:16`
- **Category**: Denial of Service / Enumeration
- **Description**: No rate-limiting middleware (e.g., `express-rate-limit`) is applied to any route. An attacker can send unlimited requests to `/api/users` or `/api/users/:id`, enabling enumeration of all valid user IDs through brute-force as well as basic denial-of-service by exhausting Node.js event-loop capacity. The `/api/users` endpoint makes enumeration trivial since it returns all users at once.
- **Evidence**:
  ```js
  app.use(express.json());   // line 13 — only middleware present
  app.use(userRoutes);       // line 16 — routes exposed with no rate limit
  ```
- **Remediation**: Add `express-rate-limit` (or equivalent) as middleware before route registration. For a public read API, a limit of ~100 requests per 15 minutes per IP is a reasonable baseline.

---

### Finding 3 — No Global Error-Handling Middleware (Stack Trace Leakage Risk)
- **Severity**: LOW
- **File**: `demo-bug-fix/server.js`
- **Category**: Error Information Leakage
- **Description**: Express is configured with no four-argument `(err, req, res, next)` error-handler. If any middleware or route handler throws an unhandled exception, Express falls back to its built-in error handler, which in development mode includes the full stack trace in the HTTP response body. Because `NODE_ENV` is never set explicitly in this project, the server may run in development mode unintentionally, leaking internal file paths and module names to clients.
- **Evidence**:
  ```js
  // server.js — no error handler registered at any point
  app.use(express.json());
  app.use(userRoutes);
  app.get('/health', (req, res) => { ... });
  app.listen(PORT, () => { ... });
  // <-- no app.use((err, req, res, next) => { ... }) present
  ```
- **Remediation**: Add a four-argument error handler after all routes and set `NODE_ENV=production` in any deployment environment:
  ```js
  app.use((err, req, res, next) => {
    console.error(err);
    res.status(500).json({ error: 'Internal server error' });
  });
  ```

---

### Finding 4 — `getAllUsers` Exposes the Entire User Dataset Without Pagination or Filtering
- **Severity**: LOW
- **File**: `demo-bug-fix/src/controllers/userController.js:38`
- **Category**: Information Exposure
- **Description**: `GET /api/users` returns every user record in a single response with no pagination, field-level filtering, or access control. In a production system this would leak all PII at once and could serve as a reconnaissance vector (user enumeration, data harvesting). In this demo the dataset is three static records, so impact is negligible, but the pattern is unsafe to carry forward to any real data store.
- **Evidence**:
  ```js
  async function getAllUsers(req, res) {
    res.json(users);   // line 39 — entire dataset returned unconditionally
  }
  ```
- **Remediation**: Add pagination (`?page=` / `?limit=`), restrict exposed fields to non-sensitive attributes, and protect the endpoint with authentication before use with real data.

---

### Finding 5 — No Authentication or Authorization on Any Endpoint
- **Severity**: INFO
- **File**: `demo-bug-fix/src/routes/users.js:11-14`
- **Category**: Missing Authentication / Authorization
- **Description**: All endpoints (`GET /api/users`, `GET /api/users/:id`, `GET /health`) are publicly accessible with no authentication or authorization checks. This is expected and appropriate for an educational demo application, but must not be carried into production without access control.
- **Evidence**:
  ```js
  router.get('/api/users', userController.getAllUsers);       // line 11 — no auth middleware
  router.get('/api/users/:id', userController.getUserById);  // line 14 — no auth middleware
  ```
- **Remediation**: Before production use, add authentication middleware (e.g., JWT verification) as the first handler on protected routes.

---

### Finding 6 — `PORT` Environment Variable Not Validated
- **Severity**: INFO
- **File**: `demo-bug-fix/server.js:10`
- **Category**: Configuration
- **Description**: `process.env.PORT` is used directly without validating that it represents a valid TCP port number (1–65535). Supplying an invalid value (e.g., `PORT=abc` or `PORT=99999`) will cause `app.listen()` to throw an uncaught error at runtime. This is a robustness concern rather than a direct security vulnerability.
- **Evidence**:
  ```js
  const PORT = process.env.PORT || 3000;   // line 10 — no numeric or range validation
  ```
- **Remediation**: Validate the port before binding:
  ```js
  const PORT = Number(process.env.PORT) || 3000;
  if (!Number.isInteger(PORT) || PORT < 1 || PORT > 65535) {
    throw new Error(`Invalid PORT value: ${process.env.PORT}`);
  }
  ```

---

## Summary Table

| # | Title | Severity | File:Line | Status |
|---|-------|----------|-----------|--------|
| 1 | No Explicit Input Validation on `:id` Parameter | MEDIUM | `userController.js:19` | Open |
| 2 | No Rate Limiting on API Endpoints | MEDIUM | `server.js:16` | Open |
| 3 | No Global Error-Handling Middleware | LOW | `server.js` | Open |
| 4 | `getAllUsers` Exposes Entire Dataset | LOW | `userController.js:38` | Open |
| 5 | No Authentication / Authorization | INFO | `routes/users.js:11-14` | Open |
| 6 | `PORT` Environment Variable Not Validated | INFO | `server.js:10` | Open |

---

## Verdict
⚠️ REVIEW RECOMMENDED — address MEDIUM+ findings before production

No CRITICAL or HIGH vulnerabilities were found. The fix applied for bug API-404 (converting `req.params.id` to `Number()` before strict equality comparison) is functionally correct and does not introduce new security issues. The two MEDIUM findings (missing explicit input validation and no rate limiting) should be addressed before the application is deployed beyond a local development environment. All other findings are acceptable for the current educational/demo context.
