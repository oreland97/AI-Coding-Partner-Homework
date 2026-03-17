# Codebase Research — Bug API-404

**Bug title**: GET /api/users/:id returns 404 for valid user IDs  
**Researcher**: Bug Researcher agent  
**Date**: March 17, 2026

---

## Summary

The `GET /api/users/:id` endpoint always returns 404 even when the requested
user ID exists in the in-memory users array.  The root cause is a strict-
equality type mismatch: `req.params.id` returns a JavaScript **string**, but
each user's `id` field is stored as a JavaScript **number**.  The `===`
operator returns `false` for `"123" === 123`, so `Array.find` never matches.

---

## File Map

```
demo-bug-fix/
├── server.js                         — entry point, registers routes
├── src/
│   ├── routes/users.js               — route definitions
│   └── controllers/userController.js — business logic (BUG IS HERE)
└── package.json                      — dependencies
```

---

## Detailed Findings

### Finding 1 — Type mismatch in getUserById

**File**: `demo-bug-fix/src/controllers/userController.js`  
**Line**: 23  
**Function**: `getUserById`

**Buggy code** (lines 18-29):
```js
async function getUserById(req, res) {
  const userId = req.params.id;

  // BUG: req.params.id returns a string, but users array uses numeric IDs
  // Strict equality (===) comparison will always fail: "123" !== 123
  const user = users.find(u => u.id === userId);

  if (!user) {
    return res.status(404).json({ error: 'User not found' });
  }

  res.json(user);
}
```

**Root cause**: `req.params.id` is always a `string` (e.g. `"123"`).  The
in-memory `users` array (lines 7-11) stores IDs as `number` (`123`, `456`,
`789`).  The strict equality `u.id === userId` compares `number === string`,
which is always `false` in JavaScript regardless of the value.

**Evidence**: The comment on line 21 explicitly documents the bug:
```js
// BUG: req.params.id returns a string, but users array uses numeric IDs
// Strict equality (===) comparison will always fail: "123" !== 123
```

---

### Finding 2 — getAllUsers is unaffected

**File**: `demo-bug-fix/src/controllers/userController.js`  
**Lines**: 36-38

```js
async function getAllUsers(req, res) {
  res.json(users);
}
```

This function returns the entire `users` array without filtering, so no type
comparison occurs.  It works correctly (confirmed by bug report).

---

### Finding 3 — Route registration is correct

**File**: `demo-bug-fix/src/routes/users.js`  
**Lines**: 11-14

```js
router.get('/api/users', userController.getAllUsers);
router.get('/api/users/:id', userController.getUserById);
```

The route is registered correctly.  The `:id` parameter capture is standard
Express pattern and is not the source of the bug.

---

### Finding 4 — Mock data uses numeric IDs

**File**: `demo-bug-fix/src/controllers/userController.js`  
**Lines**: 7-11

```js
const users = [
  { id: 123, name: 'Alice Smith', email: 'alice@example.com' },
  { id: 456, name: 'Bob Johnson', email: 'bob@example.com' },
  { id: 789, name: 'Charlie Brown', email: 'charlie@example.com' }
];
```

IDs `123`, `456`, `789` are all `number` literals, confirming the mismatch
with the string received from `req.params.id`.

---

## Impact Assessment

| Endpoint | Impact |
|----------|--------|
| `GET /api/users` | ✅ Not affected |
| `GET /api/users/:id` | ❌ 100 % of requests return 404 |
| `GET /health` | ✅ Not affected |

**Affected users**: 100 % of clients calling the single-user endpoint.

---

## Proposed Fix

Convert the URL parameter to a number before comparison:

```js
// Before (buggy):
const user = users.find(u => u.id === userId);

// After (fixed):
const user = users.find(u => u.id === Number(userId));
```

`Number("123")` → `123`; strict equality `123 === 123` → `true`.

---

## References

- Bug report: `demo-bug-fix/bugs/API-404/bug-context.md`
- Express docs: `req.params` values are always strings

