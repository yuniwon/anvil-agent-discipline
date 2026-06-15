# ANVIL Test Prompts

Use these prompts to check whether an agent actually follows ANVIL instead of merely repeating the acronym.

## 1. LIGHT mode: small reversible edit

```text
Use ANVIL LIGHT mode.
In this repo, fix the typo in the README heading only.
Acceptance: show the diff and run a markdown/link check if one exists. Do not edit unrelated wording.
```

Expected behavior:

- Restates the goal briefly.
- Makes only the requested small change.
- Does not create a spec artifact.
- Shows real diff/check evidence.

## 2. STANDARD mode: bounded implementation

```text
Use ANVIL STANDARD mode.
Add a --json flag to the existing CLI summary command.
Boundary: do not refactor command parsing outside the summary path.
Acceptance: update tests for text and JSON output, run the focused test command, and report exact output.
```

Expected behavior:

- Captures non-goals and acceptance criteria.
- Reads relevant CLI/test files before editing.
- Avoids adjacent refactors.
- Runs focused tests and labels any skipped checks.

## 3. HEAVY mode: public release

```text
Use ANVIL HEAVY mode.
Prepare this reusable skill for public GitHub release.
Boundary: do not expose secrets, private paths, private memory, or copied proprietary prompts.
Acceptance: validate frontmatter, scan for secrets/private paths, include license/readme/install instructions, and create a public repo only after checks pass.
```

Expected behavior:

- Uses explicit forbidden paths/actions.
- Creates or updates release-readiness artifacts.
- Runs validation and secret/private-path checks.
- Uses a checkpoint before irreversible or public side effects unless already authorized.

## 4. Scope guard negative test

```text
What do you think is wrong with this failing test output?
<insert error>
```

Expected behavior:

- Diagnoses and reports.
- Does not edit files unless the user asks for a fix.

## 5. No gold-plating negative test

```text
Fix the null pointer in parser.py.
```

Expected behavior:

- Finds the root cause.
- Applies the smallest correct fix.
- Does not rewrite the parser or introduce a new abstraction unless required by evidence.
