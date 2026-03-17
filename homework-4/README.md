# Homework 4 — 4-Agent Pipeline

## Overview

This homework implements a **4-agent pipeline** for automated bug fixing, security review, and test generation. The pipeline takes a bug report through research verification, implementation, security scanning, and unit test generation — all driven by specialised AI agents.

```
Bug Research Verifier → Bug Implementer → Security Verifier
                                        ↘ Unit Test Generator
```

### The Bug Fixed

**API-404**: `GET /api/users/:id` always returned 404 for valid IDs.  
**Root cause**: `req.params.id` is a JavaScript `string`; the `users` array stores `id` as a `number`. Strict equality (`===`) always returned `false`.  
**Fix**: Wrap the param in `Number()` before comparison — `users.find(u => u.id === Number(userId))`.

---

## Project Structure

```
homework-4/
├── README.md                          ← this file
├── HOWTORUN.md                        ← how to run the app and the pipeline
├── STUDENT.md                         ← student information
├── agents/
│   ├── research-verifier.agent.md     ← Task 1: verifies codebase research
│   ├── bug-implementer.agent.md       ← Task 2: applies fixes from plan
│   ├── security-verifier.agent.md     ← Task 3: security scan of changed code
│   └── unit-test-generator.agent.md   ← Task 4: generates FIRST-compliant tests
├── skills/
│   ├── research-quality-measurement.md ← quality levels: EXCELLENT/GOOD/PARTIAL/POOR
│   └── unit-tests-FIRST.md            ← FIRST principles for unit tests
├── context/bugs/API-404/
│   ├── bug-context.md                 ← (in demo-bug-fix/bugs/API-404/)
│   ├── research/
│   │   ├── codebase-research.md       ← raw research (Bug Researcher output)
│   │   └── verified-research.md       ← verified research (Agent 1 output)
│   ├── implementation-plan.md         ← change plan (Bug Planner output)
│   ├── fix-summary.md                 ← changes applied (Agent 2 output)
│   ├── security-report.md             ← security findings (Agent 3 output)
│   └── test-report.md                 ← test results (Agent 4 output)
├── demo-bug-fix/                      ← the application with all fixes applied
│   ├── server.js
│   ├── package.json
│   ├── bugs/API-404/bug-context.md
│   └── src/
│       ├── controllers/userController.js
│       └── routes/users.js
├── tests/
│   └── userController.test.js         ← Jest tests (9 tests, all passing)
└── docs/screenshots/                  ← pipeline run screenshots
```

---

## Agents

| # | Agent | File | Output |
|---|-------|------|--------|
| 1 | Bug Research Verifier | `agents/research-verifier.agent.md` | `verified-research.md` |
| 2 | Bug Implementer | `agents/bug-implementer.agent.md` | `fix-summary.md` |
| 3 | Security Verifier | `agents/security-verifier.agent.md` | `security-report.md` |
| 4 | Unit Test Generator | `agents/unit-test-generator.agent.md` | `test-report.md` + test file |

## Skills

| Skill | Used by | Purpose |
|-------|---------|---------|
| `skills/research-quality-measurement.md` | Agent 1 | Defines EXCELLENT/GOOD/PARTIAL/POOR rating levels |
| `skills/unit-tests-FIRST.md` | Agent 4 | Defines Fast/Independent/Repeatable/Self-validating/Timely |

---

## Pipeline Results

| Stage | Result |
|-------|--------|
| Research verification | ✅ PASS — Research Quality: EXCELLENT ⭐⭐⭐⭐ |
| Bug implementation | ✅ COMPLETE — fix applied, all tests pass |
| Security review | ⚠️ REVIEW RECOMMENDED — 1 MEDIUM, 1 LOW, 2 INFO (no CRITICAL/HIGH) |
| Unit tests | ✅ 9/9 passing — all FIRST properties satisfied |

---

## Running the App

```bash
cd demo-bug-fix
npm install
npm start
# Server runs on http://localhost:3000

# Test endpoints:
curl http://localhost:3000/api/users        # all users
curl http://localhost:3000/api/users/123    # Alice Smith (was broken before fix)
curl http://localhost:3000/api/users/999    # 404 — user not found
curl http://localhost:3000/api/users/abc    # 404 — non-numeric id
curl http://localhost:3000/health           # health check
```

## Running Tests

```bash
cd demo-bug-fix
npm test
# Expected: 9 passed, 0 failed, ~0.2 s
```

See `HOWTORUN.md` for full pipeline execution instructions.

