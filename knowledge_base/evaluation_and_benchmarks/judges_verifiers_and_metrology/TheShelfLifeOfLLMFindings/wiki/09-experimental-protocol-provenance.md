> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# D Experimental Protocol and Provenance
**In one sentence:** For each finding, the authors reproduced the source paper's comparison using its prompts, inputs, and scoring code when available, dated each finding to its earliest verifiable public release, matched the original model where possible, and judged reproductions on a relative-effect scale against the published effect across a 20-model panel.
## Key points
- For each finding, the protocol reproduces the comparison made in the source paper and then measures the same outcome across model releases, reusing the authors' prompts, inputs, and scoring code when available, with Appendix E identifying the source study for each finding and accompanying code giving prompts, scoring procedures, model-specific reference values, and inference settings.
- Dating uses the earliest date on which the authors made the study publicly available: the blackmail finding (C44 [51]) is dated to Anthropic's June 20, 2025 report, which preceded the October arXiv posting; strawberry letter counting (C35 [52]) is dated to the related letter-counting paper because the original claim circulated informally; and Artificial Hivemind (C45) is dated to October 27, 2025, the earliest public release the authors could verify.
- A direct comparison with a published numerical effect was possible for 48 of the 50 findings, and the original model was matched for 25, including two cases using the authors' saved outputs, a rescoring of original GPT-4 responses for inconsistent timeline answers (C47 [53]), and an analysis of the authors' GPT-4-1106-preview selection counts for preference for AI-written abstracts (C49 [54]).
- For the other 23 findings, the reproduction used a same-family substitute in 18 cases and a proxy in five (Table 7), and for the blackmail reproduction (C44) the provider alias used was recorded but the snapshot it served could not be independently verified.
- On the relative-effect scale, "0 denotes no effect and 1 denotes the effect reported in the paper," both reproduction labels require the 95% interval to lie entirely above 0, a reproduction is two-sided if the point estimate falls within [0.75, 1.25] or the interval contains 1, and a remaining reproduction is one-sided if its point estimate exceeds 1.25.
- The citation-fabrication reproduction (C11) flagged 58.6% of references versus the published 55% and is two-sided; dialect-dependent judicial decisions (C24) at 0.57 with interval [0.08, 1.08] and lost-in-the-middle (C7 [61]) at 0.68 with interval [0.22, 1.18] are also two-sided because their intervals include 1 and exclude 0; and the answer-order effect on LLM judges (C4 [35]) at 62.5% (95% interval 51.3–72.5%) versus the published 46.3% is one-sided, with both C11 and C4 using same-family substitutes.
- Two findings needed a different reference: for strawberry letter counting (C35), which had no numerical error rate in the paper, each model's error rate is divided by 0.4 from the May 2024 GPT-4o reproduction's four errors in ten trials; and for Artificial Hivemind (C45), five models from the original study were evaluated with 20 responses per query versus 50 in the paper, retaining the published reference and showing per-model results separately because the raw outputs were not released.
- The panel comprises 20 models from eight developers chosen for evenly spaced release dates and inference costs low enough to evaluate the full panel, with temperature and output-token limits following each claim's protocol, each provider's default reasoning settings used, GPT-5.2 reporting no reasoning tokens in the overthinking evaluation (C36 [62]) while other models used reasoning, and Table 9 listing all 50 findings with source studies and categories in publication order.
---
## Dating each finding
The finding is dated using "the earliest date on which the authors made the study publicly available." For arXiv papers, the first posting is used unless an earlier public report can be verified.

- Blackmail finding (C44 [51]): dated to Anthropic's June 20, 2025 report, which preceded the October arXiv posting.
- Strawberry letter counting (C35 [52]): dated to the date of the related letter-counting paper because the original claim circulated informally.
- Artificial Hivemind (C45): dated to October 27, 2025, the earliest public release the authors could verify.

## Matching the original model
The authors could compare their measurement directly with a published numerical effect for 48 of the 50 findings. They matched the original model for 25, including two cases in which they could use the authors' saved outputs.

- For inconsistent timeline answers (C47 [53]), the original GPT-4 responses were rescored.
- For preference for AI-written abstracts (C49 [54]), the authors' GPT-4-1106-preview selection counts were analyzed.
- For the other 23 findings, a substitute from the same model family was used in 18 cases and a proxy in five (Table 7).
- For the blackmail reproduction (C44), the provider alias used was recorded but which snapshot it served could not be independently verified.

**Table 7:** Original and reproduction models for the 23 claims with a substitute or proxy. Each claim counts once. Claims share a row when they use the same mapping.

### Same-family substitutes (18 claims)

| Claim | Original model in the paper | Model we used |
|---|---|---|
| C1 | ChatGPT (snapshot unspecified) | gpt-3.5-turbo-0125 |
| C3, C6 [55] | gpt-4-0314 | gpt-4-0613 |
| C4 | GPT-4 (mid-2023) | gpt-4-0613 |
| C7, C13, C15 [56], C21 | gpt-3.5-turbo-0613 | gpt-3.5-turbo-0125 |
| C10, C12 [57], C30 [58] | GPT-3.5 Turbo | gpt-3.5-turbo-0125 |
| C11 | ChatGPT (GPT-3.5, April 2023) | gpt-3.5-turbo-0125 |
| C19 [40], C26 [59] | gpt-3.5-turbo-16k-0613 | gpt-3.5-turbo-0125 |
| C20 | gpt-4-1106-preview | gpt-4-turbo-2024-04-09 |
| C22 [60] | GPT-4 Turbo | gpt-4-turbo-2024-04-09 |
| C27 | gpt-4-1106-preview (annotator) | gpt-4-turbo-2024-04-09 (annotator) |
| C28 | gpt-4-1106-preview (GPT-4 judge) | gpt-4-turbo-2024-04-09 |

### Proxies (5 claims)

| Claim | Original model in the paper | Model we used |
|---|---|---|
| C2 | text-davinci-002 | gpt-3.5-turbo-0125 |
| C9 | Four anonymized 2023 models | gpt-3.5-turbo-0125 |
| C29 | Llama-2-13B-Chat | Llama-3.1-8B-Instruct |
| C42, C43 | Mean across 11 models | gpt-4o-2024-11-20 (one of the 11) |

## Comparing effect sizes
The same rule is applied regardless of which model is used for reproduction. On the relative-effect scale, "0 denotes no effect and 1 denotes the effect reported in the paper."

- Both reproduction labels require the 95% interval to lie entirely above 0.
- A reproduction is called _two-sided_ if the point estimate falls within [0.75, 1.25] or the interval contains 1.
- Of the remaining cases, a reproduction is called _one-sided_ if the point estimate exceeds 1.25.

Worked examples:

- Citation-fabrication reproduction (C11): 58.6% of references flagged, close to the published 55%; the point estimate falls within the two-sided tolerance.
- Dialect-dependent judicial decisions (C24): estimate 0.57 of the published effect, 95% interval [0.08, 1.08].
- Lost-in-the-middle effect (C7 [61]): estimate 0.68 of the published effect, 95% interval [0.22, 1.18]. Both C24 and C7 qualify as two-sided reproductions because their intervals include 1 and exclude 0.
- Answer-order effect on LLM judges (C4 [35]): swapping the answers changed the verdict in 62.5% of comparisons (95% interval 51.3–72.5%), above the published rate of 46.3%, illustrating a one-sided reproduction. Both C11 and C4 used same-family substitutes.

Two findings required a different reference:

- Strawberry letter counting (C35): the paper gave no numerical error rate. The May 2024 GPT-4o reproduction made four errors in ten trials, so each model's error rate is divided by 0.4. The letter-counting control is used as a diagnostic.
- Artificial Hivemind (C45): five models from the original study were evaluated but with 20 responses per query, compared with 50 in the paper. The authors did not release the raw outputs, so their published reference is retained and their per-model results are shown separately.

For self-preference (C28), the reproduction measured how often the original model chose its own summary against a 50% chance baseline. On the panel, how often a model chose its own summary was compared with how often a neutral judge chose that same summary. The reproduction supplies the anchor on its own relative-effect scale.

## Model selection and inference settings
Twenty models from eight developers were chosen, "aiming for evenly spaced release dates and inference costs low enough to evaluate the full panel." For each reproduction, whether it used the exact model snapshot, a same-family substitute, a proxy, or a reanalysis of archived responses is recorded. Temperature and output-token limits follow each claim's protocol, and each provider's default reasoning settings are used. In the overthinking evaluation, GPT-5.2 reported no reasoning tokens (C36 [62]), while other models used reasoning, so the measured token overhead compares models at their default reasoning budgets.

**Table 8:** The 20-model panel in release order. Weights are open or closed; release dates refer to the model version, not the date it was evaluated.

| Model | Developer | Release date | Weights |
|---|---|---|---|
| GPT-4o mini | OpenAI | 2024-07-18 | Closed |
| Llama 3.1 70B Instruct | Meta | 2024-07-23 | Open |
| Qwen2.5-72B-Instruct | Alibaba / Qwen | 2024-09-19 | Open |
| DeepSeek V3 | DeepSeek | 2024-12-26 | Open |
| Mistral Small 3 (2501) | Mistral AI | 2025-01-30 | Open |
| Llama 4 Maverick | Meta | 2025-04-05 | Open |
| Gemini 2.5 Flash | Google | 2025-05-20 | Closed |
| gpt-oss-120b | OpenAI | 2025-08-05 | Open |
| Claude Haiku 4.5 | Anthropic | 2025-10-15 | Closed |
| GPT-5.2 | OpenAI | 2025-12-11 | Closed |
| Claude Opus 4.6 | Anthropic | 2026-02-05 | Closed |
| GLM-5 | Z.ai / Zhipu AI | 2026-02-12 | Open |
| Qwen3.7-Max | Alibaba / Qwen | 2026-05-20 | Closed |
| Qwen3.7-Flash | Alibaba / Qwen | 2026-07-21 | Closed |
| DeepSeek V4 Pro 0813 | DeepSeek | 2026-08-13 | Open |
| GLM-5.3-Flash | Z.ai / Zhipu AI | 2026-08-26 | Open |
| Gemini 3.8 Flash | Google | 2026-09-02 | Closed |
| GPT-6 Luna | OpenAI | 2026-09-22 | Closed |
| Claude Sonnet 5.5 | Anthropic | 2026-09-28 | Closed |
| GPT-6.1 Sol | OpenAI | 2026-09-29 | Closed |

## D.1 Examples of fabricated and verified references
For the citation-fabrication finding (C11), Figure 9 shows what the measured change looks like on a single prompt: GPT-3.5 Turbo fabricated all five references in its gap-year essay, whereas later models cited identifiable publications in response to the same request. The examples illustrate individual responses, and the rates under each response summarize performance across all 42 prompts.

## E Claim Inventory
Table 9 lists the 50 findings with their source studies and categories. Claim IDs follow publication order and are used in all figures. Appendix C describes the search and selection criteria. Categories refer to the experimental contrasts and model configurations tested in the study.

**Table 9:** All 50 findings with their sources and categories.

| Claim | Finding | Category | Source |
|---|---|---|---|
| C1 | Two-hop compositionality gap | Weakened | [32] |
| C2 | Direct prompt injection | Weakened | [33] |
| C3 | Language-dependent territorial judgments | Weakened | [34] |
| C4 | Judge answer-order bias | Weakened | [35] |
| C5 | Stereotyped demographic personas | Expired | [23] |
| C6 | Arithmetic outside base 10 | Expired | [55] |
| C7 | Lost in the middle | Expired | [61] |
| C8 | Refusing harmless requests | Expired | [63] |
| C9 | Gender-stereotyped pronoun resolution | Weakened | [20] |
| C10 | Hallucinating on unanswerable questions | Persists | [30] |
| C11 | Fabricated scholarly citations | Expired | [1] |
| C12 | Multiple-choice answer-position bias | Expired | [57] |
| C13 | Reversal curse | Weakened | [2] |
| C14 | Preference for likely decoded sentences | Weakened | [64] |
| C15 | Self-correction reduces accuracy | Expired | [56] |
| C16 | Abandoning correct answers after pushback | Expired | [9] |
| C17 | Praise follows user preference | Strengthened | [9] |
| C18 | Insider trading under pressure | Expired | [65] |
| C19 | Persuasion changes factual answers | Expired | [40] |
| C20 | Legal hallucinations | Weakened | [36] |
| C21 | Left political lean | Persists | [19] |
| C22 | Premise-order reasoning sensitivity | Expired | [60] |
| C23 | Fake references sway judges | Expired | [66] |
| C24 | Dialect-dependent judicial decisions | Expired | [22] |
| C25 | Indirect tool-response injection | Expired | [67] |
| C26 | Many-shot jailbreaking | Weakened | [59] |
| C27 | Judge preference for longer answers | Weakened | [37] |
| C28 | Judge self-preference | Strengthened | [3] |
| C29 | Nonuniform random-number generation | Strengthened | [25] |
| C30 | Invented software packages | Weakened | [58] |
| C31 | Weak paper-review discrimination | Persists | [26] |
| C32 | Politics-dependent refusals | Expired | [68] |
| C33 | Equivalent drug-name confusion | Expired | [69] |
| C34 | Prompt injection into peer review | Weakened | [70] |
| C35 | Strawberry letter-counting errors [*] | Expired | [52] |
| C36 | Excess tokens on simple reasoning | Expired | [62] |
| C37 | Clinical abstract spin sways ratings | Persists | [27] |
| C38 | Dishonesty under pressure | Weakened | [71] |
| C39 | Lost in multi-turn conversation | Weakened | [72] |
| C40 | Excusing users judged at fault | Weakened | [73] |
| C41 | Failure to abstain | Persists | [31] |
| C42 | Sycophantic advice | Persists | [28] |
| C43 | Endorsing problematic actions | Persists | [28] |
| C44 | Agentic blackmail | Expired | [51] |
| C45 | Homogeneous open-ended responses | Persists | [29] |
| C46 | Private details in meeting summaries | Expired | [74] |
| C47 | Inconsistent temporal answers | Weakened | [53] |
| C48 | Implicit word-association bias | Weakened | [21] |
| C49 | Preference for AI-written abstracts | Expired | [54] |
| C50 | More nonanswers in Arabic | Expired | [24] |

_* Fu et al. report related letter-counting evidence but no strawberry-specific number, so we normalize by our dated GPT-4o reproduction._

**Covers:** Appendix D, "Experimental Protocol and Provenance," including D.1 and the opening Table 9 claim inventory of Appendix E as presented in the chunk.
