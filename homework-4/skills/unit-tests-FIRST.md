# Skill: Unit Tests — FIRST Principles

## Purpose

This skill defines the **FIRST** principles for writing high-quality unit tests.
The Unit Test Generator agent MUST evaluate every generated test against these
five properties before considering the test suite complete.

---

## The FIRST Principles

### F — Fast
**Definition**: Each test must execute in milliseconds.  The full suite must
complete in under 5 seconds on a developer laptop.

**Requirements**:
- No real network calls (mock HTTP clients, fetch, axios).
- No real database connections (use in-memory structures or mocks).
- No `setTimeout` / `sleep` unless unavoidable, and then use fake timers.
- No file-system I/O beyond reading test fixtures already on disk.

**Verification**: Run `npm test` and confirm total time < 5 s.

---

### I — Independent
**Definition**: Tests must not depend on each other's execution order or shared
mutable state.

**Requirements**:
- Each test sets up its own inputs (`Arrange` step).
- No global variables mutated by one test and read by another.
- `beforeEach` / `afterEach` reset shared fixtures to a known state.
- Tests pass whether run individually (`--testNamePattern`) or as a suite.

**Verification**: Run a single test in isolation and confirm it still passes.

---

### R — Repeatable
**Definition**: Running the same test N times must always produce the same
result, in any environment (CI, local, Docker).

**Requirements**:
- No dependency on system clock (`Date.now()`) — inject a fixed date or mock.
- No dependency on random values — seed or mock `Math.random()`.
- No dependency on environment variables that differ between machines — use
  `.env.test` or inject via test setup.
- No dependency on external services.

**Verification**: Run the suite three times in a row; all three results must
be identical.

---

### S — Self-validating
**Definition**: Tests must produce an unambiguous PASS or FAIL result — no
human inspection of logs or output required.

**Requirements**:
- Use `expect(...)` assertions; never rely on `console.log` for correctness.
- Assert both the happy-path result AND the error-path behaviour.
- Each test must have at least one assertion (fail if no assertions are made).
- Use descriptive assertion messages for clarity on failure.

**Verification**: A failing assertion must cause `npm test` to exit non-zero.

---

### T — Timely
**Definition**: Tests must be written at the same time as (or immediately
after) the production code they cover — not as an afterthought.

**Requirements**:
- Tests are written for every new or changed function in the same PR/commit.
- Each bug fix is accompanied by a regression test that would have caught the
  original bug.
- Test files live next to the source they test (or in the project `tests/`
  folder) and are committed together.

**Verification**: The commit that fixes the bug also contains the new tests.

---

## FIRST Checklist (copy into test-report.md)

```
### FIRST Compliance Checklist

| Property       | Status | Notes |
|----------------|--------|-------|
| Fast           | ✅/❌  |       |
| Independent    | ✅/❌  |       |
| Repeatable     | ✅/❌  |       |
| Self-validating| ✅/❌  |       |
| Timely         | ✅/❌  |       |
```

All five properties must be `✅` before the test suite is considered complete.

---

## Anti-patterns to Avoid

| Anti-pattern | Violates |
|---|---|
| `setTimeout(done, 2000)` in test body | Fast |
| `let result; test1 sets it; test2 reads it` | Independent |
| `new Date()` called without mocking | Repeatable |
| `console.log(result)` with no `expect` | Self-validating |
| Tests written weeks after the fix | Timely |

