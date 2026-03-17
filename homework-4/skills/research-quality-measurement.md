# Skill: Research Quality Measurement

## Purpose

This skill defines a standardised framework for rating the quality of codebase
research produced by the Bug Researcher agent.  The Bug Research Verifier MUST
use these levels when writing the `Research Quality Assessment` section of
`verified-research.md`.

---

## Quality Levels

### ⭐⭐⭐⭐ EXCELLENT
**Label**: `EXCELLENT`

**Criteria** (all must be met):
- Every file path cited in the research exists in the repository.
- Every line reference (file:line) points to code that matches the quoted
  snippet exactly (character-for-character, ignoring trailing whitespace).
- Root cause is identified at the correct language/runtime level (e.g.,
  type-coercion, off-by-one, null dereference).
- Impact assessment covers all affected endpoints / callers.
- No false claims or unsubstantiated conclusions.
- Research is complete enough for an implementer to act without further
  investigation.

**Example summary phrase**: *"All references verified; root cause fully
explained; impact fully scoped."*

---

### ⭐⭐⭐ GOOD
**Label**: `GOOD`

**Criteria** (all must be met):
- All file paths exist.
- ≥ 90 % of line references are correct; minor off-by-one errors (± 1 line)
  are acceptable.
- Root cause is correctly identified, even if the explanation is incomplete.
- At least one affected endpoint is listed.
- No materially false claims.

**Example summary phrase**: *"Core findings accurate; minor line-reference
drift; implementer can proceed with low risk."*

---

### ⭐⭐ PARTIAL
**Label**: `PARTIAL`

**Criteria**:
- Some file paths exist, but ≥ 1 path is missing or incorrect.
- OR ≥ 25 % of line references are wrong (off by more than ± 1 line, or
  pointing to unrelated code).
- OR root cause is partially correct but misses an important detail (e.g.,
  identifies the wrong layer of the stack).
- Impact assessment is incomplete.

**Example summary phrase**: *"Research identifies the problem area but
contains inaccuracies that require manual verification before implementation."*

---

### ⭐ POOR
**Label**: `POOR`

**Criteria**:
- Majority of file paths do not exist in the repository.
- OR root cause is wrong or absent.
- OR research contains materially false statements about the codebase.
- Implementer cannot act on this research without re-doing it.

**Example summary phrase**: *"Research is unreliable; a full re-investigation
is required before implementation can proceed."*

---

## How to Apply This Skill

1. For **each claim** in `codebase-research.md`, open the referenced file and
   line and compare the quoted snippet.
2. Mark each claim as `✅ VERIFIED`, `⚠️ MINOR DRIFT`, or `❌ INCORRECT`.
3. Count totals.
4. Map the result to one of the four levels above using the criteria table.
5. Write the chosen level (label + star rating) prominently in the
   **Research Quality Assessment** section of `verified-research.md`.

---

## Reporting Template (copy into verified-research.md)

```
## Research Quality Assessment

**Overall Quality**: [LABEL] [STARS]

**Reasoning**:
- Total claims checked: X
- ✅ Verified: X
- ⚠️ Minor drift: X
- ❌ Incorrect: X

[One paragraph explaining how the counts map to the chosen level and any
notable discrepancies.]
```

