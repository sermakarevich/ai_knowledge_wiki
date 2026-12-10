> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Critical Analysis: Representation Affects Retrieval: A Case Study of Skill Discovery and Routing in a Multimodal Agent Harness
## Claims vs. evidence
- Non-monotonic exposure is the headline claim: partial exposure routes
  worse than full or no exposure. Evidence is a single cell, q3, which fails
  under Default (231s/13 calls) yet succeeds under All-on (157s/13)
  and All-off (192s/12). The offered mechanism is lexical competition —
  an autoloaded tool-skill lexically dominating a listed workflow-skill.
- Full autoload is claimed strictly best for routing here: 6/6 All-on
  vs 5/6 Default vs 4/6 All-off. But with n=6 the 95% CI spans ±0.30,
  so Default-vs-All-on is not significant in isolation. The paper admits this and leans on
  the qualitative q3 trace plus the SkillRouter parallel instead.
- Routing correctness is tied to task success: the canonical deliverable
  appears in every ✓ cell and no ✗ cell. Strong within these fixtures,
  though near-definitional — invoking the gold skill is what renders
  the deliverable shape, so the tie partly reflects task construction.
- The autoload split is claimed cheap, hence a routing choice not a token
  choice. Token evidence is the strongest part: the workflow bundle adds
  only ~378 tokens vs Default; the skills block varies ~4× (1789 vs 1411
  vs 457) yet the total prompt moves only 1.19×/1.14× because ~6.4k
  static-rule tokens dominate. This reframing is convincing at small N.
- Hiding all bodies is claimed costly. All-off averages 357s/25.0 calls
  vs ~200s/~10.5 for Default and All-on (~1.8× wall-clock), driven by
  filesystem search for skill scripts. Extremes: q5/All-off explodes to
  1038s/83 calls via subagent delegation; q2/All-off fails outright after
  searching seven disk locations and asking the user to run a command.
- Small-N in-context selection is claimed parallel to large-scale
  retrieval: SkillRouter at ~80k skills reportedly loses 31–44pp accuracy
  when bodies are hidden. Suggestive, but asserted by citation, untested
  here — attention over a prompt and a learned ranker are different
  mechanisms, and no joint experiment bridges them.
## Genuinely new vs. repackaged
- Genuinely new: the non-monotonicity counterexample at harness scale.
  Conventional wisdom treats context as monotonically helpful or
  monotonically costly; a traced case where Default loses to both All-on
  and All-off on the same task is a useful corrective, even at n=1.
- Genuinely new: the tool-skill vs workflow-skill taxonomy grounded in
  artifacts — autoload flag plus template-count fingerprint (all five
  workflow-skills share a 2-scripts/1-template shape; tool-skills carry
  zero templates except media-artifact's 2/7 reusable library).
  Simple, checkable, and portable as a lint to other harnesses.
- Genuinely new: the token-budget decomposition. Showing ~6.4k static
  tokens dwarfing a ~378-token autoload decision kills the lazy story
  that partial exposure exists to save context at this scale.
- Repackaged: SKILL.md format, the autoload mechanism, and the ReAct /
  Toolformer / ToolLLM / Voyager / MemGPT framing are credited priors,
  honestly presented as background. The body-vs-listing asymmetry itself
  is shared with concurrent SkillRouter work, not claimed as novel.
- Repackaged: the three proposed extensions (scale to hundreds of skills,
  production prompts, learned per-prompt autoload) are standard next
  steps, explicitly declared out of scope rather than contributions.
## Weaknesses and blind spots
- Sample size is the central weakness: n=1 per cell, 18 cells total,
  one model (Claude Opus 4.6), one harness version (v0.2.1), six fixture
  prompts, no seed or paraphrase sweep. One stochastic rerun of q3 could
  erase the headline ordering entirely.
- No description-quality control. q3's wording ("hook structure, pacing,
  CTA") may simply overlap a tool-skill's vocabulary — a fixable
  one-line-listing bug rather than a general competition law. No rewrite
  of the losing listing, rename, or router preamble is tested.
- Prescription is therefore thin: competition is diagnosed but the obvious
  minimal intervention is never ablated, so readers learn what went wrong
  without learning which fix is cheapest.
- Cost statistics are fragile single-run wall-clocks. The All-off mean is
  dominated by the q5 tail (1038s); no medians, variances, or
  cost-vs-accuracy frontiers are reported, and the ~30 distractor videos
  are a fixed background, not a varied retrieval load.
- Multimodality is incidental. Nothing in the routing result depends on
  video, VLM describe/extract, or templates-as-render — the mechanism is
  pure prompt wording, so the "multimodal" qualifier oversells.
- No scaling handoff. All-on wins at 13 skills for ~378 tokens, but that
  recommendation is infeasible at hundreds of skills, exactly where the
  cited retriever literature takes over. The boundary rule is missing.
## Applicability
- Directly applicable to any 5–50-skill harness with SKILL.md-style flags:
  audit which skills get full bodies vs one-line listings, and probe
  whether listed workflow-skills lose to lexically broad tool primitives.
- The template-count fingerprint transfers as a cheap lint: enumerate
  scripts/templates per skill; flag workflow-skills without a deliverable
  template and tool-skills accidentally carrying deliverable-like ones.
- The budget method transfers too: decompose the system prompt into
  static rules vs skill block before tuning autoload. Most teams will
  find, as here, that static-rule bloat dwarfs exposure savings.
- **Relevance to my work**
  - AI/ML engineering: treat one-line listings as retrieval indices, not
    documentation — write them to discriminate against sibling skills,
    add negative cues, and regression-test collision pairs on each edit.
  - Agentic systems: at small N, run the 3-regime × 6-fixture exposure
    ablation with JSON traces (gold-hit rate, wall-clock, call count
    per cell as in Table 3) before building an embedding retriever.
  - Elisity data platform: governed deliverable skills (reports, publish
    packages, coaching dashboards) should be full-body or router-pinned
    where trigger phrases overlap generic search/extract primitives,
    or a compliant deliverable silently degrades into a raw extract.
## What this changes
- Reframes the default question from "which skills can we afford to
  autoload?" to "which representation wins in-context selection?" At this
  scale tokens say afford everything, so the routing answer dominates.
- Legitimizes full autoload as the small-N baseline rather than a
  wasteful extreme: All-on tied Default on cost (200s vs 201s, 10.7 vs
  10.2 calls) while fixing the one misroute, shifting the burden of proof
  onto partial exposure.
- Adds lexical competition to the review checklist alongside context
  bloat: each new broadly-worded tool-skill (analyze, search, extract)
  should trigger re-testing of every narrow workflow-skill it subsumes.
- Does not change large-scale architecture: beyond tens of skills All-on
  cannot hold, and no learned per-prompt autoload policy is provided —
  that remains the open build item, not a solved problem.
## Verdict
- Honest, small, and useful: a well-scoped case study whose headline
  rests on one cell but whose diagnostics (taxonomy, template lint,
  token decomposition, Table 3 protocol) are immediately reusable.
  Limits are disclosed rather than hidden, which counts in its favor.
- Do not cite the 6/6-vs-5/6 gap as a benchmark win; do reuse the failure
  mode and the measurement recipe. The q3 pattern is plausible and cheap
  to check locally, which is why it merits replication before any default
  is changed.
- Concrete next step: rerun the three-regime ablation on our own skill set,
  rewrite the losing listing once, then set autoload defaults — an afternoon with asymmetric upside.
- **trial**
