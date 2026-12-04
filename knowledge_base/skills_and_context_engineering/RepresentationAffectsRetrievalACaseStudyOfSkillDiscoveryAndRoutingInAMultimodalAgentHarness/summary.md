# Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness

**Paper:** [Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness](https://arxiv.org/abs/2608.20389v1)

## Human Readable TL;DR

A video assistant has a small set of built-in abilities, and it has to pick the right one for each request. The study shows that showing the assistant full details for some abilities but only short names for others can backfire, because a short request can match the wrong fully-described ability. Giving the assistant everything or nothing at all sometimes works better than the in-between setup used in practice. The main lesson is that how abilities are described matters as much as which abilities exist.

## TL;DR

This paper is a case study of in-context skill selection in Tinycloud, a production multimodal video agent harness with a small skill library exposed directly in the system prompt and no separate embedding retriever. It distinguishes autoloaded tool-skills that wrap single external tools from on-demand workflow-skills that orchestrate tool calls plus a template render into a named HTML deliverable, and it treats which exposure surface each skill gets as a representation choice for selection rather than only a context-budget choice. A six-task, three-regime ablation finds full autoload selects the correct skill on every task, the production default misroutes one task through lexical competition, and hiding everything causes discovery failures and large cost premiums, establishing that partial in-prompt exposure is not monotonically helpful.

---

## Problem & Motivation

Every agent harness with a growing skill library is a small search engine: given a user request, the planner must discover, rank, and select the capability whose behavior matches the task. At large scale this is handled by learned retrieval over tens of thousands of skills, but at the small scale studied here there is no explicit retrieval step and the language-model planner selects in context among skill representations already present in its system prompt. The conventional framing treats which skills to autoload as a context-budget decision, since full skill bodies cost hundreds to thousands of tokens each, while this paper reframes it as a representation decision that directly shapes routing accuracy, latency, and tool-call cost. The motivation is a concrete production failure in Tinycloud where the default split between fully inlined skills and one-line listings routed a request to the wrong skill even though the right skill was available on demand.

## Main Original Ideas

1. **In-context selection as small-N retrieval.** The paper frames selection among prompt-exposed skill representations as the small-scale counterpart of embedding-based skill retrieval, with in-context attention replacing a learned ranker and the exposure surface replacing the retriever as the key design lever.

2. **Tool-skills versus workflow-skills with template-count fingerprint.** It proposes a taxonomy in which atomic tool-skills wrap single external systems and serve as always-available composable vocabulary, while workflow-skills are author-curated deliverable recipes that orchestrate tool-skill calls, a reasoning step, and a template render into one user-facing artifact, with the per-skill template count (zero for most tool-skills, exactly one deliverable template for each workflow-skill, a multi-template library for one primitive tool-skill) serving as a structural marker of the category.

3. **Exposure surface as representation choice.** It analyzes the two system-prompt surfaces, a fully inlined body surface for autoloaded skills and a name-plus-description listing surface for on-demand skills whose bodies inject only on invocation, and shows that the static design-time autoload flag controlling this split affects routing behavior far more than raw token savings.

4. **Non-monotonic exposure with lexical competition.** It identifies the failure mode in which partial exposure routes worse than either full or no exposure because an autoloaded tool-skill whose wording matches the prompt lexically dominates a listed workflow-skill, suppressing correct selection, and it connects this within-harness effect to the body-versus-listing asymmetry reported at large scale.

## Key Findings

The catalogue analysis shows seven autoloaded tool-skills and five on-demand workflow-skills in the production default, with all workflow-skills sharing the same two-scripts-plus-one-template fingerprint reflecting a common orchestrate, synthesize, and render recipe. The token-budget measurement finds the skills block varies roughly fourfold across loading regimes while the total system prompt varies only about 1.19-fold, because roughly 6.4k tokens of static-rule overhead dominate and the entire workflow bundle adds only about 378 tokens over the default, so the autoload split is a modest prompt saving. The eighteen-cell ablation over six fixture tasks records routing accuracy of 5/6 under the default, 6/6 under full autoload, and 4/6 with everything hidden, with the canonical deliverable produced in every correctly routed cell and none of the misrouted ones, and with mean wall-clock and tool-call cost tied between the default and full autoload but roughly 1.8 times higher with everything hidden. The most informative cell is the ad-analysis task, which fails only under the default but recovers under both full exposure and no exposure, while the hidden regime fails in two distinct ways including asking the user to manually load a skill and escalating to expensive subagent search over cached files. The paper explicitly cautions that with six tasks per condition the accuracy gap between the default and full autoload is not statistically significant in isolation and rests its interpretation on the qualitative mechanism evidence, and it positions the work as a case study on one harness rather than a benchmark, citing the parallel large-scale SkillRouter result of a steep routing-accuracy drop when skill bodies are hidden.

## Suggestions & Future Directions

The paper proposes three extensions that would strengthen the case study without changing its scope. First, scale the skill library toward the hundreds or thousands of skills considered in large-scale routing work to test whether the lexical-competition mechanism persists or dissolves into retriever noise. Second, evaluate on real production user-task logs rather than fixture prompts to see whether the partial-exposure failure mode appears at higher rates in the wild. Third, learn a per-prompt autoload policy that turns the static design-time flag into a per-request decision, potentially closing the misrouting gap without paying the full-autoload token cost. Each extension is described as straightforward to instrument but out of scope for the present study.

## Authors & Institutions

The wiki materials reviewed for this summary do not state author names or institutional affiliations, so no authors or institutions are listed here.
