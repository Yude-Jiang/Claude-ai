---
name: super-refactor
description: Perform a safe, incremental refactoring of a function, module, or component with a clear rollback strategy and test verification at each step. Use when the user wants to improve code structure without changing behavior.
---

# Super Refactor

Refactor code safely using small, verified steps.

## Guiding Principle

**Behavior must not change.** Each refactoring step is complete only when all existing tests still pass. If tests don't exist for the code being refactored, write them first.

## Phase 1 — Assess

Read the target code and identify:
- What is the code doing? (summarize in plain language)
- What is the specific problem? (e.g., too long, duplication, unclear naming, mixed concerns)
- What refactoring pattern applies? (see patterns below)
- What is the risk level? (how widely is this code used?)

Run a usage search to understand impact:
```bash
# Find all callers
grep -rn "<function-or-symbol-name>" --include="*.{ts,js,py,go,rb}" .
```

## Phase 2 — Establish a Safety Net

If the target code lacks tests, write characterization tests first:
- Cover the current (possibly buggy) behavior exactly as-is
- Cover main input variations and edge cases
- Run them to confirm they pass before any changes

## Phase 3 — Plan the Steps

Break the refactoring into **atomic steps**, each of which:
- Makes exactly one logical change
- Leaves the code in a compilable, passing state

Example step sequence for "extract function":
1. Identify the block to extract
2. Add the new function with the extracted code, calling it from the original location
3. Verify tests pass
4. Remove the inlined copy

## Phase 4 — Execute (one step at a time)

For each step:
1. Make the change
2. Run the tests: `<test-runner> <relevant-suite>`
3. Confirm passing before proceeding
4. If tests fail: revert the step and re-examine the hypothesis

## Refactoring Patterns Reference

| Problem | Pattern |
|---------|---------|
| Function >40 lines | Extract Function |
| Duplicated logic | Extract common helper |
| Long parameter list | Introduce Parameter Object |
| Nested conditionals | Replace with guard clauses / early return |
| Magic numbers/strings | Extract Named Constant |
| Mixed concerns in one class | Split into separate classes/modules |
| Primitive obsession | Introduce Value Object |
| Feature envy | Move Method to the class it uses most |

## Phase 5 — Final Verification

After all steps:
1. Run the full test suite
2. Review the diff with `git diff` — confirm no behavior change is visible
3. Check that all callers still work as expected

## Output Summary

```
## Refactor Report

**Target:** <file>:<function or class>
**Problem:** <what was wrong>
**Pattern applied:** <name of refactoring>
**Steps taken:** <N> atomic steps
**Tests:** all passing ✓

**Before:** <brief description or line count>
**After:** <brief description or line count>
```
