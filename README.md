# Skills

Reusable skills for focused, practical work.

| Skill | Purpose |
| --- | --- |
| [Scene Production](game%20design/scene-production/SKILL.md) | Research, design and evaluate a playable 3D exchange. [Game design library](game%20design/README.md) · [The Last Crossing](game%20design/last-crossing.md) |
| [The Garbage Detector](garbage-detector/SKILL.md) | Recognize garbage in your own work, another agent's, or the user's proposal, and say so plainly with checkable evidence. [Verdict schema](garbage-detector/references/verdict.schema.json) |
| [The Lazy Architect](lazy-architect/SKILL.md) | Find the closest working foundation, adapt it, and test the part that matters. |
| [Mac Space Cleanup](mac-space-cleanup/SKILL.md) | Review local storage, reclaim old caches after checking active work, and measure the change in free space. |
| [The Glazing Perfectionist](glazing-perfectionist/SKILL.md) | Build on existing components and Unslop UI Design to give a product a tailored type system and a recognizable visual signature. |
| [Lean Agent Handoffs](lean-agent-handoffs/SKILL.md) | Batch related work and isolate task context, with recorded A/B usage and readable reviewer evidence. |
| [Compact Agent Handoffs](compact-agent-handoffs/SKILL.md) | Use H1 handoffs or shared-codebook spectator games with decoded reviewer logs and reproducible benchmarks. |
| [Unslop UI Design](unslop-ui-design/SKILL.md) | Design distinctive, polished interfaces where every element earns its place. Includes an audit worksheet and practical examples. |
| [Grounded Animation](grounded-animation/SKILL.md) | Create and review 2D and 3D motion with deliberate timing and believable physical behavior. [Benchmark standard](grounded-animation/benchmark/README.md) · [River benchmark](grounded-animation/benchmark/river-watch/README.md) · [Close-up benchmark](grounded-animation/benchmark/under-the-tree/README.md) |

Each skill lives in its own directory with a `SKILL.md` entry point and any supporting references. Use `unslop-ui-design` for UI critique, mockups, or implementation within the requested scope.

`lean-agent-handoffs` enables implicit invocation for subagent coordination. Install or symlink its folder under `~/.agents/skills/` for discovery across projects. A global `~/.codex/AGENTS.md` rule to apply the skill before spawning, resuming, or messaging subagents makes that preference explicit. [Codex skill discovery](https://learn.chatgpt.com/docs/build-skills), [global instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md).

The real coding A/B trial observed 9.3% fewer coordinator-plus-worker tokens, below the 70% target. Both patches passed twelve independent acceptance checks. [Coding trial report](lean-agent-handoffs/references/coding-ab-2026-11-07/REPORT.md).

## External references

- [Skills and projects from Dubibubi's video](references/video-skills-lcwt00lrpzg.md) — all 14 description-linked projects with original creator credits, plus clearly separated comparison references.
