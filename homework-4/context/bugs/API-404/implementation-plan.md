# Implementation Plan — Bug API-404

**Bug title**: GET /api/users/:id returns 404 for valid user IDs  
**Planned by**: Bug Planner  
**Date**: March 17, 2026  
**Input**: `context/bugs/API-404/research/verified-research.md` (Overall Result: ✅ PASS, Quality: EXCELLENT)

---

## Objective

Fix the type-coercion mismatch in `getUserById` so that `req.params.id`
(a string) is correctly compared against numeric IDs in the `users` array.

---

## Files to Change

| # | File | Change type |
|---|------|-------------|
| 1 | `demo-bug-fix/src/controllers/userController.js` | Patch — one-line fix |
| 2 | `demo-bug-fix/package.json` | Add Jest test script + devDependency |

---

## Change 1 — Type coercion fix in getUserById

**File**: `demo-bug-fix/src/controllers/userController.js`  
**Function**: `getUserById`  
**Location**: line 23 (the `users.find` call)

### Before
```js
  // BUG: req.params.id returns a string, but users array uses numeric IDs
  // Strict equality (===) comparison will always fail: "123" !== 123
  const user = users.find(u => u.id === userId);
```

### After
```js
  // FIX: Convert string param to Number so strict equality works correctly.
  // Number("123") === 123  → true  (user found)
  // Number("abc") === NaN → false (safe 404, no accidental match)
  const user = users.find(u => u.id === Number(userId));
```

**Why this works**: `Number("123")` produces the numeric literal `123`.
Strict equality `123 === 123` evaluates to `true`, so `Array.find` returns
the matching user object.  For invalid inputs such as `"abc"`,
`Number("abc")` produces `NaN`, and `NaN === NaN` is always `false` in
JavaScript — meaning the find returns `undefined` and the handler correctly
responds with 404.

---

## Change 2 — Add Jest to package.json

**File**: `demo-bug-fix/package.json`

### Before (scripts section)
```json
"scripts": {
  "start": "node server.js",
  "dev": "nodemon server.js"
}
```

### After (scripts section)
```json
"scripts": {
  "start": "node server.js",
  "dev": "nodemon server.js",
  "test": "jest --rootDir .. --testMatch '**/tests/**/*.test.js'"
}
```

### Added to devDependencies
```json
"jest": "^29.7.0"
```

**Why**: The project has no test runner configured.  Jest is the standard
choice for Node.js projects and is referenced by the unit-test-generator agent.

---

## Test Command

```bash
cd demo-bug-fix && npm test
```

Expected output: all tests in `tests/userController.test.js` pass.

---

## Acceptance Criteria

1. `curl http://localhost:3000/api/users/123` → `{"id":123,"name":"Alice Smith","email":"alice@example.com"}` HTTP 200
2. `curl http://localhost:3000/api/users/999` → `{"error":"User not found"}` HTTP 404
3. `curl http://localhost:3000/api/users/abc` → `{"error":"User not found"}` HTTP 404
4. `curl http://localhost:3000/api/users` → array of all 3 users HTTP 200
5. `npm test` — all tests pass, 0 failures

---

## References

- Verified research: `context/bugs/API-404/research/verified-research.md`
- Bug context: `demo-bug-fix/bugs/API-404/bug-context.md`
- Root-cause evidence: `demo-bug-fix/src/controllers/userController.js:23`

