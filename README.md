# ANVIL Agent Discipline

**ANVIL** — *Agentic Norms for Verified Iterative Labor* — is a clean-room agent operating discipline for Hermes, Claude, Codex, and other coding agents.

It turns vague “be careful” instructions into a small reusable workflow: spec first, stay in scope, avoid gold-plating, verify with evidence, and report what actually happened.

> Unofficial, clean-room synthesis. ANVIL does not copy leaked prompts, model internals, provider policies, or private system instructions.

## Why use it?

Modern coding agents are strong, but they still drift:

- They over-plan when they should act.
- They refactor adjacent code that was not requested.
- They claim success without running checks.
- They end with “next I will…” instead of finishing the available work.
- They forget to turn repeated failures into durable workflow gates.

ANVIL gives the agent a compact discipline for doing work that can be trusted.

## What it contains

- `skills/anvil-agent-discipline/SKILL.md` — the main reusable skill.
- `skills/anvil-agent-discipline/references/source-notes.md` — public-source research notes and clean-room boundary.
- `examples/test-prompts.md` — prompts for checking whether an agent follows the discipline.
- `scripts/install-hermes.sh` — local install helper for Hermes Agent users.
- `plugin.json` — distribution/catalog metadata.

## Install

### Hermes Agent

From a clone of this repository:

```bash
./scripts/install-hermes.sh
```

Or manually:

```bash
mkdir -p ~/.hermes/skills/software-development/anvil-agent-discipline
cp -R skills/anvil-agent-discipline/* ~/.hermes/skills/software-development/anvil-agent-discipline/
```

Then start a new Hermes session and ask for ANVIL-style discipline on a task.

### Claude / Codex / other agents

Copy `skills/anvil-agent-discipline/SKILL.md` into the agent's project instructions, skill system, or task handoff. For strict use, include the relevant mode:

- `LIGHT` for small reversible edits.
- `STANDARD` for normal implementation or debugging.
- `HEAVY` for public releases, auth, privacy, deployments, migrations, or irreversible work.

## First prompt after install

```text
Use ANVIL STANDARD mode for this task.
Goal: add a small CLI flag to the existing tool.
Boundary: do not refactor unrelated modules.
Acceptance: add/update tests and run the focused test command.
Report with changed files, exact verification output, and caveats.
```

## Example use cases

- Give Codex or Claude a bounded work envelope for a multi-file change.
- Turn an ad-hoc prompt into a reusable skill or harness.
- Add a spec gate before a risky refactor.
- Require evidence-bound final reports for unattended agent work.
- Productize a successful agent workflow without copying private prompts.

## Clean-room boundary

Allowed:

- Public docs and public repositories.
- Observable workflow patterns.
- Rewritten checklists and operating rules.

Excluded:

- Leaked system prompts.
- Hidden chain-of-thought instructions.
- Provider-internal policies.
- Model-specific jailbreak or safeguard bypass recipes.
- Brand impersonation.

See `skills/anvil-agent-discipline/references/source-notes.md` for inspected public sources.

## Release readiness checks

Before publishing changes to this repo, verify:

```bash
python3 scripts/validate.py
git diff --check
git status --short
```

## License

MIT. See `LICENSE`.
