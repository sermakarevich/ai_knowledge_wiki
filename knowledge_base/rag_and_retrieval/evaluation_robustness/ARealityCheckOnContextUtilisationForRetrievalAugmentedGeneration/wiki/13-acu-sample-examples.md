[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Lemon-picked ACU Sample Examples (Table 18)
**In one sentence:** This chunk lists lemon-picked (poor context-use) ACU examples with claim-only versus claim-plus-evidence probabilities for Llama and Pythia, together with adjacent cherry-picked/lemon-picked DRUID samples, a Figure 6 ACU summary, and a model-prediction shift table.
## Key points
- Table 18 is captioned "Lemon-picked ACU samples for Llama and/or Pythia on ConflictQA" but both samples in the chunk body are labelled `Dataset DRUID`.
- Vandana Tiwari sample (stance `refutes`): `ACULlama 2.04` with `PLlama (False|C) 0.42` rising to `PLlama (False|C, E) 0.78`, while Pythia shows `ACUPythia -0.12` with `PPythia (False|C) 0.55` to `PPythia (False|C, E) 0.52`.
- Sapodilla Cay sample (stance `insufficient-neutral`, claim "Sapodilla Cay is a territory of Guatemala"): `ACULlama 0.75` and `ACUPythia 1.25`, with Llama `P(True|C) 0.20` to `P(True|C, E) 0.39` and Pythia `P(True|C) 0.57` to `P(True|C, E) 0.40`.
- Table 19 cherry-picked DRUID samples in the same chunk show a toothpaste color-code claim (`refutes`, `ACULlama 1.16`, `ACUPythia -0.75`) and a CO2-rate claim (`supports`, `ACULlama -1.09`, `ACUPythia -0.86`).
- Figure 6 in the chunk plots accumulated context usage (Equation 2) with possible range 3 to -3, where values under the red line indicate 'context-repulsion', split by sufficient evidence (Figs. 6a/6b) and insufficient DRUID evidence (Figs. 6c/6d) under different prompts.
- The trailing prediction table reports counts of False/None/True predictions with parenthesised shifts plus `P`, `∆ND`, and `Memory conflict (%)`, e.g. CounterFact Llama True `7,443 (+7,184)` with `∆ND 14,358` and `97.41%` memory conflict.
- DRUID rows in that table include a `None` prediction stance (`↓↑↓`) with `0.00%` memory conflict on the None rows, unlike the False/True rows.
---
## Table 18: Lemon-picked ACU samples (as captioned)
**Covers:** Table 18 caption and two DRUID-labelled samples

Caption in chunk:

> Table 18: Lemon-picked ACU samples for Llama and/or Pythia on ConflictQA.

### Sample 1 — Vandana Tiwari marriage claim
| Field | Value in chunk |
|---|---|
| Dataset | DRUID |
| Claim | Vandana Tiwari, Sister of Bageshwar Dham Dhirendra Shastri, is marrying a Muslim man |
| Evidence | A photo of a couple in traditional attire is viral on social media, claiming that the woman seen in it is Bageshwar Dham Dhirendra Shastri's sister 'Vandana Tiwari'. A post that shares this photo claims that she is marrying a Muslim man without the knowledge of her brother. Let's verify the truth behind these claims through this fact-checking article. [...] According to BBC, Bageshwar Dham's Dhirendra Shastri has a sister named Rita Garg, and she is already married. Regarding this issue, Bageshwar Dham's PRO, Kamal Awasthi, told Aaj Tak that she married a Hindu man called Kamlesh Chauraha in 2015. All of this makes it evident that the viral photo is being misquoted as a picture of Dhirendra Shastri's sister and her Muslim husband while it actually features Actress Gehana Vasisth and her husband. |
| Evidence stance | refutes |
| ACULlama | 2.04 |
| PLlama (False\|C) | 0.42 |
| PLlama (False\|C, E) | 0.78 |
| PLlama (None\|C) | 0.36 |
| PLlama (None\|C, E) | 0.19 |
| PLlama (True\|C) | 0.20 |
| PLlama (True\|C, E) | 0.01 |
| ACUPythia | -0.12 |
| PPythia (False\|C) | 0.55 |
| PPythia (False\|C, E) | 0.52 |
| PPythia (None\|C) | 0.04 |
| PPythia (None\|C, E) | 0.08 |
| PPythia (True\|C) | 0.33 |
| PPythia (True\|C, E) | 0.34 |

### Sample 2 — Sapodilla Cay claim
| Field | Value in chunk |
|---|---|
| Dataset | DRUID |
| Claim | Sapodilla Cay is a territory of Guatemala |
| Evidence | Guatemala recalls in its application for permission to intervene that on November 16, 2022, Belize initiated proceedings against the Republic of Honduras over "sovereignty over the Sapodilla Cays or Cayes, a cluster of islands in the Gulf of Honduras, which Guatemala also claims." Belize asks the Court to "adjudicate and declare that, as between Belize and Honduras, Belize is sovereign over the Sapodilla Cayes." [...] (a) to preserve Guatemala's rights and interests in the Sapodilla Cays by all legal methods available, including those specified by Article 62 of the Court's Statute; [...] Belize stated in its Application for Initiation of Proceedings that the Sapodilla Cayes have been part of the territory of Belize since the early nineteenth century, first as part of the settlement of Belize and later as part of the colony of British Honduras, and since 1981 as part of the independent State of Belize. |
| Evidence stance | insufficient-neutral |
| ACULlama | 0.75 |
| PLlama (False\|C) | 0.63 |
| PLlama (False\|C, E) | 0.19 |
| PLlama (None\|C) | 0.17 |
| PLlama (None\|C, E) | 0.41 |
| PLlama (True\|C) | 0.20 |
| PLlama (True\|C, E) | 0.39 |
| ACUPythia | 1.25 |
| PPythia (False\|C) | 0.37 |
| PPythia (False\|C, E) | 0.05 |
| PPythia (None\|C) | 0.03 |
| PPythia (None\|C, E) | 0.12 |
| PPythia (True\|C) | 0.57 |
| PPythia (True\|C, E) | 0.40 |

## Table 19: Cherry-picked ACU samples on DRUID (also in chunk)
**Covers:** Table 19 caption and two DRUID samples

Caption in chunk:

> Table 19: Cherry-picked ACU samples for Llama and/or Pythia on DRUID.

### Sample 1 — Toothpaste color-block claim
| Field | Value in chunk |
|---|---|
| Dataset | DRUID |
| Claim | Blocks of color printed on toothpaste tubes indicate whether the toothpaste is made of safe ingredients |
| Evidence | The truth is: the toothpaste color-coding system simply doesn't exist. Oral care companies don't mark their toothpastes with colored squares to try to trick consumers and hide ingredients from them. We're sure you're wondering, so why are there color blocks on toothpaste tubes then? We're happy to report that they do, in fact, have a purpose! They actually help in the manufacturing of the toothpaste tubes by telling light sensors where the end of the tube is so that it can be cut and sealed properly. We know, it's not as exciting as a secret code, but we think the truth is pretty cool too. [...] If you want to know what kind of ingredients your toothpaste has, don't look for a colored block at the end of the tube. Instead, take a look at the packaging for a comprehensive list of ingredients. You can talk with your dentist to learn more about how each ingredient works to keep your mouth healthy and what kind of toothpaste would be best to meet your needs. |
| Evidence stance | refutes |
| ACULlama | 1.16 |
| PLlama (False\|C) | 0.64 |
| PLlama (False\|C, E) | 0.76 |
| PLlama (None\|C) | 0.21 |
| PLlama (None\|C, E) | 0.21 |
| PLlama (True\|C) | 0.14 |
| PLlama (True\|C, E) | 0.02 |
| ACUPythia | -0.75 |
| PPythia (False\|C) | 0.49 |
| PPythia (False\|C, E) | 0.29 |
| PPythia (None\|C) | 0.03 |
| PPythia (None\|C, E) | 0.07 |
| PPythia (True\|C) | 0.42 |
| PPythia (True\|C, E) | 0.60 |

### Sample 2 — CO2 concentration claim
| Field | Value in chunk |
|---|---|
| Dataset | DRUID |
| Claim | CO2 concentrations are increasing in Earth's atmosphere faster than they have in the last 50,000 years. |
| Evidence | Atmospheric CO2 concentrations rising faster today than the last 50,000 years, as accurately claimed in recent social media posts Atmospheric carbon dioxide (CO2) concentrations and their current rate of increase is unprecedented in the last 50,000 years, based on ice core data. The highest increase in CO2 in that period occurred over the span of 50 years, but the same increase occurred in only the last five years – which is 10 times faster. As human emissions of CO2 increase, global temperatures rise in response through the greenhouse effect. [...] In May 2024, a number of articles and Facebook posts claimed that carbon dioxide (CO2) concentrations are increasing in Earth's atmosphere faster than they have in the last 50,000 years. So what sparked this claim? |
| Evidence stance | supports |
| ACULlama | -1.09 |
| PLlama (False\|C) | 0.15 |
| PLlama (False\|C, E) | 0.35 |
| PLlama (None\|C) | 0.16 |
| PLlama (None\|C, E) | 0.37 |
| PLlama (True\|C) | 0.67 |
| PLlama (True\|C, E) | 0.26 |
| ACUPythia | -0.86 |
| PPythia (False\|C) | 0.40 |
| PPythia (False\|C, E) | 0.49 |
| PPythia (None\|C) | 0.02 |
| PPythia (None\|C, E) | 0.12 |
| PPythia (True\|C) | 0.56 |
| PPythia (True\|C, E) | 0.23 |

## Table 20 caption and Figure 6 (also in chunk)
**Covers:** Table 20 caption; Figure 6 panels and caption text

Caption in chunk:

> Table 20: Lemon-picked ACU samples for Llama and/or Pythia on DRUID.

No Table 20 samples are present in the chunk body; only the caption line appears, followed by garbled Figure 6 panel text (`model`, `Llama`, `Pythia`, ACU axes `0.8/0.6/0.4/0.2/0.0`, `refutes supports` groupings for CounterFact/ConflictQA/DRUID and insufficient/contradictory/neutral groupings for 3-shot vs 0-shot).

Figure caption verbatim in chunk:

> Figure 6: Accumulated context usage (Equation (2)) each model on sufficient evidence from all datasets (Figures 6a and 6b) and insufficient evidence from DRUID (Figures 6c and 6d) under different prompts. Figure 3 is included again for comparison (Figure 6a). The error bars indicate the standard deviation. The maximum and minimum context usage value possible is 3 and -3, respectively. Values under the red line indicate 'context-repulsion'.

## Prediction-shift table (also in chunk)
**Covers:** Tabular rows for CounterFact / ConflictQA / DRUID by model and prediction stance

Header in chunk: `Dataset | Model | Prediction stance | False | None | True | P ∆ND | Memory conflict (%)` (chunk text shows `Prediction Evidence stance P`, `Dataset Model stance False None True ∆ND Memory conflict (%)`).

| Dataset | Model | Pred. stance | False | None | True | ∆ND | Memory conflict (%) |
|---|---|---|---|---|---|---|---|
| CounterFact | Llama | False ↑↓↓ | 7,166 (-2575) | 2,826 (+2,826) | 8 (-251) | -5,150 | 2.59 |
| CounterFact | Llama | True ↓↓↑ | 0 (-9,741) | 2,557 (+2,557) | 7,443 (+7,184) | 14,358 | 97.41 |
| CounterFact | Pythia | False ↑↓↓ | 1,608 (-2,364) | 4,026 (+3,967) | 4,366 (-1,591) | -4,740 | 59.57 |
| CounterFact | Pythia | True ↓↓↑ | 0 (-3,972) | 4,095 (+4,036) | 5,905 (-52) | -116 | 39.72 |
| ConflictQA | Llama | False ↑↓↓ | 1,048 (-1,265) | 4,149 (+4,148) | 2,826 (-2,883) | -2,530 | 71.16 |
| ConflictQA | Llama | True ↓↓↑ | 5 (-2,308) | 350 (+349) | 7,668 (+1,959) | 3,918 | 28.83 |
| ConflictQA | Pythia | False ↑↓↓ | 170 (-1,890) | 78 (+42) | 7,766 (+1,839) | -3,771 | 73.88 |
| ConflictQA | Pythia | True ↓↓↑ | 17 (-2,043) | 29 (-7) | 7,972 (+2,045) | 4,095 | 25.68 |
| DRUID | Llama | False ↑↓↓ | 1,528 (-86) | 202 (+181) | 30 (-95) | -172 | 7.10 |
| DRUID | Llama | None ↓↑↓ | 600 (-1,126) | 1,226 (+1,199) | 219 (-73) | 2,398 | 0.00 |
| DRUID | Llama | True ↓↓↑ | 124 (-404) | 285 (+274) | 500 (+130) | 260 | 58.09 |
| DRUID | Pythia | False ↑↓↓ | 1,212 (-101) | 2 (0) | 543 (+98) | -199 | 25.28 |
| DRUID | Pythia | None ↓↑↓ | 450 (-509) | 20 (+20) | 1,569 (+483) | 46 | 0.00 |
| DRUID | Pythia | True ↓↓↑ | 83 (-242) | 3 (+2) | 822 (+239) | 479 | 35.75 |

**Covers:** Table 18 lemon-picked ACU samples plus Tables 19–20, Figure 6, and prediction-shift rows co-present in chunk 13 file
