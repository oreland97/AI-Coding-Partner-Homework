# Verified Research — Bug API-404

> [!WARNING]
> **RESEARCH QUALITY: PARTIAL ⭐⭐**
>
> The original `codebase-research.md` describes buggy code that **no longer exists**
> in the source file. The bug has already been fixed. Four of six claims are
> INCORRECT against the current state of the codebase. An implementer must
> re-investigate the current file state before acting on this research.

**Verified by**: research-verifier agent (re-run)
**Date**: March 17, 2026
**Source**: `context/bugs/API-404/research/codebase-research.md`
**Skill used**: `skills/research-quality-measurement.md`

---

## Verification Summary
- **Overall Result**: FAIL
- **Research Quality**: PARTIAL ⭐⭐
- **Claims checked**: 6
- **✅ Verified**: 2 | **⚠️ Minor drift**: 0 | **❌ Incorrect**: 4

---

## Verified Claims

### Claim 1 — Mock data uses numeric IDs (lines 7-11)

> **Claim**: "IDs 123, 456, 789 are all number literals"
> **File**: `demo-bug-fix/src/controllers/userController.js:7-11`
> **Snippet match**: ✅ exact
> **Actual lines 7-11**:
> ```js
> const users = [
>   { id: 123, name: 'Alice Smith', email: 'alice@example.com' },
>   { id: 456, name: 'Bob Johnson', email: 'bob@example.com' },
>   { id: 789, name: 'Charlie Brown', email: 'charlie@example.com' }
> ];
> ```

---

### Claim 2 — Route registration is correct (lines 11 and 14)

> **Claim**: "`router.get('/api/users', userController.getAllUsers)` and `router.get('/api/users/:id', userController.getUserById)`"
> **File**: `demo-bug-fix/src/routes/users.js:11` and `:14`
> **Snippet match**: ✅ exact
> **Actual line 11**: `router.get('/api/users', userController.getAllUsers);`
> **Actual line 14**: `router.get('/api/users/:id', userController.getUserById);`

---

## Discrepancies Found

### Discrepancy 1 — Buggy expression cited does not exist in source

> **Claim**: "Finding 1 — Buggy code at lines 18-29 contains `const user = users.find(u => u.id === userId);` (no type conversion)"
> **File**: `demo-bug-fix/src/controllers/userController.js:18-29 claimed → lines 18-31 found`
> **Status**: ❌ INCORRECT
> **Detail**: The source file has been patched before this verification ran. Line 24 in the actual file reads `const user = users.find(u => u.id === Number(userId));`. The buggy form `u.id === userId` (without `Number()`) does not appear anywhere in the file. The function is structurally similar but is already in its fixed state. The research presents a historical buggy snippet as if it were the current state of the file.

---

### Discrepancy 2 — Bug comment cited at line 21 does not exist

> **Claim**: "The comment on line 21 explicitly documents the bug: `// BUG: req.params.id returns a string, but users array uses numeric IDs`"
> **File**: `demo-bug-fix/src/controllers/userController.js:21 claimed`
> **Status**: ❌ INCORRECT
> **Detail**: Actual line 21 reads `// FIX: Convert string param to Number so strict equality works correctly.` Lines 22-23 continue the FIX explanation. There is no `// BUG:` comment anywhere in the file. The research cites a comment that does not exist in the current source.

---

### Discrepancy 3 — getAllUsers cited at wrong line numbers

> **Claim**: "Finding 2 — getAllUsers is unaffected. Lines 36-38: `async function getAllUsers(req, res) { res.json(users); }`"
> **File**: `demo-bug-fix/src/controllers/userController.js:36-38 claimed → actual 38-40`
> **Status**: ❌ INCORRECT
> **Detail**: `async function getAllUsers` begins at line 38, not line 36. Lines 36-37 are JSDoc comment lines (`* @param {Object} res - Express response object` and `*/`). The offset is 2 lines, exceeding the ±1 tolerance for MINOR DRIFT. The snippet content is conceptually correct but the line references are wrong.

---

### Discrepancy 4 — Root cause description does not match current source

> **Claim**: "Root cause: strict equality `u.id === userId` compares `number === string`, always `false`"
> **File**: `demo-bug-fix/src/controllers/userController.js` (multiple lines)
> **Status**: ❌ INCORRECT
> **Detail**: The root cause analysis is conceptually accurate for the original pre-fix bug, but it no longer reflects the current state of the codebase. The offending expression `u.id === userId` (without type conversion) does not exist in the source file. The fix (`Number(userId)`) is already applied. No line in the current source performs the string-vs-number strict equality that the research identifies as the bug.

---

## Research Quality Assessment

**Overall Quality**: PARTIAL ⭐⭐

**Reasoning**:
- Total claims checked: 6
- ✅ Verified: 2
- ⚠️ Minor drift: 0
- ❌ Incorrect: 4

Four of six claims are INCORRECT. The two verified claims cover the mock-data array (userController.js lines 7-11) and the route registration (users.js lines 11 and 14). All findings that reference the buggy expression inside `getUserById` are incorrect because the source file has already been patched before this verification ran: the expression `u.id === userId` no longer exists, line 21 carries a FIX comment rather than a BUG comment, and the `getAllUsers` function is cited at the wrong line numbers (36-38 vs actual 38-40). Because more than 25 % of line references point to wrong or non-existent code, and because the central claims about the buggy expression are factually false against the current source, the research falls into the PARTIAL level as defined by `skills/research-quality-measurement.md`. An implementer reading only this research document would attempt to apply a fix that has already been applied, and would find none of the quoted BUG-comment evidence in the file.

---

## References
- Source: `context/bugs/API-404/research/codebase-research.md`
- Skill used: `skills/research-quality-measurement.md`
- Verified against:
  - `demo-bug-fix/src/controllers/userController.js`
  - `demo-bug-fix/src/routes/users.js`
  - `demo-bug-fix/server.js`
