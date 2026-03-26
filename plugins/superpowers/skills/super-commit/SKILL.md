---
name: super-commit
description: Generate a detailed, conventional commit for staged changes. Use when the user wants to commit their work with a well-structured message that follows Conventional Commits format and includes a thorough summary of what changed and why.
---

# Super Commit

Create a high-quality conventional commit for the current staged changes.

## Steps

1. Run `git diff --staged` to review all staged changes in full.
2. Run `git status` to confirm what files are staged.
3. Run `git log --oneline -10` to match the repository's existing commit style.
4. Analyze the diff to determine:
   - The change **type**: `feat`, `fix`, `refactor`, `docs`, `test`, `chore`, `perf`, `ci`, or `build`
   - The **scope** (optional): the module, component, or area affected
   - A concise **subject** line (≤72 chars, imperative mood, no trailing period)
   - A **body** that explains *what* changed and *why* (not *how*)
   - Any **breaking changes** (prefix body with `BREAKING CHANGE:` if applicable)
   - Relevant **issue/ticket references** to close (e.g., `Closes #42`)
5. Create the commit using a HEREDOC to preserve formatting:

```bash
git commit -m "$(cat <<'EOF'
type(scope): subject line

Body paragraph explaining the motivation and what changed at a
high level. Wrap at 72 characters.

Closes #<issue>
EOF
)"
```

## Commit Message Rules

- Subject line: `<type>(<scope>): <imperative verb> <what>`
- Blank line between subject and body
- Body lines wrapped at 72 characters
- Use present tense in the subject ("add feature" not "added feature")
- Do not end the subject with a period

## After Committing

- Run `git log --oneline -3` to confirm the commit looks correct.
- Report the commit hash and full message to the user.
