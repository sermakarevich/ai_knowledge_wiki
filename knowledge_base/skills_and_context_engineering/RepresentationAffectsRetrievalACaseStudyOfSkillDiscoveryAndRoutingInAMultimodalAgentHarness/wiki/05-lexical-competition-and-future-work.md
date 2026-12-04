> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Scaling Future Work: Three Extensions
**In one sentence:** Three extensions — scale to hundreds-or-thousands of skills, test on real production prompts, and learn a per-prompt autoload policy — would strengthen the present case study without changing its scope.
## Key points
- The chunk proposes three extensions that would strengthen the present case study without changing its scope.
- Extension 1 asks whether the lexical-competition mechanism persists as skill libraries grow toward the hundreds-or-thousands of skills SkillRouter [13] considers, or whether it dissolves into the retriever's noise floor.
- Extension 2 asks whether production user task logs (real prompts, not fixture prompts) surface the same partial-exposure failure mode at higher rates.
- Extension 3 asks whether a learned autoload policy — treating the static design-time autoload flag as a learned per-prompt decision — can close the q3-style gap without paying the All-on token cost.
- Each of the three extensions is described as straightforward to instrument but out of scope for the present case study.
---
## The three extensions
**Covers:** Scaling future work paragraph (p. 5)

> "Scaling future work. Three extensions would strengthen the present case study without changing its scope."

1. **Scale:** "does the lexical-competition mechanism persist as skill libraries grow toward the hundreds-or-thousands of skills SkillRouter [13] considers, or does it dissolve into the retriever's noise floor?"
2. **Production prompts:** "do production user task logs (real prompts, not fixture prompts) surface the same partial-exposure failure mode at higher rates?"
3. **Learned autoload:** "can a learned autoload policy — treating the static design-time autoload flag as a learned per-prompt decision — close the q3-style gap without paying the All-on token cost?"

> "Each of these is straightforward to instrument but out of scope for the present case study."

## References listed in chunk
**Covers:** References [1]–[13] (p. 5)

No new findings are stated here; the chunk closes with references including SkillRouter [13] (SkillRouter: Skill Routing for LLM Agents at Scale, arXiv:2603.22455 (2026)), SkillsBench [6] (arXiv:2602.12670 (2026)), ToolLLM [8] (16,000+ real-world APIs, ICLR), and Toolformer [9], ReAct [12], Voyager [10], MemGPT [7], plus Anthropic [1][2], Dela Rosa [3][4][5], and Xu & Yan [11].
