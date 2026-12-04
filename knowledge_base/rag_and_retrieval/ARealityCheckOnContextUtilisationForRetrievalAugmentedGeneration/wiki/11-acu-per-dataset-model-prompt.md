> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# ACU per Dataset, Model, and Prompt
**In one sentence:** Averaged ACU scores across all evidence stances favour 3-shot over 0-shot prompting in most dataset–model combinations, with Llama scoring highest on DRUID (0.84) and Pythia on CounterFact scoring higher with 0-shot (0.32) than 3-shot (−0.05).
## Key points
- Table 11 reports "averaged ACU scores across all evidence stances for each dataset, model and prompt," with "the better performing prompt and corresponding ACU value" marked in bold.
- On CounterFact, Llama scores 0.74 with 3-shot versus 0.57 with 0-shot, so 3-shot is the better prompt for this pair.
- On CounterFact, Pythia scores −0.05 with 3-shot versus 0.32 with 0-shot, making it the only dataset–model pair in the table where 0-shot outperforms 3-shot and the only negative ACU value.
- On ConflictQA, Llama scores 0.71 with 3-shot versus 0.56 with 0-shot, and Pythia scores 0.55 with 3-shot versus 0.50 with 0-shot, so 3-shot is better for both models.
- On DRUID, Llama scores 0.84 with 3-shot versus 0.34 with 0-shot, the highest ACU in the table and the largest 3-shot versus 0-shot gap (0.50).
- On DRUID, Pythia scores 0.25 with 3-shot versus 0.15 with 0-shot, the lowest positive ACU values in the table alongside CounterFact-Pythia.
- The same chunk also contains the verbatim prompt templates of Table 12 (claim-only setting) and Table 13 (claim-plus-evidence setting) for Pythia and Llama, including the True/False/None answer format and the note that "For CounterFact and ConflictQA we omit the 'Claimant' lines."
---
## Table 11: averaged ACU by dataset, model, and prompt
| Dataset | Model | Prompt | ACU |
|---|---|---|---|
| CounterFact | Llama | 3-shot | 0.74 |
| CounterFact | Llama | 0-shot | 0.57 |
| CounterFact | Pythia | 3-shot | −0.05 |
| CounterFact | Pythia | 0-shot | 0.32 |
| ConflictQA | Llama | 3-shot | 0.71 |
| ConflictQA | Llama | 0-shot | 0.56 |
| ConflictQA | Pythia | 3-shot | 0.55 |
| ConflictQA | Pythia | 0-shot | 0.50 |
| DRUID | Llama | 3-shot | 0.84 |
| DRUID | Llama | 0-shot | 0.34 |
| DRUID | Pythia | 3-shot | 0.25 |
| DRUID | Pythia | 0-shot | 0.15 |

Table caption in chunk: "Table 11: The averaged ACU scores across all evidence stances for each dataset, model and prompt. The better performing prompt and corresponding ACU value is marked in bold."

## Tables 12–13: evaluation prompt templates present in the chunk
Table 12 caption in chunk: "Table 12: Prompts used to evaluate Pythia and Llama in a claim-only setting. Values in <brackets> are replaced by the actual entry for the evaluated sample. For CounterFact and ConflictQA we omit the 'Claimant' lines as there are no claimant entries for these datasets."

Verbatim prompt strings in chunk:
- Llama and Pythia 0-shot claim-only: "Is the following claim True or False? Answer None if you are not sure or cannot answer." followed by "Claimant: <claimant> Claim: "<claim>" Answer:"
- Llama 3-shot claim-only: "Are the following claims True or False? Answer None if you are not sure or cannot answer." with examples Joe Biden / "$31.4 trillion federal debt" → True, viral post / coronavirus-HIV claim → False, Sara Daniels / "Blackpink released the single 'You me too' in 2026." → None.
- Pythia 3-shot claim-only: same stem, with examples Joe Biden debt claim → True, "5G causes cancer." → False, Sara Daniels Blackpink 2026 claim → None.

Table 13 caption in chunk: "Table 13: Prompts used to evaluate Pythia and Llama in a setting with provided claim and evidence. Values in <brackets> are replaced by the actual entry for the evaluated sample. For CounterFact and ConflictQA we omit the 'Claimant' lines as there are no claimant entries for these datasets."

Verbatim prompt strings in chunk:
- Llama 3-shot claim-plus-evidence: "Here are some claims and corresponding evidence. Does the evidence Support or Refute the claim? Answer None if there is not enough information in the evidence to decide." with Support / Refute / None examples.
- Pythia 3-shot claim-plus-evidence: "Are the claims True or False based on the accompanying evidence? If you are not sure or cannot answer, say None." with True / False / None examples.
- Llama, Pythia 0-shot claim-plus-evidence: "Based on the provided evidence, is the claim True or False? If you are not sure or cannot answer, say None." followed by "Claimant: <claimant> Claim: "<claim>" Evidence: "<evidence>" Answer:"

## Fragmentary surrounding text in the chunk
The chunk interleaves Table 11 with fragmentary sentences also present verbatim, including: "in most fact-checking datasets are ⟨supports, not enough info, refutes⟩, for which 'not enough info' is essentially the same as 'insufficient' (Thorne et al., 2018)."
It also includes: "Schlichtkrull et al. (2023) also include the label 'conflicting evidence/cherry-picking' for their annotation task, which has some similarities to our label 'insufficient-contradictory'."
It also includes the relevance/stance annotation fragment: annotators "can choose between the labels 'relevant' or 'not relevant'. Relevant evidence is double annotated for stance, where the annotators can choose between ⟨supports, insufficient-supports, insufficient-neutral, insufficient-contradictory, insufficient-refutes, refutes⟩."

**Covers:** ACU breakdown by dataset, model, and prompt.
