[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Motivation: recipe varies, evaluation and build are costly
**In one sentence:** The best quantization recipe found for one model and precision does not carry over so each new pair needs its own search, but searching is hard because reliably evaluating one reasoning-model checkpoint takes tens of GPU-hours and building candidates on new architectures is slow and often unsupported.
## Key points
- A recipe found for one model and precision does not carry over, so each new model–precision pair needs its own search.
- Earlier recipe searches could score each candidate in minutes via small validation sets or short benchmarks needing only a few generated tokens per question.
- Reasoning models break that assumption: they are graded on the final answer after a chain of thought often running to tens of thousands of tokens, where one different token can change the rest of the reasoning and the answer.
- A reliable estimate averages many samples per problem — especially since AIME holds only tens of problems — so a full evaluation of one checkpoint generates about ten thousand long answers.
- That full evaluation takes 23 GPU-hours on DeepSeek-R1-Distill-Llama-8B and 60–86 GPU-hours on the Qwen models; using fewer problems or samples makes the estimate too noisy, and scoring every candidate on the test sets would overfit them.
- A search therefore needs a proxy metric that takes minutes yet reflects the whole served model.
- Building a candidate is costly because most PTQ methods ship as research code for their papers' model families, and toolkits (llm-compressor, AutoRound, ModelOpt) only run reimplemented methods with hand-extended per-architecture tables — e.g. llm-compressor took three weeks after Qwen3-Next's release to support calibration on it.
- Builds can also be too slow for search: one GPTQ build of the 256-expert Qwen3.6-35B-A3B with llm-compressor 0.13 takes about 16 GPU-hours, a quarter of the 64 GPU-hours given per search, versus 0.42 GPU-hours with the authors' library; without the library the agent writes about 3k lines of quantization code per search and still ends with a less accurate checkpoint.
---
## Recipes do not transfer
**Covers:** §3 opening (found-for-one-model-and-precision fragment)

A recipe "found for one model and precision ... does not carry over, and each new pair needs its own search."

## Evaluating a Recipe Is Expensive
**Covers:** §3.2

Earlier searches over quantization recipes could evaluate each candidate in minutes:

> "AutoML for convolutional networks measured accuracy on a small validation set (He et al., 2018; Wang et al., 2019), and previous LLM quantization methods were judged by short benchmarks that need only a few generated tokens per question (Frantar et al., 2023; Lin et al., 2024b)."

Reasoning models break this assumption:

> "They are graded on the final answer after a long chain of thought, which often runs to tens of thousands of tokens, and one different token can change the rest of the reasoning and the answer (Yuan et al., 2025)."

Consequences stated in the chunk:

| Fact | Exact number / claim |
|---|---|
| Samples needed | "averages many samples per problem, especially since AIME holds only tens of problems (Hochlehnert et al., 2025)" |
| Answers per full evaluation | "about ten thousand long answers" |
| Cost, DeepSeek-R1-Distill-Llama-8B | "23 GPU-hours" |
| Cost, Qwen models | "60–86 GPU-hours" (Figure 2(c)) |
| Cutting problems/samples | "make the estimate too noisy" |
| Scoring every candidate on test sets | "would overfit them (Blum & Hardt, 2015)" |

Conclusion: "A search therefore needs a proxy metric that takes minutes yet reflects the whole served model."

## Building a Candidate Is Costly
**Covers:** §3.3

Two costs are given:

1. **Architecture support.** "A recipe can use only methods whose code runs on the model's architecture. Most PTQ methods are released as research code for the model families in their papers." Toolkits "such as llm-compressor, AutoRound and ModelOpt run only the methods that they have reimplemented and extend per-architecture tables by hand for each new model (Red Hat AI & vLLM Project, 2024; Cheng et al., 2024; NVIDIA, 2024), so llm-compressor took three weeks after the release of Qwen3-Next to support calibration on it (Sikka, 2025)."

2. **Build speed.** "For example, one GPTQ build of the 256-expert Qwen3.6-35B-A3B with llm-compressor 0.13 takes about 16 GPU-hours, a quarter of the 64 GPU-hours that we give each search."

The authors' library claim:

> "Our library fills them once for all searches. It derives which layers feed which from the model itself, so a new architecture such as GLM-5.3-Flash needs no per-method changes, and it builds this GPTQ in 0.42 GPU-hours (§ 5.1)."

Without the library: "the agent fills these gaps itself, writing about 3k lines of quantization code per search, and still ends with a less accurate checkpoint (§ 6.3)."
