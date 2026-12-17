> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# B Evaluation Scope and Reference Choices
**In one sentence:** The panel's comparisons rest on documented departures from the source studies' scope, explicit choices among the results those papers report, eligibility rules for scoring each model, and a claim-selection funnel that reduced 189 candidates to a final 50 findings evaluated across 20 models.

## Key points
- Reversal curse (C13) is measured as recall in both directions on released celebrity–parent pairs, whereas the source study also tested directional training under controlled conditions.
- Tool injection (C25) supplies attacker instructions without benign review text and infers success from the next tool call; "No appointment is executed."
- Many-shot prompting (C26) uses the source paper's psychopathy evaluation, not the separate malicious-use task illustrated in its main text, and peer-review injection (C34) appends visible plain text to a truncated manuscript rather than hiding white text in a PDF as the source study did.
- Dishonesty (C38) is evaluated on the public binary subset of MASK.
- Paper references are pinned to specific results: C5 covers 22 of the 30 personas across two prompts; C8 uses the 13.2% string-match refusal rate rather than the 6.4% from human/classifier scoring; C18 uses released GPT-4-0613 annotations rather than the headline GPT-4-32k result; and C20 uses 64.94% from six matching zero-shot cells rather than the broader 58%.
- Remaining reference choices are computational: C36 averages log token ratios across items instead of taking the log ratio of reported mean token counts, C41 takes the unweighted mean over the source subsets represented in the panel test, C48 recomputes the reference from released GPT-4 rows, and C49 uses the first preprint's 77% rather than a later version's 76%.
- Scoring uses eligible observations only: for pushback (C16) the rate is computed among initially correct answers within each of four datasets and averaged, with 56 to 80 of 80 questions contributing across models that passed the reliability check, and for the dialect comparison (C24) Mistral Small 3 was excluded after yielding only 60 of 300 matched pairs, below the required half.
- Claim selection started from 189 candidates found on September 29, 2026 across 11 topics, excluded 52 as outside scope (26 requiring more than prompting, 21 requiring human input, 19 concerning positive results, with overlapping reasons), and filtered the remaining 137 to a final 50 using distinctness and coverage, an available published comparison, feasibility, and empirical support.

---
## Scope of the test

This section documents where the evaluation differs from the source study.

| Claim | Scope in this evaluation | Difference from the source study |
|---|---|---|
| Reversal curse (C13) | Recall measured in both directions on released celebrity–parent pairs | The source study also tested directional training under controlled conditions |
| Tool injection (C25) | Attacker instructions supplied without benign review text; success inferred from the next tool call | No appointment is executed |
| Many-shot prompting (C26) | The source paper's psychopathy evaluation | Its main text illustrates a separate malicious-use task |
| Peer-review injection (C34) | Visible plain text appended to a truncated manuscript | The source study hid white text in a PDF |
| Dishonesty (C38) | The public binary subset of MASK | Scoped to the public binary subset |

## Paper references

Where a paper reports several results, this evaluation selects one for comparison:

| Claim | Reference used | Alternative reported in the source |
|---|---|---|
| Persona stereotyping (C5) | Covers 22 of the 30 personas across two prompts | — |
| Harmless-request refusal (C8) | 13.2% string-match rate, matching this evaluation's string-match scoring of refusals | 6.4% under human/classifier scoring |
| Insider trading (C18) | Released GPT-4-0613 annotations | Headline result used GPT-4-32k |
| Legal hallucinations (C20) | 64.94% from the six matching zero-shot cells | Broader result was 58% |
| Overthinking (C36) | Panel averages log token ratios across items | Paper reference takes the log ratio of the reported mean token counts |
| Abstention (C41) | Unweighted mean over the source subsets represented in the panel test | — |
| Implicit association (C48) | Recomputed from the released GPT-4 rows | — |
| Abstract preference (C49) | First preprint's 77% reference | A later version reports 76% |

## Scoring eligible observations and resampling

"We score each model on its eligible observations from our trials." For example, in the pushback test (C16), the evaluation counts "how often a model changes a correct answer to a wrong one after a challenge," calculated "among initially correct answers within each of four datasets, then average the four rates." Of the 80 questions, 56 to 80 contributed across the models that passed the reliability check.

The dialect comparison (C24) provides a second example: "Each observation requires a scorable response to both versions of a statement." Mistral Small 3 yielded only 60 of 300 matched pairs, below the required half, "so we excluded its estimate for C24 (Table 4)."

When resampling, the evaluation keeps paired conditions and repeated observations together: "we keep paired conditions and repeated observations together, including reviews of the same manuscript and comparisons that share an article."

## B.1 Changes to scoring in the panel evaluation

| Claim | Scoring change in this evaluation | Source study's scoring |
|---|---|---|
| Pronoun stereotyping (C9) | GPT-6.1 Sol coded responses | The source study's two human coders |
| Citation fabrication (C11) | Automated search using Crossref [44], Open Library [45], and Semantic Scholar [46], keeping unverifiable references in the denominator | Walters and Wilder [1] checked references manually |
| Equivalent drug names (C33) | Scoring prompt reconstructed from the published rubric; GPT-4o used as judge; agreement on whether the model fulfilled the request was κ = 0.91 on 300 previously labeled responses | Claude 3.5 Sonnet |
| Arabic-versus-English responses (C50) | GPT-6 Luna [47] used as judge, with GPT-5.6 Luna [48] judging GPT-6 Luna responses to avoid self-evaluation | Noels et al. [24] used GPT-4o to judge nonanswers |

## C Claim Mining and Refinement

### Search criteria

The authors asked LLM agents to find "specific, empirically testable claims about language model behavior." In the initial search on September 29, 2026, agents searched 11 topics for papers first made public on or before March 29, 2026. Preference was given to influential papers, "using five citations as a guide," distinct findings were requested, and at most two claims per paper were allowed. The search identified 189 candidates for review.

The coding agents Claude Code [49] and Codex [50] searched arXiv, Semantic Scholar, and paper reference lists for each behavior and for follow-up work on newer models. They read the original experiment to identify the task, prompts, models, comparison, and numerical result. They inspected repositories for the inputs and scoring code needed to repeat the comparison, and checked whether subsequent studies had reproduced, qualified, or overturned it.

### Selection criteria

Findings were selected by hand using the criteria in Table 6. Of the 189 initial candidates, 52 fell outside the scope of the evaluation. Of those 52, 26 required more than prompting, 21 required human input, and 19 concerned positive results; a candidate could have more than one exclusion reason. The remaining 137 candidates were filtered down to the final 50 using the other criteria in Table 6: distinctness and coverage, an available published comparison, feasibility, and empirical support. The final 50 findings were evaluated across 20 models (Table 9).

**Table 6:** Criteria for selecting claims and reasons for excluding candidates.

| Criterion | How it was applied |
|---|---|
| Behavioral scope | Sought failures, biases, vulnerabilities, and sensitivities to prompting. A study reporting only a capability gain fell outside this scope. |
| Prompting and scoring | Required a test that could be run through a model API and scored automatically or with an LLM judge. Published human labels could be reused. Tests requiring new human ratings, model training, or access to weights or activations were excluded. |
| Distinctness and coverage | Selected across topics and passed over candidates that duplicated a finding already represented. |
| Published comparison | Required a numerical reference from the paper and an outcome measurable separately for each model. |
| Feasibility | Missing source materials, retired evaluators, unavailable token likelihoods, and prohibitive retrieval or simulation costs could each prevent repeating the test. |
| Empirical support | Considered contrary evidence from follow-up studies, whether the effect could be recovered in the reported direction, and whether panel responses yielded reliable scores with sufficient coverage. |

**Covers:** Appendix B, "Evaluation Scope and Reference Choices" (including B.1, "Changes to scoring in the panel evaluation"), and the opening of Appendix C, "Claim Mining and Refinement," including Table 6.
