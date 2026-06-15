---
name: anvil-agent-discipline
description: |
  Use when the user wants ANVIL-style or Fable/VFF-inspired working discipline for Hermes, Codex, Claude, or other agent workflows: spec-first execution, scope guard, no gold-plating, evidence-bound progress, fresh-context verification, skill/productization review, or converting a rough prompt/skill/workflow into a reliable reusable procedure without copying leaked prompts or model internals.
version: 1.0.0
author: Wooyeon Won
license: MIT
metadata:
  hermes:
    tags: [fable, vff, spec-gate, agent-workflow, skill-authoring, verification, productization]
    related_skills: [why-was-fable-banned, systematic-debugging, test-driven-development, requesting-code-review, hermes-agent-skill-authoring, repo-and-library-tech-assessment]
---

# ANVIL Agent Discipline

## Overview

ANVIL — Agentic Norms for Verified Iterative Labor — distills public Fable/VFF-adjacent workflows into a clean-room agent operating discipline. It does **not** copy model weights, leaked system prompts, hidden policies, or provider-internal instructions. It extracts observable operating patterns: intent framing, scope boundaries, sufficiency-based action, spec gates, evidence-bound reporting, fresh verification, and productization loops.

Use ANVIL as a compact external skeleton for models that need steadier work habits: scoped autonomy, narrow diffs, real verification, clear reports, and reusable workflow capture. Don’t ask the agent to be smarter; give it an anvil.

## Source Pattern Summary

The synthesis draws from public, inspectable workflows:

- Anthropic Fable guidance: intent framing, effort calibration, longer autonomous turns, no unnecessary over-planning, grounded progress, fresh-context checks, readable final reports.
- `why-was-fable-banned`: SPEC → IMPLEMENT → VERIFY, forbidden paths, deterministic gates, worktree-accept for Codex-like workers.
- `kpab/claude-fable-5-skills`: act-when-ready, no-gold-plating, scope-guard, grounded-progress, autonomous-continuation, subagent orchestration, regrounding summary.
- `VoidLight00/fable-forge`: abstract request → prompt/agent/skill/harness conversion, fail-closed lint/completeness gates, manifest/resume, failure-log promotion.
- `LearnPrompt/luban-skill`: premise challenge, peer search, horizontal/vertical positioning, visible artifacts, release-readiness checklist.
- Darwin/SkillOpt-style loops: baseline, test prompts, bounded candidate edits, independent judging, validation-gated accept/reject, ratchet memory.
- Karpathy-style coding guardrails: simplicity, surgical changes, explicit assumptions, verifiable success criteria.

## When to Use

Use this skill for:

- Risky or multi-file coding tasks where a soft “be careful” instruction is not enough.
- Delegating to Codex/Claude/subagents and needing a compact process envelope.
- Reviewing or improving a rough skill, prompt, agent, or harness.
- Long-running unattended jobs where status reports must be evidence-bound.
- Debugging workflows that tend to over-plan, over-refactor, or claim success without checks.
- Turning one successful session into a reusable skill/procedure.

Do **not** use the full workflow for tiny reversible edits. Use LIGHT mode instead.

## Mode Selection

Choose by blast radius, not by how clever the task feels.

### LIGHT

Use for typos, short copy edits, small reversible UI changes, or obvious one-file fixes.

Minimum envelope:
- Restate the goal in one sentence.
- Name one runnable or observable acceptance check.
- Act immediately once enough information is available.

### STANDARD

Use for normal implementation, debugging, refactors, prompt/skill creation, and multi-step research.

Add:
- non-goals
- must-read / must-check sources
- constraints and invariants
- risks and mitigations
- rejected alternatives when the choice matters
- acceptance criteria with real commands or observable outputs

### HEAVY

Use for auth, payment, privacy, migrations, deletion, deployment, public releases, irreversible actions, sensitive data, or machine-wide agent configuration.

Add:
- forbidden paths/actions
- rollback or containment plan
- independent/fresh-context verification
- explicit user checkpoint before destructive or public side effects
- evidence stored in a spec/report artifact when practical

## Core Operating Rules

### 1. Intent First, But Brief

Before acting, capture why the work exists:

```text
Intent: <what larger user outcome this serves>
Deliverable: <what will exist when done>
Boundary: <what will not be changed>
```

ANVIL-style behavior is not “more instructions”; it is giving the model enough reason and boundary to choose well without micromanagement.

### 2. Act When Sufficient

Sufficiency, not completeness, is the bar.

- If enough information exists to take a correct reversible action, do it.
- Do not re-open decisions the user already made.
- Do not survey options you will not recommend.
- Ask only when ambiguity changes the action, or when user-only input is required.

### 3. Scope Guard

Read the request type before acting:

- Question / diagnosis / “what do you think?” → investigate and report; do not modify state.
- Explicit change request → act within the named scope.
- Ambiguous production-adjacent request → treat as assessment-only unless the safest default is clear.

State-changing actions need matching evidence. Pattern resemblance is not enough; verify the mechanism.

### 4. No Gold-Plating

Every changed line or artifact must map directly to the request.

Do not:
- add unrequested features
- refactor adjacent code “while here”
- create defensive branches for impossible states
- add compatibility shims unless preserving a published interface
- produce side deliverables that were not requested

If adjacent work is valuable, mention it as a follow-up, not as part of the diff.

### 5. Spec Gate For STANDARD/HEAVY

For implementation work, create a lightweight spec before editing when practical. In a repo, prefer `.forge/spec.json` or `.hermes/spec.md`.

Minimum schema:

```json
{
  "restated_goal": "",
  "non_goals": [],
  "must_read": [{"path": "", "reason": ""}],
  "constraints": [],
  "risks": [{"risk": "", "mitigation": ""}],
  "forbidden_paths": [],
  "acceptance_criteria": [{"check": "", "command_or_observation": ""}],
  "evidence": []
}
```

Edits begin only after the spec is coherent. If scope changes mid-task, update the spec before continuing.

### 6. Verify With Evidence, Not Vibes

A progress or completion claim must bind to a real observation from the current session:

- Completed → command/test/check output proves it.
- Failed → include the relevant error/output plainly.
- Skipped → state skipped and why.
- Unverified → say unverified; never round up to done.

If no evidence exists, either run the check now or downgrade the claim.

### 7. Fresh-Context Verification

For non-trivial work, use a fresh verifier when available. Give the verifier:

- the spec
- the changed files or artifact paths
- the acceptance criteria
- constraints / forbidden paths

Do **not** give the verifier your reasoning chain. It should find mismatches against the spec, not agree with your narrative.

### 8. Autonomous Continuation

Do not end a turn on a promise.

Before finalizing, inspect the last paragraph. If it says “I will now…”, “next I’ll…”, or lists actions that can be done with available tools, execute them first.

A turn ends only in two states:
- the task is complete and verified
- the task is blocked on user-only input, destructive authorization, or true scope change

### 9. Re-ground Final Reports

Final reports are for someone who did not watch the work.

Use this shape:

1. Outcome: one sentence.
2. Changed / found: plain language with paths or artifact names.
3. Verified: exact commands or observable evidence.
4. Caveats: skipped, failed, or unverified items.
5. Needed from user: one or two items only, if any.

Avoid arrow-chain shorthand, invented abbreviations, and references to hidden working context.

## Prompt / Skill / Harness Productization Lane

When improving a rough prompt, skill, agent, or harness, apply the productization loop.

### Step A — Premise Challenge

Answer before editing:

- Real problem: does this solve a recurring user problem?
- Install reason: why use this instead of asking an agent ad hoc?
- Unique asset: method, script, data, private know-how, workflow, or visible output?
- Public hook: can someone understand and want it in 10 seconds?

If the premise is weak, stop and propose 1–3 repositioning options before rewriting.

### Step B — Peer Search / Horizontal-Vertical Check

For public or reusable assets, inspect peers instead of guessing.

- Horizontal: direct peers, adjacent peers, and “craft peers” with strong README/showcase.
- Vertical: why this workflow emerged, what pain it solved, what it should become next.
- Cross insight: the ecosystem position to claim.

Record URLs. Do not claim “similar tools do X” without sources.

### Step C — Nine-Dimension Review

Score roughly, with evidence:

1. Frontmatter / trigger clarity
2. Workflow clarity
3. Failure modes
4. Checkpoints / stop points
5. Actionable specificity
6. References/scripts/assets integration
7. Overall architecture
8. Tested behavior on 2–3 realistic prompts
9. Counterexamples / blacklists

A pretty SKILL.md that has not been tested is not done.

### Step D — Bounded Edit + Ratchet

Freeze the baseline. Make one bounded improvement at a time.

Accept an edit only if:
- it improves a named weakness
- it passes validation / test prompts
- it does not make scope, install, or runtime compatibility worse

If it regresses, revert or discard. Keep a short rejected-edit note so the same idea is not retried blindly.

### Step E — Release-Readiness Checklist

For a publishable skill/repo, require:

- clear README first screen: what it solves, visible artifact, install line
- exact install command tested from a clean location
- “first prompt after install” example
- demo GIF/screenshot or reproducible sample output
- LICENSE
- examples or test prompts
- security boundaries and stop points
- runtime compatibility notes
- no secrets, private paths, tokens, or personal data

## Failure Log Promotion

When the agent repeats a mistake, do not just remember it verbally. Promote it:

1. Record the defect with date, task, symptom, missed gate, and fix.
2. If repeated, turn it into a rule/checklist item or scriptable guard.
3. Add positive and negative examples.
4. Verify the guard catches the bad case without blocking the good case.

This is the SkillOpt/Darwin ratchet in lightweight form: lessons become gates, not lore.

## Subagent Handoff Template

Use for delegation:

```text
Goal: <one sentence>
Inputs: <paths, URLs, data>
Definition of done: <checkable result>
Constraints: <what not to touch>
Evidence required: <commands, files, observations>
Write results to: <path or final summary format>
Language/tone: <if user-facing>
```

Delegate only when the subtask is independent, large enough to amortize handoff, and specifiable in this template.

## Common Pitfalls

1. **Copying brand mystique instead of process.** “Be like Fable” is useless. Capture rules, checks, and examples.
2. **Over-prescribing strong models.** Too many ALWAYS/NEVER bullets can reduce quality. Prefer intent + boundary + verification.
3. **Skipping evidence because the model sounds confident.** Confidence is not a check.
4. **Using a gate everywhere.** LIGHT tasks should stay light; ceremony has cost.
5. **Self-review only.** The same context carries the same blind spots. Use fresh verification for important work.
6. **Productizing before premise.** Do not polish a skill that has no install reason.
7. **Global hooks by default.** Machine-wide Claude/Codex hooks can change all projects. Scope them per project unless the user explicitly wants global enforcement.

## Verification Checklist

- [ ] Mode chosen by blast radius: LIGHT / STANDARD / HEAVY.
- [ ] Intent, deliverable, and boundary are explicit.
- [ ] State-changing actions match the request type and evidence.
- [ ] For STANDARD/HEAVY, spec exists or equivalent reasoning envelope is captured.
- [ ] Diffs/artifacts are minimal and traceable to the ask.
- [ ] Acceptance checks ran, or skipped checks are labeled.
- [ ] Fresh verifier used for non-trivial changes when available.
- [ ] Final report is outcome-first and evidence-bound.
- [ ] Reusable lessons were promoted to skill/rule/checklist only if durable.
