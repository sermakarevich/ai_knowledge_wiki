> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# More Skills, Worse Agents? Skill Shadowing Degrades Performance When Expanding Skill Libraries — In Plain Language

Think of an AI agent with a toolbox of "skills" — instruction packs
for finance, documents, data analysis, video, and more.
You would expect that giving it more skills makes it more capable.
This paper shows the opposite can happen: a bigger library can make
the same agent fail more often.

## What is this about?

- Agents can load small instruction packs called skills on demand,
  so a non-expert can ask in plain language without knowing which skill exists.
- The researchers compare two setups for the same task: load only the
  few skills already known to help (the "oracle" set), versus load
  a large library of 52, 102, or 202 skills.
- Growing the library from oracle-only to 202 skills drops the success
  rate by up to 21% — about 21 points on average across the two models tested.
- They ask a simple follow-up: is the drop because the agent sees more
  text in context, or because it picks the wrong skill?
- Their answer: mostly the second. They call it "skill shadowing" —
  look-alike skill descriptions hide the right choice, like one variable
  hiding another with the same name in programming.
- The evidence comes from SkillsBench (88 tasks), narrowed to 38 cases
  where a skill clearly helped, with 2,545 agent runs in total.

## Why does it matter?

- The whole promise of skill libraries is composition: pile up skills
  and let the agent choose the right one from a plain request such as
  "check why this customer's cluster is slow."
- If adding skills silently lowers accuracy, then "just add more skills"
  is not a safe growth strategy for products and platforms.
- The failure is sneaky. A wrong skill does not crash like a wrong tool call
  with a missing parameter or API error. It injects confident,
  plausible-but-wrong instructions that the agent treats as authoritative.
- One vivid case: in a Mario coin-counting task, a `video-frame-extraction`
  skill sounded like a better match than the truly helpful skill and was
  picked in all 26 runs — every single trajectory went the wrong way.
- The fix is also different depending on the cause. If long context were
  the problem, you would compress prompts. If selection is the problem,
  you need better routing, filtering, or clearer descriptions.

## How does it work?

- Each skill has a name, a short description, and a hidden body with full
  instructions. The agent sees only names and descriptions when choosing;
  the body is loaded only after it picks a skill.
- The agent works in three phases: read the request plus all skill
  descriptions, invoke zero or more skills and use normal tools to act,
  then produce a final result checked by an outside test suite (the verifier).
- Success is measured with pass rates: did the final result pass all checks,
  or what fraction of sub-checks passed?
- For each task, the "oracle" skills are found by testing every skill alone
  against a no-skill baseline. Everything else counts as a distractor —
  not an enemy skill planted on purpose, just one that did not help here.
- Every run falls into one of three buckets: no skill used, only helpful
  (oracle) skills used, or a mix that includes at least one distractor.
- The total drop is split into two parts by comparing those buckets:
  context overhead (same choice, worse execution with a bigger library)
  versus skill shadowing (choices shift toward the worse buckets).
- The math also gives upper bounds: shadowing can only be large when two
  things are both true — the agent's choices shift a lot, and the shift
  lands on much worse options.
- Results on the pooled data: the drop grows 0.08 → 0.14 → 0.21 as the
  library grows 52 → 102 → 202, while the shadowing part grows
  0.03 → 0.08 → 0.14 and is the only part statistically solid at 102
  and 202 skills. The context-overhead estimate stays around 0.06–0.07
  and never separates from zero.
- Trajectory shares tell the same story: oracle-only runs fall from
  88.0% to 52.6%, no-skill runs rise from 12.0% to 38.5%, and mixed
  wrong-skill runs grow from 0% to about 9%.
- The two models fail differently. The smaller model (Haiku 4.5) mostly
  gives up and uses no skill. The larger model (Sonnet 4.6) keeps trying
  skills but picks the wrong ones more often.

## Where can this be used?

- Skill-store design: do not expose hundreds of overlapping skills at once;
  pre-filter to a short candidate list with search or embeddings first.
- Description writing: make skill descriptions distinctive, with clear
  "use when / do not use when" lines, so near-duplicates stop shadowing
  each other.
- Routing layers: add a learned router or rule-based dispatcher that narrows
  the choice before the main agent sees the full library.
- Evaluation practice: test skills inside a crowded library, not only alone,
  because a skill that helps in isolation can still lose when distractors
  compete with it.
- Monitoring: track which bucket each run falls into (no skill, oracle only,
  mixed) to tell whether errors come from selection or execution.

## Conclusions & takeaways

- More skills can mean worse agents: up to a 21-point pass-rate drop at
  202 skills in these experiments.
- Selection, not context length, is the main bottleneck here — shadowing
  explains up to about 68% of the drop and is the only significant effect.
- Context overhead looks real (even correct choices succeed slightly less
  with big libraries) but is small and unproven at this scale.
- Failure modes differ by model: abandonment (use nothing) versus wrong
  selection (use the wrong thing), so one fix may not fit all agents.
- The open question is scale: this covers 202 skills and two models from
  one provider, so thousand-skill libraries and other architectures still
  need testing.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Skill | A reusable instruction pack (name, description, detailed body) the agent can load for a domain task. |
| Skill library | The full set of skills the agent can choose from on a given run. |
| Oracle skill | A skill proven in isolation to clearly help on this task (here: at least ~4% better than no skill). |
| Distractor skill | Any non-oracle skill for this task — not malicious, just unhelpful here and potentially confusing. |
| Skill shadowing | When similar-looking distractors hide the right skill, so the agent picks wrong or picks nothing. |
| Context overhead | The idea that a longer list of skill descriptions alone could worsen the agent's execution. |
| Invocation event | Which bucket a run falls into: no skill, oracle-only, or mixed (includes a distractor). |
| Pass rate | Share of runs (or sub-checks) that pass the outside test suite for the task. |
| Library-induced drop | How much worse the full library does compared with loading only the helpful oracle skills. |
| Selection instability | How much the agent's choices shift when the library gets bigger. |
| Selection stakes | How much success differs between good choices and bad choices. |
