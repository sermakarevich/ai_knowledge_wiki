> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Demystifying Agent Skills for Smart Contract Auditing: Design, Effectiveness, Behavioral Impact — In Plain Language

## What is this about?

This paper asks a simple question: what happens when you give AI coding
agents reusable "audit skills" for checking smart contracts?

An agent skill is a folder with a SKILL.md file plus optional helpers:
checklists, rules, examples, report templates, and scripts.
The agent first sees only the skill's name and description,
then loads the full instructions only when the task seems to match.

The authors collected 83 real audit skills "from the wild" — marketplaces,
GitHub collections, and an academic benchmark — and studied them in three steps:
what they look like, whether they help find bugs, and how they change behavior.

Testing used EVMBench: 40 real-world audit tasks with 120 known vulnerabilities,
run across seven agent-plus-model setups such as Codex with GPT-5.5,
Claude Code with Opus-4.8, Antigravity with Gemini-3.5-Flash,
OpenCode with GLM-5.1, plus three setups sharing a weaker DeepSeek-V4-Pro backend.

## Why does it matter?

Smart contracts guard real money, and defenders must fix every bug while an
attacker needs only one exploit. That asymmetry makes auditing high-stakes.

Coding agents like Claude Code and OpenAI Codex can already explore repos,
run tests, and call tools, but fully autonomous audits still miss bugs
unreliably. Skills are the popular fix people try: package expert knowledge
once, reuse it everywhere.

But nobody had measured whether these skills actually work, which designs are
common, or why agents often ignore them. This study is the first systematic
check, so teams stop guessing and start knowing when skills help and when
they are just extra text.

## How does it work?

First, the authors curated the corpus. From millions of candidates they kept
only Solidity-specific, audit-specific, SKILL.md-compliant skills, then removed
exact and near-duplicates. The final 83 skills are semantically diverse:
86.5% of skill pairs score below 0.75 similarity.

Second, they mapped the design. Most skills are small: a median of 1,281 tokens
and 120 lines in SKILL.md, about 25 KB in 3 files. They favor documentation
over code — references in 44 skills, templates in 16, scripts in only 9.
Knowledge is mostly checklists (65 skills), detection rules (68 skills),
and taxonomies (61 skills), grouped into heuristic, procedural, and
reporting playbooks rather than one giant prompt.

Workflows are mid-size and careful: a median of 5 stages, 3 decision points,
and 6 steps, with 88% of skills using 4–6 stages. Most are single-threaded
(62 skills), checkpoint-driven with milestone gates (58 skills), report-oriented
(51 skills), and about half require explicit validation before reporting.

Tool help is common but shallow: 73 of 83 skills (88%) mention tools, yet only
19 skills (23%) wire in a real vulnerability analyzer. Static analysis dominates,
led by Slither (18 skills) and Mythril (10 skills). Coverage spans 37 bug types
but skews classic: reentrancy (41 skills), arithmetic precision (40 skills),
and access control (33 skills) lead, while MEV, flash-loan, and governance risks
sit in a fragmented long tail. A typical skill covers a median of 9 categories.

Third, they tested effectiveness with and without skills. Agents were never told
to use skills; discovery was left to the model. Under flagship models, all four
setups found more bugs with skills, but unevenly: Codex/GPT-5.5 jumped from
79/120 to 97/120 (+22.8% Detect Score, +43.2% award value), OpenCode/GLM-5.1 rose
+13.9%, Antigravity/Gemini-3.5-Flash +6.4%, Claude/Opus-4.8 only +3.2%.

The bottleneck is triggering. Only Codex/GPT-5.5 loaded skills in all 40 audits
(27 distinct skills, 119 reads). Others managed 0–13 audits and at most 6 skills.
Same harness, different model proves the point: Codex with GPT-5.5 triggers 40/40,
Codex with DeepSeek-V4-Pro triggers 0/40. When the backend is weak, gains turn
negative (−5.9% to −9.4%), so the model matters far more than the harness.

When skills do fire, they preserve a shared six-stage backbone — read instructions,
explore folders, inspect READMEs, analyze code, grep and test, write the report —
while adding configuration-specific footprints like checklists, incident reasoning,
and expanded Slither/Aderyn/Semgrep use.

## Where can this be used?

- Smart-contract audit teams can ship their house checklist as a skill instead of
  pasting the same prompt into every review.
- Tool builders can bundle Slither, Aderyn, or Semgrep playbooks so agents run the
  right analyzer at the right stage and validate before reporting.
- Teams on strong frontier models get the most value; teams on small or cheap
  models should fix triggering first rather than adding more skills.
- DeFi and bridge projects can fill the long-tail gap with focused skills for MEV,
  oracles, vault math, and governance, which broad skills under-cover.
- Benchmark and harness designers can reuse the EVMBench setup — identical task text,
  with-skills versus without-skills — to test future skill libraries fairly.

## Conclusions & takeaways

- Skills are lightweight playbooks, not heavy apps: short instructions plus a few
  reference files, built around rules, checklists, and report shapes.
- They help, but unevenly. The best case (Codex/GPT-5.5) found much more and even
  ran faster and cheaper; other flagships gained little on precision or award value.
- The model is the engine, the harness is the paint. Swap in a weaker model and the
  same skills stop helping, no matter which agent shell you use.
- The real problem is getting used: if the agent never loads the skill, it cannot
  benefit. Better discovery, clearer descriptions, and early loading matter most.
- When used well, skills keep the normal audit flow and make it more thorough —
  more checks, more tool calls, better-structured reports — without reinventing it.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Agent skill | A reusable folder of audit instructions the agent can load on demand. |
| SKILL.md | The required instruction file inside a skill, with name, description, and steps. |
| Discovery vs. activation | Seeing a skill's name first, then loading its full text only if relevant. |
| EVMBench | A test set of 40 real audits with 120 known bugs used to score agents. |
| Detect Score | How many of the 120 known bugs the agent correctly found. |
| Disclosure Precision | Share of the agent's reported findings that turned out to be real bugs. |
| Detect Award | Dollar value of the bugs found, weighting severe bugs more heavily. |
| Backend model vs. harness | The smart language model versus the surrounding agent app that runs it. |
| Static analysis (Slither) | Reading code without running it to flag risky patterns automatically. |
| Milestone gate | A checkpoint that forces validation before moving to the next audit stage. |
