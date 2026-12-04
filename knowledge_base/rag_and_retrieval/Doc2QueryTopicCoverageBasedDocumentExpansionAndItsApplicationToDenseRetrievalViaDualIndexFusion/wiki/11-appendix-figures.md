[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix Figures: Fusion Weight and Full Prompts
**In one sentence:** This chunk shows Figure 4 on fusion-weight effects across expansion methods plus the full Doc2Query++ prompts for keyword selection and topic-coverage multi-query generation with a worked example.
## Key points
- Figure 4 plots retrieval performance against fusion weight α (0.0–1.0) for the expanded-queries index across document expansion methods.
- Compared curves in the figure include Doc2Query, Doc2Query-- zero-shot, Doc2Query-- few-shot, Doc2Query++ (ours), and Text Only (α=0.0).
- Panel (b) of Figure 4 covers FiQA-2018; the x-axis is labeled "(fusion weight for expanded queries index)".
- Appendix A provides full prompts for query generation, including topic name refinement (Section 3.1.2), keyword selection (Section 3.2), and topic-coverage multi-query generation (Section 3.3).
- The keyword-selection prompt instructs the model to select up to [final keyword num] keywords from only the candidate set of topic-level + document-level keywords, excluding broad or less relevant ones.
- The topic-coverage multi-query generation prompt asks for 3 queries per passage that collectively cover the given topics using the given keywords, with Passage, Topics, and Keywords as inputs.
- The worked few-shot Example 1 uses an index-fund investing passage with Topics "Index-fund investing, Dollar-cost averaging, Investment horizon planning" and 3 generated queries on dollar-cost averaging, transition timing, and long-term vs panic selling.
- Few-shot examples for topic refinement and topic-coverage multi-query generation are hosted at https://anonymous.4open.science/r/doc2queryPlusPlus-41BB/.
---
## Figure 4: impact of fusion weight α
**Covers:** Figure 4 caption and axis labels, panels including (b) FiQA-2018

Figure caption (verbatim):

> "Figure 4: Impact of fusion weight 𝛼 on retrieval performance across different document expansion methods."

Axes and legend entries visible in the chunk:

| Element | Text in chunk |
|---|---|
| X-axis | "(fusion weight for expanded queries index)", ticks 0.0–1.0 |
| Legend/curves | Doc2Query, Doc2Query-- Zero-shot, Doc2Query-- Few-shot, Doc2Query++ (Ours), Text Only (=0.0) |
| Panel | "(b) FiQA-2018" |
| Y-axis fragments | 0.60, 0.58, 0.28, 0.26 |

## Appendix A: full prompts for query generation
**Covers:** Appendix A intro, keyword selection prompt, Section A.3 multi-query generation prompt and Example 1

Intro (verbatim, lines 29–35, 41–43):

> "Here, we provide all the prompts used in Doc2Query++, including prompts for topic name refinement (described in Section 3.1.2), Keywords Selection (describe in Section 3.2), and Topic-Coverage Multi-Query Generation (described in Section 3.3)."

> "Furthermore, we provide the fewshot examples of all the datasets used in topic refinement and topic-coverage multi-query generation in the anonymous github."

Anonymous repo (verbatim):

> "https://anonymous.4open.science/r/doc2queryPlusPlus-41BB/"

### Prompt template for keyword selection

Verbatim template:

> "Prompt Template for Keyword Selection"
> "You will receive a document along with a set of candidate keywords. Your task is to select the keywords that best align with the core theme of the document. Exclude keywords that are too broad or less relevant. You may list up to [final keyword num] keywords, using only the keywords in the candidate keyword set:"
> "Document: [DOCUMENT]"
> "Candidate keyword set: [Topic-Level Keywords + Document-Level Keywords]"
> "Final Keywords:"

### A.3 Prompt for topic-coverage multi-query generation

Verbatim template:

> "A.3 Prompt for Topic-Coverage Multi-Query Generation"
> "Few-shot Template for Multi-Query Generation from Document and Keywords"
> "You are an expert assistant in crafting search queries for a given passage that cover specified topics and make use of given keywords. The following are some examples:"

Worked Example 1 (verbatim content):

- Article passage on index-fund investing, market dips, "Buy low, sell high", 5–8 year horizon, dollar cost averaging.
- Topics: "Index-fund investing, Dollar-cost averaging, Investment horizon planning"
- Keywords: 'index fund, long-term investment, market dips, "buy low, sell high", "don't lose money", medium-term horizon (5–8 years), cash/short-term bonds, panic selling, monthly contributions, dollar cost averaging'
- Generated Queries:
  - "How does dollar cost averaging help with index fund investing during market dips?"
  - "When should I transition from index funds to cash or short-term bonds for medium-term goals?"
  - "What are the benefits of long-term investment strategy versus panic selling during market downturns?"

Task block (verbatim):

> "Your Task: Now generate 3 relevant queries for this passage that collectively cover specified topics by using given keywords: Passage: <document 𝑑> Topics: <topics 𝑇𝑑> Keywords: <keywords 𝐾𝑑> Queries:"

Examples 2–6 are listed by heading only ("Example 2 ... Example 6 ...") with bodies not present in this chunk.
