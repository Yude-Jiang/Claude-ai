---
name: super-review
description: Perform a deep, multi-dimensional code review covering correctness, security, performance, maintainability, and test coverage. Use when the user wants a thorough review of a file, diff, or pull request before merging.
---

# Super Review

Conduct a comprehensive code review across five dimensions.

## Input

The user may provide:
- A file path or list of files
- A git diff (`git diff HEAD` or `git diff <branch>`)
- A PR description

If nothing is specified, review all files changed since the last commit:
```bash
git diff HEAD --name-only
```

## Review Dimensions

Analyze the code across each dimension and report findings with:
- **Severity**: `critical` / `major` / `minor` / `suggestion`
- **Location**: file + line number
- **Explanation**: what is wrong and why it matters
- **Recommendation**: concrete fix or improvement

### 1. Correctness
- Logic errors, off-by-one errors, null/undefined dereferences
- Incorrect algorithm or data structure choice
- Edge cases not handled (empty input, boundary values, concurrency)
- Incorrect error handling or swallowed exceptions

### 2. Security
- Injection vulnerabilities (SQL, command, XSS, path traversal)
- Insecure deserialization or unsafe eval usage
- Hardcoded secrets, credentials, or API keys
- Missing authentication/authorization checks
- Insecure defaults or missing input validation at system boundaries

### 3. Performance
- N+1 queries or unnecessary repeated computation
- Missing indexes or inefficient data access patterns
- Memory leaks or unbounded resource allocation
- Synchronous blocking calls where async would be appropriate
- Unnecessary copying of large data structures

### 4. Maintainability
- Functions/methods exceeding ~40 lines without clear justification
- Deeply nested conditionals (>3 levels) that could be flattened
- Magic numbers or strings that should be named constants
- Misleading variable or function names
- Dead code, commented-out code, or TODO items left in production paths

### 5. Test Coverage
- New logic paths with no corresponding tests
- Tests that don't assert meaningful behavior
- Missing edge case tests identified during correctness review

## Output Format

```
## Super Review — <file or scope>

### Summary
<1–3 sentence overview of the overall quality and main themes>

### Critical Issues
- [ ] **[CRITICAL]** `file.ts:42` — <explanation> → <recommendation>

### Major Issues
- [ ] **[MAJOR]** `file.ts:17` — <explanation> → <recommendation>

### Minor Issues / Suggestions
- [ ] **[MINOR]** `file.ts:88` — <explanation> → <recommendation>

### Positives
<Note any particularly well-written sections>
```

List issues in severity order within each section. If a dimension has no findings, omit it.
