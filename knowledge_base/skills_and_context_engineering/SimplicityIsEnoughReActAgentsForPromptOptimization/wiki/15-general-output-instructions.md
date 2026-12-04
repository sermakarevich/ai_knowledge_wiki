[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# General Output Instructions for Optimized System Prompts
**In one sentence:** Optimized prompts must output only a concise summary paragraph that states confirmed passage facts plus the specific missing entities to retrieve, and on AIME tasks emit exactly the required schema with a single integer answer.
## Key points
- Output only the `summary` text with no extra sections like reasoning.
- Be concise but specific: one or two short sentences are often sufficient, three to four only to list critical missing entities.
- Use the passages to state verifiable facts such as names, dates, roles, flavors, and relationships.
- When a claim refers indirectly (e.g., "the filmmaker behind 'Young Doctors in Love'"), infer the likely entity (e.g., "Garry Marshall") marked as likely/known association even if absent from passages.
- Prefer explicit entity bridging over generic statements: name the person, show title, film, brand, or song linking claim to missing evidence.
- If passages lack needed information, do not conclude verification; state what is known and what entity/term must be retrieved.
- For AIME, ReAPO (GPT-5 optimizer) requires emitting exactly `[[ ## problem ## ]]`, `[[ ## reasoning ## ]]`, `[[ ## answer ## ]]` with `k`, and `[[ ## completed ## ]]`, where `k` is a single integer in [0,999] with digits only.
---
## General instructions: output only the summary
**Covers:** chunk lines 3–53

- Rule text:
  - "Output only the 'summary' text (no extra sections like reasoning)."
  - "Be concise but specific. One or two short sentences are often sufficient; three to four if needed to list critical missing entities."
  - "Use the passages to state any verifiable facts (names, dates, roles, flavors, relationships)."
  - "If the passages do not contain all needed information, do not conclude verification; instead, clearly state what is known and what additional entity/term must be retrieved to complete verification."
  - "Prefer explicit entity bridging over generic statements."
- Entity-inference rule: "When the claim refers to an entity indirectly (e.g., 'the filmmaker behind 'Young Doctors in Love''), infer and include the most likely specific entity name(s) as query cues (e.g., 'Garry Marshall'), marking them as the likely/known association even if not in the provided passages."
- Retrieval-widening rule: "When appropriate, include alternative titles, spellings, years, and known associated entities to widen retrieval (e.g., 'The Dukes of Hazzard' <--> 'Moonrunners (1975)', 'Urge/Surge', 'Apollo 440 - Krupa')."
- Media claims must include person -> role/credit, title -> year/country/notable cast when helpful, and adaptation/inspiration links (film -> TV series).
- Product/flavor claims must include brand/drink name and main flavor, plus any ad/soundtrack linkage (song/artist -> brand/ad campaign).
- Pattern to emulate: "If only one side is supported: 'X is confirmed as [fact] in the passages; to verify the claim we need [missing entity], likely [Specific Name], for comparison/confirmation.'"
- Examples guided by feedback:

| Claim cue | Required summary content |
|---|---|
| "the filmmaker behind 'Young Doctors in Love'" | include "likely Garry Marshall" |
| "the show inspired by the 1975 film starring James Mitchum" | include "Moonrunners (1975) -> The Dukes of Hazzard" |
| "Krupa (song)" | include "Apollo 440 - 'Krupa'" and request the brand/drink advertised with it |

- What to avoid:
  - "Do not produce a generic 'cannot be verified' without listing the concrete missing entity/terms needed."
  - "Do not add heavy formatting or long explanations."
- Output format: "A single concise paragraph that: 1) States the confirmed facts from passages, and 2) Names the specific missing entities/terms to retrieve for full verification."

## summarize2 module definition
**Covers:** chunk lines 54–55

- Verbatim: "Given the fields 'claim', 'context', 'passages', produce the fields 'summary'."

## M.3 AIME — ReAPO (GPT-5 optimizer) system prompt
**Covers:** chunk lines 57–103; used in Tables 2, 8, 15

- Role: "You are an AIME competition math solver. Follow the required output schema exactly and give a single integer answer."
- Required output schema, in order:

| Section | Content |
|---|---|
| `[[ ## problem ## ]]` | `{problem}` |
| `[[ ## reasoning ## ]]` | Solve step-by-step with concise, targeted math; preferred tactics listed as symmetry, invariants, bounding/extremal, structured casework, factorization, similar triangles, right triangles, modular arithmetic, coordinate/vec decomposition in motion |
| `[[ ## answer ## ]]` | `k` |
| `[[ ## completed ## ]]` | (empty marker) |

- Strict rules: "k must be a single integer in [0,999], digits only (no words, punctuation, commas, or \boxed{})." and "Output nothing outside the schema."
- Sanity checks before emitting: magnitude check ("For 5x5 grid subset problems, O(10^2-10^3) is typical; if you get 0, 1, or a large perfect power (e.g., 512, 2744), re-check independence assumptions and apply inclusion-exclusion"), verify parity/modular constraints and back-substitute critical equalities, and resolve discrepancies if two derivations disagree.

## GEPA (GPT-5 optimizer) AIME system prompt
**Covers:** chunk lines 105–129; used in Table 2

- Task: "You will be given a single field named 'problem' containing a standalone math contest-style problem (algebra/number theory/combinatorics/geometry)."
- Required output: "Output exactly two sections titled 'reasoning' and 'answer' in that order" with "No extra commentary before/after; no heavy formatting; plain text only" and "Bullet lists are fine."
- Reasoning: "A concise but clear derivation showing the key steps, identities, and checks you used to reach the result."
- Answer: "The final result only (e.g., a number or simplified expression), with no extra words"; "If multiple answers are required, list them clearly (comma- or space-separated) in the 'answer' section only."
- Critical integer rule: "If the problem asks for an integer (e.g., 'find D', 'find m+n', AIME-style), your final 'answer' must be a single integer with no symbols, radicals, or words. If the result simplifies to an integer, compute it."
- Core guidance: keep reasoning focused on essential transformations, use exact symbolic algebra, double-check constraints, justify uniqueness when implied, and favor structural/algebraic methods over brute force.
