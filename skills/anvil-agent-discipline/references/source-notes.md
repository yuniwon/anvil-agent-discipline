# ANVIL Source Notes

Research date: 2026-06-15 KST

This note records the public sources inspected before creating `anvil-agent-discipline`. It is a synthesis log, not a copy of private model instructions.

## Public Sources Inspected

### Anthropic Fable public docs

- `https://www.anthropic.com/claude/fable`
- `https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5`

Useful patterns:
- Intent framing: explain why the request matters, not only what to do.
- Effort calibration: high as general default, xhigh only when needed, lower for routine work.
- Longer autonomous turns: allow multi-step action without stopping on “I will now…”.
- Reduce over-planning once enough information exists.
- Ground progress claims in actual evidence.
- Use fresh-context verifiers for important outputs.
- Make final reports readable to someone who did not see the work.

### SihyeonJeon/why-was-fable-banned

- Repo: `https://github.com/SihyeonJeon/why-was-fable-banned`
- Cloned and inspected locally during research.

Useful patterns:
- SPEC → IMPLEMENT → VERIFY gate.
- `.forge/spec.json` as an auditable decision record.
- Forbidden paths and fail-closed edit blocking.
- Done is not done until runnable acceptance commands have evidence.
- Codex-style worktree-accept: run worker in disposable worktree, apply only gate-passing diff.
- Grade gates by blast radius: LIGHT / STANDARD / HEAVY.

Adoption decision:
- Keep as scoped Hermes discipline by default.
- Do not install global hooks unless user explicitly confirms machine-wide scope.

### kpab/claude-fable-5-skills

- Repo: `https://github.com/kpab/claude-fable-5-skills`
- Cloned and inspected locally during research.

Useful patterns by skill:
- `act-when-ready`: sufficiency over completeness; act once enough info exists.
- `no-gold-plating`: minimal diffs, no speculative abstractions or adjacent cleanup.
- `scope-guard`: distinguish diagnosis from change request; no unrequested state changes.
- `grounded-progress`: every progress claim needs current-session evidence.
- `autonomous-continuation`: never end unattended turns on promises or avoidable questions.
- `subagent-orchestration`: delegate only independent, specifiable, handoff-worthy tasks; use fresh-context verifiers.
- `regrounding-summary`: final report must reintroduce context and avoid working shorthand.
- `effort-calibrator`: route by task class, not one global effort setting.

Adoption decision:
- Merge as standing operating rules, not as separate always-loaded micro-skills.

### VoidLight00/fable-forge

- Repo: `https://github.com/VoidLight00/fable-forge`
- Cloned and inspected locally during research.

Useful patterns:
- Abstract request → prompt/agent/skill/harness conversion.
- Four prompt elements: intent/background, effort, boundaries, autonomous execution.
- Fail-closed gates using script exit codes, not agent claims.
- Run manifest for resume/status.
- Failure log: repeated defects get promoted into lint rules.
- Avoid Fable-specific failure triggers when targeting Fable directly.

Adoption decision:
- Import generic process: manifest, gates, failure-log promotion.
- Do not hard-code Fable-only API assumptions into Hermes unless a Fable provider is actually used.

### LearnPrompt/luban-skill

- Repo: `https://github.com/LearnPrompt/luban-skill`
- Cloned and inspected locally during research.

Useful patterns:
- Premise challenge before polishing a skill.
- Peer search across GitHub and skill marketplaces.
- Horizontal/vertical positioning: where it came from, what current peers do, what ecosystem position to claim.
- Three rulers: structure, tested behavior, live artifact reality.
- Release-readiness checklist: install line, first prompt, demo, examples, safety boundaries, license, public artifact.
- Do not edit before the user chooses a direction when premise/positioning is uncertain.

Adoption decision:
- Use for prompt/skill/harness productization lane inside the integrated skill.

### KKKKhazix/khazix-skills — hv-analysis

- Repo: `https://github.com/KKKKhazix/khazix-skills`
- Skill: `hv-analysis/SKILL.md`

Useful patterns:
- Longitudinal analysis: origin, phases, decisions, historical constraints.
- Horizontal analysis: current peers, alternatives, user reasons, ecosystem niche.
- Cross insight: the valuable conclusion is where time-depth and peer-width meet.

Adoption decision:
- Fold into productization lane as “Horizontal-Vertical Check.”

### alchaincyf/darwin-skill

- Repo: `https://github.com/alchaincyf/darwin-skill`

Useful patterns:
- Nine-dimension skill rubric.
- Baseline first, then bounded edits.
- Compare skill-enabled output against baseline prompts.
- Independent judge agents reduce self-review bias.
- Human checkpoint before continuing optimization.
- Ratchet: keep only improvements, revert regressions.

Adoption decision:
- Fold into productization lane and failure-log promotion.

### microsoft/SkillOpt

- Repo: `https://github.com/microsoft/SkillOpt`

Useful patterns:
- Treat skill documents as trainable state for a frozen model.
- Rollout → reflect → aggregate → select → update → gate.
- Selection/validation gate accepts only improvements.
- Learning-rate analogy: bound how many textual edits are applied per step.
- Slow update and meta-memory to prevent forgetting and repeated regressions.

Adoption decision:
- Use as conceptual backbone for bounded edit + validation gate, without pulling in the full framework.

### forrestchang/andrej-karpathy-skills

- Repo: `https://github.com/forrestchang/andrej-karpathy-skills`

Useful patterns:
- Think before coding, but do not hide confusion.
- Simplicity first.
- Surgical changes only.
- Goal-driven execution with verifiable success criteria.

Adoption decision:
- Fold into Core Operating Rules: scope guard, no gold-plating, acceptance checks.

## Clean-Room Boundary

Allowed:
- Public repo workflows.
- Public docs.
- Observable behavioral patterns.
- Rewritten instructions and checklists.

Excluded:
- Leaked system prompts.
- Hidden chain-of-thought instructions.
- Provider-internal policies.
- Model-specific jailbreak or safeguard bypass recipes.
- Brand impersonation.
