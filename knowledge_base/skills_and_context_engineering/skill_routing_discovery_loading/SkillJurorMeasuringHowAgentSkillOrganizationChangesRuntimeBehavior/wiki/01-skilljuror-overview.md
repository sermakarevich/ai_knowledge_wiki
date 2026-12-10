> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior
**In one sentence:** SkillJuror holds task knowledge fixed and varies only Skill organization to show that Progressive Disclosure changes runtime search-and-uptake behavior before aggregate outcomes, yielding a modest task-dependent +4.1% gain in an 82-task study.
## Key points
- Progressive Disclosure is defined as a concise root file pointing agents to supporting resources on demand, compared against a normalized flat baseline holding task knowledge fixed.
- SkillJuror evaluates Skill-writing paradigms through semantically controlled variants, matched multi-trial evaluations, and trajectory evidence while holding task knowledge fixed.
- In the 82-task SkillsBench study, distinct Skill resources touched per trajectory rise from 1.18 to 3.85 under Progressive Disclosure.
- Effective uptake events rise from 1.33 to 3.92 events per trajectory (also stated as from 1.33 to 3.92 events per trajectory).
- Progressive Disclosure yields 17 additional verifier-passing trials out of 410 matched trials (+4.1%) over the normalized flat baseline.
- The benefit is task-dependent: it helps when supporting resources guide implementation, checking, or repair, but is weaker when success hinges on exact output conventions, numerical thresholds, or long artifact-generation pipelines.
- The paper's thesis is that Skill organization is not mere presentation: it can change how agents search and apply procedural knowledge, while outcome gains depend on whether the exposed resources are actionable for the task.
---
## Abstract
**Covers:** Title, authors, arXiv:2606.11543v1 [cs.AI] 10 Jun 2026, Abstract

Paper: "SkillJuror: Measuring How Agent Skill Organization Changes Runtime Behavior" by Zhiyu Chen, Zihan Guo, Bo Huang, Bingwei Lu, Jianghao Lin, Yuanjian Zhou, Weinan Zhang (Tongji University; Shanghai Innovation Institute; Sun Yat-sen University; Shanghai Jiao Tong University).

Core distinction: "Agent Skills augment large language model (LLM) agents with procedural knowledge at inference time, but current benchmarks rarely distinguish what a Skill says from how it is organized."

Method contrast: Progressive Disclosure, "where a concise root file points agents to supporting resources on demand," versus "a normalized flat baseline."

Framework claim: "We present SkillJuror, a framework for evaluating Skill writing paradigms through semantically controlled variants, matched multi-trial evaluations, and trajectory evidence while holding task knowledge fixed."

Results reported:

| Metric | Normalized flat baseline | Progressive Disclosure |
|---|---|---|
| Distinct Skill resources touched per trajectory | 1.18 | 3.85 |
| Effective uptake events per trajectory | 1.33 | 3.92 |
| Verifier-passing trials (410 matched trials) | baseline | +17 trials (+4.1%) |

Task-dependence: "The benefit is task-dependent. Progressive Disclosure helps when supporting resources guide implementation, checking, or repair, but is weaker when success hinges on exact output conventions, numerical thresholds, or long artifact-generation pipelines."

Interpretation quote: "These results show that Skill organization is not mere presentation: it can change how agents search and apply procedural knowledge, while outcome gains depend on whether the exposed resources are actionable for the task."

Keywords: Agent Skills, Skill Evaluation, Runtime Analysis, Harness Engineering. Code: https://github.com/zhiyuchen-ai/skill-juror.

## Introduction — Skills as runtime artifacts and the organization question
**Covers:** §1 Introduction

A Skill is described as: "A Skill is a self-contained navigable runtime artifact rather than a static prompt. An agent reads a root SKILL.md, opens supporting references, inspects templates, and may invoke helper scripts while working on a task, as described by the specification."

Mechanism: "Since agents autonomously choose which resources to open and which helpers to invoke, Skill organization governs runtime trajectories instead of simply formatting documentation." Specification link given as https://agentskills.io/specification.

Open practical question: "how should they be written?" Published style guides "advocate paradigms like progressive disclosure, modular organization, and scriptization (Anthropic, 2025)."

Gap in evidence: "Existing evidence mostly focuses on adoption, comparing whether Skills are present, absent, or self-generated, rather than how the same knowledge is organized within a Skill (Li et al., 2026)." Natural Skill collections "inevitably confound" core knowledge coverage, individual author styles, and structural organization.

Attribution argument: "a better-performing Skill may owe its advantage to superior organization, to richer task knowledge, or to both." The paper calls this an attribution gap requiring "controlled, task-knowledge-matched variants."

Claim about a general paradigm: "a knowledge-agnostic organization paradigm, if effective across diverse domains, would suggest that Skill layout can systematically reshape agent runtime behavior independently of task-specific content coverage," making "organization itself a controllable mechanism for guiding how agents retrieve, apply, and reuse procedural knowledge during execution."

Progressive Disclosure as intervention: "keeping the root file concise and pointing agents to supporting resources on demand. Holding procedural knowledge constant, this contrast asks whether reorganizing a flat, self-contained instruction into an on-demand resource bundle changes how the agent behaves." It is framed as "a behavioral intervention whose outcome effects may vary by task": "A shorter root may reduce cognitive load at entry and encourage targeted reference access, while its benefits depend on whether agents access and apply the supporting resources that contain task-critical knowledge."

SkillJuror definition: "an evaluation framework that isolates the behavioral and outcome effects of Skill organization by factoring out interfering variables like knowledge coverage and author style," constructing "controlled, semantically matched Skill variants from a shared source while preserving identical knowledge such as operational obligations, constraints, and helpers," executing "these knowledge-matched pairs under identical, reproducible runtime environments," and correlating "macro-level pass/fail outcomes with granular trajectory evidence, such as resource access breadth and Effective Resource Uptake (ERU)."

## Contributions
**Covers:** §1 contributions list

1. "The first controlled evaluation of Agent Skill organization. We are, to our knowledge, the first to treat Skill organization as an experimentally isolated runtime variable, comparing task-knowledge-matched variants rather than naturally different Skills to decouple content from structure."
2. "SkillJuror: a framework for controlled Skill-variant evaluation. We introduce an audited construction and matched-runtime evaluation pipeline that preserves task knowledge while varying organization, links outcome differences to trajectory-level evidence, and enables controlled comparisons of Skill-writing paradigms."
3. "Empirical evidence that organization changes behavior before outcomes. We conduct an 82-task Progressive Disclosure study and find large shifts in resource access and effective uptake (from 1.33 to 3.92 events per trajectory). While these behavioral changes lead to a modest aggregate pass-rate gain (+4.1%), the resulting outcome effects remain highly task-dependent."

## Related work setup and Figure 1
**Covers:** §2 heading, §2.1 Agent Skills as Runtime Procedural Artifacts, Figure 1 caption

Specification view: "The Agent Skills specification defines a Skill as a directory centered on a SKILL.md file, with optional scripts, references, assets, and routing metadata." Guidance: "metadata supports selection, the root file provides the entry point, and supporting resources are loaded on demand (Anthropic, 2025)." Related procedural-memory work "treats skills as runtime units with activation and execution conditions, as opposed to passively retrieved text (Mi et al., 2026)."

Authoring framing: "This view makes Skill authoring an organization problem. The same task knowledge can be exposed as a flat instruction bundle or as a concise root with supporting files." Specifications "describe such choices as best practices, but they do not empirically test whether organization itself changes downstream behavior under controlled task semantics."

Figure 1: "From entangled Skill comparisons to controlled runtime evidence. Natural Skill comparisons can vary task knowledge, artifact organization, and runtime behavior simultaneously, making outcome differences hard to attribute. SkillJuror instead constructs knowledge-matched variants that vary organization under matched runtime conditions, then pairs verifier outcomes with process evidence for cost, trajectory shape, and resource uptake."

**Covers:** Abstract + §1 Introduction + §2.1 Agent Skills as Runtime Procedural Artifacts and Figure 1 caption
