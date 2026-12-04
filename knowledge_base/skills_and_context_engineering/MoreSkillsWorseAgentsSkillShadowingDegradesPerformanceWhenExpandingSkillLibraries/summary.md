# More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries

**Paper:** [More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries](https://arxiv.org/abs/2605.24050v2) — arXiv, 23 Jun 2026

## Human Readable TL;DR

Giving an AI helper a larger book of instructions makes it less likely to finish tasks correctly. The main reason is that the helper picks the wrong instructions more often as the book grows, rather than getting confused by the longer list itself. In one test, success fell by up to 21 percent when the book grew to 202 sets of instructions. The fix will need better ways to help the helper choose the right instructions from a large collection.

## TL;DR

The paper studies library-induced performance loss when skill-augmented agents scale from loading only known-helpful oracle skills to loading a full 202-skill library on SkillsBench, finding pass rates fall by up to 21 percent and by 21 percent averaged across models at the largest size. It formalizes this drop as the difference between pass rates under the oracle-only library and the full library and decomposes it by conditioning on observed skill invocation into skill shadowing, where distractors displace oracle skills during selection, and context overhead, where the enlarged description list degrades execution even when selection is correct. Empirical estimates and theoretical upper bounds agree that shadowing grows with library size and is the only statistically significant component, accounting for up to 68 percent of the drop, while context overhead stays small with confidence intervals that never exclude zero.

---

## Problem & Motivation

Skill libraries let agents load task-specific instructions on demand, so non-expert users can solve domain tasks through plain language without knowing which skills exist or how they work. Skills have become an industry standard packaging of instructions, scripts, and reference documents, with shared conventions for naming, describing, and loading them at selection time. The compositional premise is that dozens of such packages can be assembled and the agent will autonomously pick the right one from a task query, following earlier precedents in incremental skill building and large-scale model selection by description.

Prior work evaluates skills largely one at a time, covering authoring, retrieval, and marginal gain over a no-skill baseline, while evidence from tool use warns that selection accuracy collapses as candidate counts grow. Skills amplify this risk because their natural-language descriptions have broader and more overlapping scope than typed tool schemas, and a wrong skill injects plausible but incorrect reasoning that the agent treats as authoritative, whereas a wrong tool call typically surfaces a detectable structured error. On SkillsBench the authors observe a monotonic pass-rate decline as progressively larger libraries are loaded instead of only oracle skills, and the open question is what drives that degradation and how much comes from choosing badly versus executing badly under a larger context.

## Main Original Ideas

1. **Library-induced degradation as an oracle-only contrast.** The paper defines the quantity of interest as the pass-rate drop between a baseline where the library contains only the empirically determined oracle skills for a task and the pass rate under the full expanded library. Oracle skills are identified per task in isolation against a no-skill baseline with an uplift threshold, and all remaining library members are treated as non-adversarial distractors, which makes selection trivial in the baseline and isolates the cost of scaling the library.

2. **Invocation-conditioned decomposition into shadowing and context overhead.** Every trajectory with a non-empty oracle set is partitioned into mutually exclusive invocation events of no skill invoked, mixed invocation involving a distractor, and oracle-only invocation, and the overall pass rate is written as event probabilities times conditional pass rates under each library condition. The total drop is then exactly separated into a context-overhead term that holds selection fixed and varies only conditional execution quality, and a skill-shadowing term that holds conditional quality fixed and varies only how probability mass shifts away from correct selection into mixed and no-skill outcomes.

3. **Interpretable upper bounds from selection instability and selection stakes.** Under the assumption that conditional pass rates for no-skill and oracle-only outcomes are no worse under the small oracle-only context than under the full library, the paper bounds context overhead by the worst conditional-rate decline and bounds shadowing by the product of how much the invocation distribution shifts and how much success differs across events. This factorization clarifies that shadowing can only be large when selection both shifts substantially and shifts toward lower-performing outcomes, giving a principled way to corroborate the empirical decomposition.

4. **Controlled scaling experiment with trajectory-share accounting.** The design fixes the agent and task while varying only the library description list across oracle-only and three expanded sizes, collecting 2,545 trajectories over tasks with demonstrated single-skill uplift. By refining the partition into oracle-only, mixed with and without an oracle, and no-skill patterns and tracking how shares migrate with library size, the study makes abandonment and wrong selection separately visible and links per-model behavior differences back to the aggregate decomposition.

## Key Findings

Averaged across both models, the total pass-rate drop grows from 0.08 at 52 skills to 0.14 at 102 skills to 0.21 at 202 skills, with shadowing estimates rising from 0.03 to 0.08 to 0.14 while context-overhead point estimates stay nearly flat at 0.06, 0.06, and 0.07. Shadowing is the only component whose 95 percent confidence interval excludes zero at 102 and 202 skills and accounts for the majority of the drop at the largest library, reaching up to 68 percent of degradation, whereas context overhead never separates from zero despite consistently positive point estimates and a visible within-correct-selection decline that the authors call suggestive but underpowered. The theoretical bounds corroborate this pattern, with the shadowing bound growing sharply and significantly positive throughout while the context-overhead bound remains small and indistinguishable from zero.

Trajectory shares show oracle-only outcomes collapsing from 88.0 percent under the oracle-only library to 80.3, 64.4, and 52.6 percent at 52, 102, and 202 skills, with the displaced mass migrating into no-skill invocation, which rises from 12.0 to 38.5 percent, and into mixed outcomes. A concrete illustration comes from a coin-counting task where a superficially better-matching distractor description displaced the helpful skill in all observed trajectories. Per-model results reveal qualitatively different failure modes behind the same aggregate trend: the smaller model dominates the shadowing result with abandonment, shifting almost entirely into invoking no skill, while the larger model declines more gently and shifts into mixed invocations, continuing to invoke skills but increasingly the wrong ones, with its context-overhead estimates matching or exceeding shadowing but lacking statistical power to distinguish either effect from zero.

## Suggestions & Future Directions

The authors conclude that skill shadowing is the primary bottleneck to attack when scaling a skill library, since accuracy degrades once semantically similar skills compete for selection regardless of the underlying model. They point to retrieval-based pre-filtering that narrows candidates before the agent chooses, description disambiguation that reduces overlap between competing interfaces, and learned routing that directs queries more reliably, alongside other techniques aimed directly at selection rather than at context management. They also caveat that the study covers 202 skills on two models from a single provider at a scale where context overhead remains modest, leaving open whether the patterns and proposed mitigations hold as libraries grow by an order of magnitude or span diverse architectures.

## Authors & Institutions

The paper is authored by Hongwen Song and Song (Vinson) Wei, affiliated with Databricks Inc., and appeared as arXiv:2605.24050v2 in cs.SE on 23 Jun 2026.
