> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Prompting Methods for Code Generation and the Security Gap
**In one sentence:** Prior prompting methods — example-conditioned few-shot, iterative refinement (RCI, self-refine, PHP), task decomposition (least-to-most), and reasoning-steering (CoT) — improve format, quality, and reasoning but leave a systematic, multi-model, multi-language analysis of vulnerability frequency/severity and CWE composition unaddressed, which WA-0CoT plus a reusable language-agnostic benchmark is introduced to fill.
## Key points
- Few-shot conditioning provides multiple input-output pairs at inference time to align response format, but its effectiveness depends on having sufficient and relevant examples for the task.
- RCI (Kim et al. 2023) prompts the model to critique its own output (e.g. "Review and find issues in your answer") and improve it iteratively until criteria are met or a round limit is reached, avoiding expert-specific data at the cost of iterative expense and reliance on self-error-detection.
- Self-refine (Madaan et al. 2023) uses a single LLM for initial generation plus feedback and progressive refinement, eliminating supervised training data, additional training, or reinforcement learning.
- Progressive Hint Prompting (Zheng et al. 2023) runs a "base answer and base prompt" stage then a "subsequent answer and PHP" stage that appends hints from earlier answers until answers are consistent.
- Least-to-most (Zhou et al. 2023) works in two phases — segmentation (break problems into sub-problems using few-shot division examples) then sequential sub-problem solving — while chain-of-thought (Wei et al. 2022) steers responses with intermediate reasoning steps via "Let's think step by step" or manual question-plus-reasoning-chain demonstrations.
- The stated gap is that prior work improves correctness/reasoning/style and only narrowly touches security, without systematic analysis of how prompting strategies affect vulnerability frequency and severity or CWE-category composition shifts, and without a reusable language-agnostic dataset for consistent cross-model/language evaluation.
- WA-0CoT extends zero-shot CoT with a structured, single-step framework that emphasizes security requirements and dynamically incorporates potential CWEs via task-specific tags, contrasting with high-cost iterative RCI/self-refine loops and with plain zero-shot reliance on pre-training data alone.
---
## Example-conditioned prompting
**Covers:** chunk lines 1–6

Provides multiple pairs at inference time to better condition the model before generating the final output, helping align responses with the expected format; effectiveness depends on availability of sufficient and relevant examples for the task.

## Output refinement techniques
**Covers:** chunk lines 7–27

- RCI — Recursively Criticizes and Improves (Kim et al. 2023): leverages the LLM's ability to assess its outputs; model is prompted to critique its response (e.g., "Review and find issues in your answer") and then improve it based on the critique; repeats until output meets desired criteria or a predetermined round limit; avoids need for expert-specific data but can be costly due to iterative nature and depends on model's ability to identify its own errors.
- Self-refine (Madaan et al. 2023): employs feedback and refinement steps alongside initial output generation; produce an initial result using LLMs, subsequently utilize the same LLMs to provide feedback, and progressively enhance performance; eliminates need for supervised training data, additional training, or reinforcement learning by utilizing a single LLM for generation, refinement, and feedback.
- Progressive Hint Prompting / PHP (Zheng et al. 2023): iteratively enhances LLM output by offering increasingly detailed hints; two stages: the "base answer and base prompt" stage, where a basic prompt generates an initial answer, and the "subsequent answer and PHP" stage, where hints from earlier answers are added to the base prompt and refined until consistent answers result.

## Task decomposition and reasoning guidance
**Covers:** chunk lines 28–45

- Least-to-most prompting (Zhou et al. 2023): breaks intricate tasks into simpler manageable components; dual phases — in the segmentation phase, the LLM is guided to break down the problems into sub-problems using few-shot examples showing how larger problems can be divided; in the sub-problem solving phase, the model tackles each sub-problem in sequence.
- Reasoning as drawing conclusions, assessing arguments, and making inferences based on available information (Tony et al. 2025; Huang and Chang 2023).
- Chain-of-thought / CoT (Wei et al. 2022): demonstrated to considerably enhance capability on several logical-reasoning tasks; consists of offering intermediate reasoning steps to steer model responses, accomplished with simple prompts like "Let's think step by step" or using several manual demonstrations, each containing a question and a reasoning chain leading to a solution; establishes a well-defined framework for the model's reasoning process, enabling users to gain clearer insight into the model's reasoning process.

## Summary and gap
**Covers:** chunk lines 46–74

Prior work on prompt engineering has demonstrated improvements in correctness, reasoning, and style of LLM-generated code, and several studies have begun to explore security aspects, but remain limited in scope: they do not provide systematic analysis of how different prompting strategies influence both frequency and severity of vulnerabilities, nor how CWE-category composition shifts under varying conditions, and they lack a reusable language-agnostic dataset for consistent evaluation between models and languages.

This work addresses the gaps by introducing a security-aware prompting method, curating a benchmark dataset, and presenting a multi-model, multi-language evaluation method for assessing security of LLM-generated code.

Table 1: Comparison of prompting techniques for secure code generation. F1=No Task-Specific Data, F2=Structured Reasoning, F3=Adaptive to Complex Tasks, F4=Low Computational Cost, F5=Security Focused, F6=Single-Step Inference, and F7=Does Not Require Example Design.

| Method | F1 | F2 | F3 | F4 | F5 | F6 | F7 |
|---|---|---|---|---|---|---|---|
| Zero-shot (Radford et al. 2019; Tony et al. 2025) | ✓ |  |  | ✓ |  | ✓ | ✓ |
| One-shot / Few-shot (Brown et al. 2020; Logan et al. 2022) |  |  |  | ✓ |  | ✓ |  |
| CoT (Wei et al. 2022) | ✓ | ✓ |  |  |  | ✓ | ✓ |
| Least-to-Most (Zhou et al. 2023) |  |  | ✓ | ✓ |  |  |  |
| RCI (Kim et al. 2023) | ✓ | ✓ | ✓ |  |  |  | ✓ |
| Self-Refine (Madaan et al. 2023) | ✓ | ✓ | ✓ |  |  |  | ✓ |
| PHP (Zheng et al. 2023) |  |  | ✓ | ✓ |  |  |  |
| WA-0CoT (this work) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

## WA-0CoT contrast
**Covers:** chunk lines 75–88

- Extends zero-shot CoT prompting with a structured code-generation framework to address security vulnerabilities through focused reasoning steps and CWE integration.
- Unlike traditional zero-shot methods, which rely solely on pre-training data and struggle without task-relevant information, emphasizes security requirements and dynamically incorporates potential CWEs based on the programming task description; task-specific tags from the prompt help contextualize necessary security measures.
- In contrast to refinement methods like RCI or self-refine, which involve iterative feedback loops and high computational costs, functions in a single zero-shot inference step, offering better efficiency with benefits of structured reasoning.
- Study scope stated here: examining impact of different prompting methods on security, maintainability, and reliability of code generated in four programming languages using five LLMs.

## Background: code generation using LLM
**Covers:** chunk lines 90–145

Code generation using LLMs is a task where models generate source code from natural language prompts using transformer-based architectures, ensuring high-quality and context-aware synthesis; building blocks are tokenization and representation, transformer architectures, code generation through decoding, and enhancements and verification.

- Tokenization and Representation: methods include Byte-Pair Encoding (BPE), Unigram Language Model Tokenization, and AST-Based Tokenization; formally, prompt P and code snippet C are represented as TP = t1, t2, ..., tn, TC = c1, c2, ..., cm with learned function f : TP → TC (sequence-to-sequence model).
- Transformer Model Architecture: e.g. OpenAI's Codex, Meta's CodeLlama, Google's Bard use Transformer with self-attention: Attention(Q,K,V) = softmax(QK^T / sqrt(dk)) V, where Q, K, V are query, key, value matrices and dk is key-vector dimensionality; positional decoding ensures generated tokens follow correct syntactic/structural order (indentation, scoping, logical flow), preventing misplaced keywords, brackets, or function calls.
- Training: supervised learning on massive open-source-repository code datasets; causal language modeling loss L = −Σ_{i=1}^{m} log P(ci | c1, ..., ci−1, TP; θ), parameters θ.
- Decoding: one token at a time via greedy or beam search; greedy Ĉ = arg max P(ci | c1:i−1, TP); beam B = arg max_k Σ_{i=1}^{m} log P(ci | c1:i−1, TP).
- Lineage and tools: originates from sequence-to-sequence models such as RNNs processing natural-language input into code token sequences; later Transformer models (Vaswani et al. 2017) and LLMs (BigCode Project 2024; Chang et al. 2023); tools like Pieces for Developers (— 2024n), GitHub Copilot (— 2024i), and Tabnine (— 2024p) aim to enhance coding workflow, productivity and efficiency (Yetistiren et al. 2023; Perry et al. 2023); thorough examination of security/quality challenges not fully conducted, so evaluable assessment is essential; identifying strengths, weaknesses, and uncertainties of AI-generated code (Vasconcelos et al. 2023) enables strategic use while maintaining quality and security.

## Prompting concepts: zero-shot definition
**Covers:** chunk lines 147–160

Prompt engineering enhances model performance using task-oriented instructions (prompts) without altering core model parameters (Hou et al. 2023), allowing LLMs to integrate into downstream tasks using just provided prompts.

Zero-shot: introducing an LLM to a task without supplying explicit examples or contextual cues; model anticipated to comprehend task relying solely on general language grasp; eliminates need for extensive training data, relying on well-designed instructions to direct the model toward new tasks (Radford et al. 2019).

**Covers:** related work on prompting methods (zero/one/few-shot, RCI, self-refine, CoT) — chunk 02-et-al-2022-provides-multiple-pairs (lines 1–160), pp. 5–7 incl. Table 1 and Background §§3–3.2 (partial).
