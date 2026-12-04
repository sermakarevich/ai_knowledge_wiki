> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Distance Control, Masking, Retrieve-then-Solve Fix, and Conclusions

**In one sentence:** Even when evidence sits right next to the question and all distraction tokens are masked out, longer input alone still degrades Llama-3 and Mistral (up to 50% on HumanEval), and a simple "recite the evidence, then solve in a fresh short prompt" strategy recovers much of the loss (up to +31.2% on GSM8K for Mistral, and gains for GPT-4o on RULER QA1/QA2).

## Key points

- Moving the evidence to the end of the input (right before the question) keeps the evidence–question distance constant, yet a substantial drop remains: up to 17% for Mistral and 20% for Llama at 30K space tokens.
- The authors conclude degradation is tied to input length alone, regardless of evidence position; it still occurs when evidence is in the best positions (beginning and end of the text).
- With all distraction tokens masked from attention (input = [Evidence][Masks][Question]), Llama3 and Mistral still show a consistent drop of at least 7.9% at 30K masked tokens; for HumanEval, Llama3 drops 50% with masking versus only 19.4% with whitespace.
- The proposed fix, "Retrieve then Solve", first has the model recite all relevant information, then solves from the recited evidence alone in a new, shorter prompt (like starting a new ChatGPT chat); it assumes accurate retrieval as a prerequisite.
- On the synthetic GSM8K benchmark with essay distractions, Mistral-v0.3-7B Instruct improves from 35.5 to 66.7 at 26,250 tokens, an improvement of up to 31.2%.
- On RULER with GPT-4o, the method gives consistent gains: QA1 reaches 92.2% at 4K (baseline 90.4%), and QA2 improves by at most 4% at 32K.
- The results suggest that splitting long-context solving into "retrieval + problem solving" is inconclusive: a model may fail despite excelling at both, so evaluation should go beyond retrieval.
- Limitations: only two open-source models, three closed-source models and 4 tasks; the method needs near-perfect retrieval, which is hard in real tasks.

---

## Controlling evidence–question distance (end of §4.1)

- Gemini on GSM8K: performance at 30K actually improves by 8.6%; on HumanEval performance improves after a certain length in some cases (15K vs 7K for Gemini, for example).
- To test whether length itself is the factor, the evidence is moved back to the end of the input, right before the question, so distance does not change with input size (Fig. 4(b)). Result: "a substantial drop is observed despite occasional fluctuations: up to 17% for Mistral and 20% for Llama under 30K space tokens."
- Prior work such as Lost-in-the-middle (Liu et al., 2024b) acknowledges the effect of evidence position, especially in the middle. The authors' results "prove that the performance degradation is directly related to the input length alone, regardless of the relative position between evidence and question."
- The degradation still happens with evidence in the best positions, the beginning and the end, "which further strengthens that the sheer length of input is a decisive factor."

## 4.2 Eliminating distraction completely with masking

- Whitespace already suggested that, with minimal distraction, models are still hurt by longer text. Now all distraction tokens are masked in attention for the open-source models, Llama and Mistral.
- Input becomes [Evidence] [Masks] [Question]: the model attends only to evidence and question, identical to the short-context setting except for the increased distance introduced by masked tokens.
- Result: a consistent drop, at least 7.9% for both models at 30K masked tokens. Some drops are larger than with whitespace: Llama3 on HumanEval loses 50% with masking versus 19.4% with space.

**Table 3** (score at length 0, then change at masked-distraction lengths in tokens):

| Model | Task | 0 | 3750 | 7500 | 15000 | 30000 |
|---|---|---|---|---|---|---|
| Llama3 | VarSum | 97.0 | -11.0 | -35.0 | -24.0 | -50.0 |
| Llama3 | GSM8K | 86.1 | -1.7 | -3.3 | -4.3 | -19.6 |
| Llama3 | MMLU | 62.8 | -11.3 | -15.9 | -15.5 | -21.1 |
| Llama3 | HumanEval | 57.3 | -5.5 | -22.0 | -16.5 | -50.0 |
| Mistral | VarSum | 66.0 | -5.0 | -11.0 | -19.0 | -34.0 |
| Mistral | GSM8K | 64.5 | -2.1 | -4.8 | -8.2 | -15.1 |
| Mistral | MMLU | 53.8 | -4.7 | -7.5 | -11.0 | -11.8 |
| Mistral | HumanEval | 34.8 | -7.3 | -8.5 | -10.4 | -7.9 |

**Discussion:** the authors are "more confident to conclude that long-context language models suffer a common performance degradation when solving long-context tasks, even with perfect retrieval, even with minimum or zero distraction." Practical implication: in chatbot dialogues, even when the question immediately follows its evidence or the evidence is pinpointed, longer input may still lead to unexpected failures. A natural mitigation is to shorten the input context.

## 5 Shortening input through retrieval: a simple fix

- Hypothesis: even when retrieval is perfect, performance can be improved by limiting the number of input tokens.
- The strategy is simple, model-agnostic, and for cases where accurate (not necessarily perfect) retrieval is possible.

**Retrieve then Solve:**
1. Prompt the model to retrieve and recite all relevant information from the input context.
2. Concatenate the recited evidence with the original problem statement into a new, shorter prompt.
3. The model solves using only the recited evidence, without the long context, "similarly to starting a new chat session in ChatGPT" (Fig. 5). This turns a long-context task into a short-context one with an additional prompt.

Relation to Li et al. (2024a), which trains the model to align retrieval and reasoning objectives: this method does not address retrieval itself; it assumes accurate retrieval as a prerequisite.

**Experiments:** (1) the synthetic benchmark, with Essay tokens inserted between evidence and question of GSM8K problems; (2) QA1 and QA2 of RULER (Hsieh et al., 2024), where the model gets a problem and several potentially related documents and must retrieve the answer. The baseline asks the model to answer directly from the input.

**Synthetic benchmark:** Mistral-v0.3-7B Instruct gets a substantial boost under longer contexts without excessive prompt engineering: a gap of less than 10% and a 30% boost until input reaches 26K.

**Table 4** (GSM8K with essay distractions, Mistral-v0.3-7B Instruct):

| Length | 0 | 3750 | 7500 | 15000 | 26250 |
|---|---|---|---|---|---|
| Baseline | 70.6 | 49.3 | 43.4 | 41.6 | 35.5 |
| Ours | 76.2 | 71.4 | 66.7 | 69.1 | 66.7 |

**RULER with GPT-4o** (context 128K down to 4K): the baseline is already strong on QA1 (88.2–90.4%); the method improves consistently, reaching 92.2% at 4K. On QA2 the maximum improvement is 4% at 32K.

**Table 5** (GPT-4o on RULER):

| Method | Task | 128K | 64K | 32K | 16K | 8K | 4K |
|---|---|---|---|---|---|---|---|
| Baseline | QA1 | 88.2 | 87.8 | 87.8 | 88.8 | 87.2 | 90.4 |
| Baseline | QA2 | 63.2 | 67.0 | 68.4 | 69.4 | 71.4 | 71.2 |
| Ours | QA1 | 88.2 | 88.4 | 88.6 | 89.8 | 89.8 | 92.2 |
| Ours | QA2 | 65.4 | 70.6 | 72.4 | 72.8 | 74.0 | 73.2 |

The approach helps a model use information it can accurately retrieve, closing the gap between retrieval improvements and real long-context task gains.

## 6 Discussion

- The drop even with masking, plus the relatively steady performance of closed-source models, relates to retrieval and problem solving and calls for more consideration in future model design and evaluation. Reducing context length mitigates degradation, an initial attempt at bridging retrieval and long-context performance.
- Earlier findings (Li et al., 2024a; An et al., 2024) attribute the drop to a position distribution bias from training. An et al. target the retrieval drop; Li et al. address long-context performance as a whole. This work shows the cause also applies to degradation from length itself, regardless of retrieval or distraction strength.
- The two-part decomposition into retrieval and problem solving (Qiu et al., 2025; Li et al., 2024a; Zhang et al., 2025b) is "inconclusive". Independently improving long-context retrieval and short-context capacity in training may not translate into overall improvement: "failure is possible despite the model excelling in both." The authors call for more comprehensive, fine-grained evaluation separating each failure mode.
- Practical support: agrees with findings (Li et al. 2024c; Yu et al. 2024) that RAG suffers from retrieving too many documents, and with Dai et al. 2025 and Zeng et al. 2025, who argue excessively long CoTs can hurt reasoning models.

## Limitations

- Conclusions rest on two open-source models, three closed-source models and 4 tasks.
- Some setting combinations were not run, such as retrieval on closed-source models, which occasionally refuse to recite evidence under a long input.
- The Section 5 method has limited use: it requires perfect retrieval, already hard in real-world tasks with harder retrieval than the synthetic data.
- Open-source models were not reported on RULER, because retrieval failure directly lowers performance below baseline, and fixing that is not this paper's focus.

## 7 Conclusion

The paper exposes a previously noticed but unexplored limitation: performance degradation may be attributed to input length itself, even when the model can retrieve all relevant information and all distractions are removed. This challenges the popular view of decomposing long-context solving into retrieval and solving.

## Back matter

- Declaration of AI use: OpenAI's Codex, GPT-4o, o3 and ChatGPT 5 assisted with coding, spell/grammar check, word selection and rephrasing; authors take full responsibility.
- Acknowledgments: Amazon-Illinois Center on AI for Interactive Conversational Experiences (AICE), NSF grants, Argonne National Laboratory LDRD, U.S. DOE INCITE, and computing resources at Argonne, Oak Ridge, DeltaAI and Delta.
- References list (long-context benchmarks, models and training papers) follows.
- Appendix A.1 System Prompt (Figures 6–13): the chunk shows a GSM8K retrieval-task prompt (Fig. 7) with sections Problem Description, Analysis, Others (distraction), Question and Answer, instructing the model to recite the sections word by word and then answer, compared to the original by exact match; and a VarSum prompt (Fig. 8) with Problem Description, Others, Question, and "Let's think step by step."

**Covers:** end of §4.1 (Gemini on GSM8K, distance control) through §4.2 masking, §5 fix, §6 Discussion, Limitations, §7 Conclusion, acknowledgments, references and start of Appendix A.1.
