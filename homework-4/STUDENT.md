# Student Information

**Name**: Andrii Orel  
**Course**: AI Coding Partner — Homework 4  
**Date**: March 17, 2026

---

## Homework Summary

Implemented a **4-agent pipeline** for automated bug fixing:

1. **Bug Research Verifier** — verifies codebase research using the Research Quality Measurement skill (EXCELLENT/GOOD/PARTIAL/POOR)
2. **Bug Implementer** — applies changes from the implementation plan and runs tests
3. **Security Verifier** — scans modified code for injection, secrets, validation gaps, and more
4. **Unit Test Generator** — generates FIRST-compliant Jest tests for changed functions

### Bug Fixed

`GET /api/users/:id` always returned 404 because `req.params.id` (string) was compared with `===` against numeric IDs. Fixed by wrapping with `Number()`.

### Results

- Research quality: **EXCELLENT ⭐⭐⭐⭐**
- Bug fix status: **✅ COMPLETE**
- Security verdict: **⚠️ REVIEW RECOMMENDED** (1 MEDIUM, 1 LOW, 2 INFO — no blockers)
- Tests: **9/9 passing**, all FIRST properties satisfied

