---
name: super-debug
description: Systematically diagnose and fix a bug or unexpected behavior using a structured debugging workflow. Use when the user reports an error, unexpected output, or failing test and wants a methodical root-cause analysis rather than guessing.
---

# Super Debug

Diagnose a bug systematically from symptom to root cause to verified fix.

## Phase 1 — Understand the Symptom

Ask the user (or infer from context) the following if not already provided:
1. **What behavior is observed?** (error message, wrong output, crash, hang)
2. **What behavior is expected?**
3. **When did it start?** (after a specific change, always, intermittently)
4. **How is it reproduced?** (steps, command, test case)

Capture any error output, stack traces, or logs verbatim.

## Phase 2 — Gather Context

Read the relevant code:
- Identify the entry point of the failing code path.
- Trace the execution flow from entry point to the failure site.
- Note all inputs, state, and dependencies involved.

Run diagnostic commands relevant to the stack:
```bash
# Example: for a failing test
<test-runner> --verbose <test-name>

# Example: capture full stack trace
<runtime> --stack-trace-limit=50 <script>
```

## Phase 3 — Hypothesize

Generate up to **3 ranked hypotheses** for the root cause:

| # | Hypothesis | Evidence for | Evidence against |
|---|-----------|-------------|-----------------|
| 1 | ... | ... | ... |
| 2 | ... | ... | ... |
| 3 | ... | ... | ... |

Start with the most likely cause based on available evidence.

## Phase 4 — Verify

For each hypothesis (most likely first), design a targeted test:
- Add a temporary log statement, assertion, or breakpoint
- Write a minimal reproduction case that isolates the suspect code
- Check assumptions about input values, types, or object shape

Eliminate hypotheses with evidence. Stop when one is confirmed.

## Phase 5 — Fix

Apply the minimal correct fix:
- Change only what is necessary to address the root cause
- Do not refactor surrounding code unless directly relevant
- Add a regression test that would have caught the bug

## Phase 6 — Verify the Fix

1. Re-run the original reproduction steps — confirm the bug is gone.
2. Run the full test suite to check for regressions:
```bash
<test-runner> <test-suite>
```
3. Review the fix once more for correctness and edge cases.

## Output Summary

```
## Debug Report

**Root Cause:** <one-sentence description>

**Fix Applied:** <file>:<line> — <description of change>

**Regression Test:** <test file and test name added>

**Verification:** All tests passing ✓
```
