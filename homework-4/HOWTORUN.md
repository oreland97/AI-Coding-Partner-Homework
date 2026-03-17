# How to Run — Homework 4

## Prerequisites

- Node.js ≥ 18
- npm ≥ 9
- An AI coding assistant that supports `.agent.md` files (e.g. GitHub Copilot in Agent mode, Cursor)

---

## 1 — Run the Demo Application

```bash
# From the homework-4 directory
cd demo-bug-fix
npm install
npm start
```

The server starts on **http://localhost:3000**.

### Verify the bug is fixed

```bash
# Should return user object (was 404 before fix)
curl http://localhost:3000/api/users/123

# Should return all users
curl http://localhost:3000/api/users

# Should return 404 — correct behaviour
curl http://localhost:3000/api/users/999

# Should return 404 — non-numeric id handled safely
curl http://localhost:3000/api/users/abc

# Health check
curl http://localhost:3000/health
```

---

## 2 — Run the Unit Tests

```bash
cd demo-bug-fix
npm test
```

Expected output:
```
Tests: 9 passed, 9 total
Time:  ~0.2 s
```

---

## 3 — Run the 4-Agent Pipeline

The pipeline uses `.agent.md` files under `agents/`. Open each agent file in
your AI assistant (GitHub Copilot Agent mode / Cursor Agent) and invoke it in
the order below.  Each agent reads its inputs and writes its output
automatically.

### Run order

```
Step 1  →  agents/research-verifier.agent.md
              Reads:  context/bugs/API-404/research/codebase-research.md
                      skills/research-quality-measurement.md
              Writes: context/bugs/API-404/research/verified-research.md

Step 2  →  agents/bug-implementer.agent.md
              Reads:  context/bugs/API-404/implementation-plan.md
                      context/bugs/API-404/research/verified-research.md
              Writes: context/bugs/API-404/fix-summary.md
                      (patches demo-bug-fix/src/controllers/userController.js)

Step 3a →  agents/security-verifier.agent.md          (parallel with Step 3b)
              Reads:  context/bugs/API-404/fix-summary.md + changed files
              Writes: context/bugs/API-404/security-report.md

Step 3b →  agents/unit-test-generator.agent.md        (parallel with Step 3a)
              Reads:  context/bugs/API-404/fix-summary.md
                      demo-bug-fix/src/controllers/userController.js
                      skills/unit-tests-FIRST.md
              Writes: tests/userController.test.js
                      context/bugs/API-404/test-report.md
```

### Prerequisites for the pipeline

- `context/bugs/API-404/research/codebase-research.md` must exist (raw research input)
- `context/bugs/API-404/implementation-plan.md` must exist (change plan)
- Agent 2 requires `verified-research.md` with `Overall Result: ✅ PASS`

### Stopping conditions

- If the Research Verifier rates quality as `POOR`, the pipeline stops — do not proceed to Bug Implementer.
- If the Bug Implementer's tests fail, the pipeline stops — security and test generation are not run.

---

## 4 — Review Agent Outputs

After running the pipeline, review these files:

| File | Description |
|------|-------------|
| `context/bugs/API-404/research/verified-research.md` | Research quality rating and claim verification |
| `context/bugs/API-404/fix-summary.md` | Applied changes with before/after diffs |
| `context/bugs/API-404/security-report.md` | Security findings with severities |
| `context/bugs/API-404/test-report.md` | Test results and FIRST compliance |

---

## File Layout Reference

```
homework-4/
├── agents/          ← agent definitions
├── skills/          ← reusable skill definitions
├── context/         ← pipeline context and outputs
├── demo-bug-fix/    ← the application under fix
│   ├── src/
│   ├── bugs/
│   └── package.json
└── tests/           ← unit tests
```

