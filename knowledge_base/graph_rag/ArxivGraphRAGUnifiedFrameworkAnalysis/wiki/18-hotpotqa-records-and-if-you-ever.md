> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# HotpotQA Records and If You Ever
**In one sentence:** HippoRAG fails by missing key entities and by Personalized PageRank retrieving frequency-matched but semantically irrelevant chunks, while Raptor fails through low-quality generic cluster summaries and LGraphRAG fails through Entity and Occurrence operators that prioritize surface-level frequency over semantic relevance.
## Key points
- HippoRAG misses the key entity `[If You Ever Get Lonely]` and extracts only `[Lyric Street Records]` for the question "If You Ever Get Lonely was covered by what Lyric Street Records-affiliated band?", so it retrieves insufficient chunks and cannot provide a correct answer.
- HippoRAG correctly extracts `[Grown-Ups, 'Allo 'Allo!, actor]` for "Grown-Ups starred the actor who was best known for which role on "'Allo 'Allo!"?" yet its Personalized PageRank retriever favors chunks where entities appear frequently, returning generic film/episode-list chunks that lead to the wrong answer `[Captain Hans Geering]`.
- The mechanism blamed for HippoRAG (b) is frequency without semantic relevance: Personalized PageRank prefers chunks with frequent entity mentions regardless of whether content matches question intent.
- Raptor's key failure reason is low-quality cluster summaries: chunks grouped by similarity mention various loosely related facts (e.g. related facts about scorers in 2023), and LLM summarization produces generic or fragmented summaries that fail to capture key information needed for a precise answer.
- LGraphRAG's Entity operator fails by retrieving irrelevant community reports: for the Verge/Fortune liquidation/balance-sheet/market-maker question it extracts `[the verge, Google, mastercard, …]`, prioritizes communities with frequent "Google" mentions, and outputs `[Google]` instead of `[Alameda Research]`.
- LGraphRAG's Occurrence operator fails by retrieving irrelevant chunks: for the Wired/Cnbc invite-only deal-system question it extracts `[(OpenAI, pricing schema), (eater, wine), (green monday, newegg)]`, retrieves chunks with high-frequency `("OpenAI", "pricing schema")` about token/usage pricing and $700,000 per day compute costs, and incorrectly answers "OpenAI".
- Across both LGraphRAG cases the stated root cause is the same: reliance solely on surface-level entity/relationship co-occurrence frequency while ignoring semantic/contextual relevance.
---
## HippoRAG (a) Miss key entities
**Covers:** HotpotQA — "If You Ever Get Lonely" case, Figure 19(a)

| Field | Exact value from chunk |
|---|---|
| Question | If You Ever Get Lonely was covered by what Lyric Street Records-affiliated band? |
| Extracted Entities | [Lyric Street Records] |
| Miss Entity | [If You Ever Get Lonely ] |
| HippoRAG's Output | "The answer is not provided in the text. The text only talks about Kevin Denney, his music, and paleontology in Kentucky, but does not mention a specific Lyric Street Records-affiliated band that covered the song." |

> "Since HippoRAG fails to extract the latter, it retrieves chunks that are insufficient to provide a correct answer."

## HippoRAG (b) Irrelevant chunks by Personalized PageRank
**Covers:** HotpotQA — "Grown-Ups" / "'Allo 'Allo!" case, Figure 19(b)

| Field | Exact value from chunk |
|---|---|
| Question | Grown-Ups starred the actor who was best known for which role on "'Allo 'Allo!"? |
| Extracted Entities | [Grown-Ups, 'Allo 'Allo!, actor] |
| Retrieved chunk 1 | Grown-Ups is a 1980 British BBC television film devised and directed by Mike Leigh. |
| Retrieved chunk 2 | It stars Lesley Manville, Philip Davis, Brenda Blethyn, Janine Duvitski, Lindsay Duncan and Sam Kelly. |
| Retrieved chunk 3 | The following is a list of episodes for the British sitcom "'Allo 'Allo!" that aired from 1982 to 1992. |
| HippoRAG's Output | "According to the text, Nicholas Frankau, who played the role of Flt. Lt. Carstairs in "'Allo 'Allo!", is best known for that role." |
| Answer | [Captain Hans Geering] |

> "its chunk retriever strategy—Personalized PageRank—tends to favor chunks where these entities appear frequently, regardless of whether the content is semantically relevant to the question."
> "As a result, the retrieved chunks may not align with the actual intent of the question, leading to an incorrect final answer."

## Raptor: Low-quality cluster summaries
**Covers:** Figure 20 case

> "The key failure reason of Raptor:"
> "Low-quality cluster summaries. As illustrated in Figure 20, Raptor retrieves cluster summaries generated from groups of similar chunks."
> "However, chunks within the same cluster may mention various loosely related facts that are topically related facts about scorers in 2023, which are too general to provide a precise answer."
> "When summarizing such content, the LLM tends to produce generic or fragmented summaries that fail to capture the key information required to answer the question."

## LGraphRAG (I) Irrelevant community reports by Entity operator
**Covers:** MultiHopQA — Verge/Fortune liquidation case, Figure 21

| Field | Exact value from chunk |
|---|---|
| Question | What entity, discussed in articles from both The Verge and Fortune, was involved in implementing a system to prevent liquidation due to software issues, took on losses to maintain another company's balance sheet, and claimed to have acted legally in its business practices as a customer, payment processor, and market maker? |
| Retrieved Entities | [the verge, Google, mastercard, …] |
| Retrieved communities header | Google Community: Influence, Innovation, and Ethical Concerns |
| Retrieved community bullets | Ø Google's Influence in the Technology Industry; Ø Google's AI Capabilities; Ø Google's Partnerships and Collaborations; Ø Google's Impact on the Technology Industry; Ø Google's Potential for Bias and Misuse |
| LGraphRAG's Output | [Google] |
| Answer | [Alameda Research] |

> "Irrelevant community reports retrieved by Entity operator."
> "It then applies the Entity operator to retrieve communities whose reports contain these entities. Among them, communities with frequent mentions of "Google" are prioritized."
> "However, these retrieved communities turn out to be irrelevant to the actual question, as the method relies solely on surface-level entity frequency while ignoring semantic relevance."

Verbatim entity list from analysis text: `[“The Verge”, “Google”, “Mastercard”, · · · ]`.

## LGraphRAG (II) Irrelevant chunks by Occurrence operator
**Covers:** MultiHopQA — Wired/Cnbc invite-only deal-system case, Figure 22

| Field | Exact value from chunk |
|---|---|
| Question | Which company, featured in articles from both Wired and Cnbc \| World Business News Leader, introduced an invite-only deal system during a summer event for its members and is also considered to provide a life-changing opportunity for its sellers? |
| Retrieved Relationships | [(OpenAI, pricing schema), (eater, wine), (green monday, newegg)] |
| Retrieved chunk excerpt | "Will that fact lead startups building modern AI tools to pursue more traditional SaaS pricing? (The OpenAI pricing schema based on tokens and usage led us to this question.) The trajectory of usage-based pricing has organically aligned with the needs of large language models, given that there is significant variation in prompt/output sizes and resource utilization per user. OpenAI itself racks upward of $700,000 per day on compute, so to achieve profitability, these operation costs …" |
| LGraphRAG answer | OpenAI (incorrect) |

> "Irrelevant chunks retrieved by Occurrence operator."
> "It then applies the Occurrence operator to retrieve chunks that contain the relationship ("OpenAI", "pricing schema") with high frequency."
> "The key reason is that the retrieved chunks, despite their frequent mentions of certain relationships, are not semantically relevant to the question."
> "The method relies on co-occurrence frequency rather than actual contextual relevance."

Verbatim relationship list from analysis text: `[(“OpenAI”, “pricing schema”), (“Eater”, “wine”), (‘greenmonday”, “newegg”)]`.

**Covers:** HotpotQA case records and qualitative examples (Figures 19, 20, 21, 22)
