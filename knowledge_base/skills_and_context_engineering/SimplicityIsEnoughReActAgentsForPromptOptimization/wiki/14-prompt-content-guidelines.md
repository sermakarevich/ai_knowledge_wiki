[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Prompt Content Guidelines: What to Include (Examples of Good Practice)
**In one sentence:** Optimized multi-hop summaries should include only the facts, entities, and bridge terms that establish the multi-hop link and enable the next retrieval query, formatted as `Title | key facts` lines with no final answer or reasoning section.
## Key points
- When a question links multiple entities, include the facts that establish the link (e.g., Tamasin Day-Lewis family relation to Daniel Day-Lewis plus his actor/citizenship fact).
- When a question implies a genre or term connection, surface that genre/term from the passage to cue the next hop (e.g., Rammstein entry surfacing "Neue Deutsche Harte" as the next-hop query cue).
- When a question asks about geographic nativity of two taxa, include both nativity statements (e.g., Stachyurus native to Himalayas/eastern Asia plus Corylopsis native to eastern Asia including China, Japan, Korea, Himalayas).
- Never produce a final answer statement or a separate "reasoning" section in the summary output.
- Never invent facts not in the passages; instead expose bridge terms that guide retrieval for missing supporting facts.
- Exclude unrelated passages and extraneous biographical details that do not support the multi-hop link.
- Before submitting, check that all and only relevant passages are included, key next-hop entities/relations/terms are surfaced, a retrieval module could form an effective follow-up query, and output is only `Title | key facts` lines.
---
## What to include — good-practice patterns
**Covers:** What to include in optimized prompts, with good-example patterns

- If the question links multiple entities, include the facts that establish the link. Example pattern:
  - `Tamasin Day-Lewis | English television chef and food critic; daughter of Cecil Day-Lewis and Jill Balcon; sister of actor Daniel Day-Lewis.`
  - `Daniel Day-Lewis | English actor who holds British and Irish citizenship.`
- If the question implies a genre/term connection, surface the genre/term from the passage to cue the next hop. Example pattern:
  - `Rosenrot | Fifth album by German Neue Deutsche Harte band Rammstein.`
  - Note in chunk: "(This hints to query the genre "Neue Deutsche Harte" and its origin.)"
- If the question asks about geographic nativity of two taxa, include both nativity statements. Example pattern:
  - `Stachyurus | Native to the Himalayas and eastern Asia.`
  - `Corylopsis | Native to eastern Asia (notably China; also Japan, Korea, Himalayas).`

## What to avoid
- "Do not produce a final answer statement."
- "Do not include a separate "reasoning" section."
- "Do not invent facts not present in the passages; instead, expose bridge terms that guide retrieval for missing supporting facts."
- "Do not include unrelated passages or extraneous biographical details that do not support the multi-hop link."

## Quality checklist before submitting
- "Have you included all and only the passages that are relevant to the question?"
- "Have you surfaced the key entities/relations/terms that enable the next hop?"
- "Would a retrieval module be able to form an effective follow-up query from your summary?"
- "Is the output only the summary, formatted as Title | key facts lines?"

## Output contract in this chunk
- "Return only the "summary" content as specified above (no additional fields)."
- Chunk labels the next prompt header as `summarize2`: "Given the fields 'question', 'context', 'passages', produce the fields 'summary'."

## Adjacent HoVer prompt material present in the same chunk
- Section header in chunk: `M.2 HoVer` / `ReAPO (GPT-5 optimizer)` / "Used in Tables 2, 6, 8, 15."
- `create_query_hop2`: hop-2 query generator; amendments include exact quoted canonical disambiguated titles (e.g., "Roxie Hart (film)", "2005 Nasdaq-100 Open - women's doubles", "Best Foot Forward (musical)"), avoiding generic list/franchise pages unless explicitly the target, and including 1–2 bridge entities.
- `create_query_hop3`: hop-3 query generator; favors exact disambiguated titles with parenthetical types and years, includes at least two verbatim quoted terms when `Query_terms_next_hop` is provided in summary_2, and bridges with unique identifiers such as award names, competition years, or cast/crew names.
- `summarize1` (ReAPO): first-hop evidence condenser; extracts entities and candidate Wikipedia titles exactly as titled, prioritizes people/work titles/organizations/places/competitions/awards, normalizes misspellings (e.g., "Elana Shaddow" -> "Elena Shaddow"), lists missing counterpart entities as MISSING, with schema `Entities / Candidate_titles / Aliases_or_Diacritics / Missing_targets / Key evidence`.
- `summarize2` (ReAPO): hop-2 evidence condenser; prefers canonical disambiguation forms such as (film), (album), (song), (novel), (band), (tennis), (TV series) plus year qualifiers, penalizes generic/franchise/list pages, adds disambiguators for homonyms; schema `Confirmed_titles / New_titles_from_hop2 / Aliases / Remaining_missing_targets / Query_terms_next_hop / Evidence`.
- `GEPA (GPT-5 optimizer)` / "Used in Table 2.": `create_query_hop2` takes claim + summary_1 to produce query; `create_query_hop3` takes claim + summary_1 + summary_2 to output exactly one query field, with worked domain guidance (Spaceballs vs. Planes Trains and Automobiles, Comair/British Airways stakes, The Lay of the Land, Disneynature corrections, Adam Guettel awards, Rose of the World) carried over verbatim from the chunk body.
- `summarize1` (GEPA tail, truncated in chunk): "Given the fields 'claim' and 'passages', produce the field 'summary'"; goal is a concise retrieval-oriented statement extracting key supported facts, identifying exact missing pieces, and explicitly naming likely entities, alternate names, and query terms "even if not present in the passages" — chunk text cuts off mid-sentence at this point.
