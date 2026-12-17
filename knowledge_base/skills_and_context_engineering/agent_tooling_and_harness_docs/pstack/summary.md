# pstack — main AI / agentic ideas

**Source:** [Cursor plugins — pstack guide](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/README.md) (Cursor plugin by poteto, also installable in Claude Code). Read 2026-12-09: all 10 guide pages plus the `swarm`, `poteto-mode` and `principle-guard-the-context-window` skills. Full notes in [[index]].

## TL;DR

pstack is a plugin of skills, playbooks and 24 named principles. `/poteto-mode` is the front door: state a goal plus a pass/fail check and it routes to one of 22 playbooks, calling other skills as steps need them. The core ideas: fan out before committing (arena cross-vendor grafting, swarm coverage, interrogate adversarial review; never take the first design), delegate bulk reading to fresh subagents with self-contained briefs so the main context stays clean, never let the author judge their own change, and make verification the backbone — a done check that can fail, proof on the real artifact, scripted verification skills, and pipelines where every stage can stop the line. Routing is by intent ("your words carry the intent, the skill carries the rigor"), principle names act as compressed steering the agent must name when used, and autonomous or overnight loops must earn trust by hand first, with an explicit finish condition and escape hatch. Full notes: [[index]].
