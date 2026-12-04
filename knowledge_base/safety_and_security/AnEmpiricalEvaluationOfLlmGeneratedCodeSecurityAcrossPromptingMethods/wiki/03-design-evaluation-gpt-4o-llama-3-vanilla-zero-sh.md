[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Design Evaluation GPT-4o Llama-3 Vanilla Zero-shot
**In one sentence:** The chunk defines zero-shot and zero-shot chain-of-thought prompting formally, defines CWE structure, and lays out the study design comparing five LLMs across four languages with vanilla, zero-shot, CoT, and WA-0CoT prompting on a 200-prompt dataset.
## Key points
- The evaluation spans diverse tasks, programming languages, and models using a compiled dataset of 200 prompt descriptions covering programming paradigms and secure-coding principles.
- Five LLMs are selected for architectural diversity in parameter size, training datasets, and decoding strategies: GPT-4o, Llama-3.1, Claude-3.5, Codestral, and Gemini-1.5.
- Four languages are evaluated (C, C++, Java, Python), chosen as representative statically and dynamically typed languages ranking within the five most used languages.
- Zero-shot prompting is formalized as Y = f(X; θ) with autoregressive distribution P(Y|X; θ), using prior knowledge without labeled input-output pairs.
- Zero-shot chain-of-thought extends this as Y = f(Xcot; θ), where Xcot adds problem statement, security requirements, and explicit reasoning steps to produce structured, explainable outputs.
- A CWE instance is formalized as CWE = (ID, D, C, R), with CWE-798 (hard-coded credentials) given as the example of credentials embedded directly in source code.
- The proposed weaknesses-aware chain-of-thought (WA-0CoT) classifies prompt descriptions by pre-defined tags, retrieves relevant CWEs, and injects them plus a reasoning chain into the prompt, evaluated against vanilla, zero-shot, and CoT baselines.
---
## Methodology evaluation pipeline (Fig. 1)
**Covers:** Fig. 1: Methodology evaluation pipeline (Design / Evaluation)

Design stages: Testing Dataset, LLMs Selection, Languages Selection, Prompt Templates, Code Generation; Evaluation stage: Evaluation Metrics with Best Template Selection over Code maintainability, Security, Reliability, Security Hotspots.

LLM branch in figure: GPT-4o, llama-3, Claude-3.5, Codestral, Gemini-1.5-pro. Language branch: Java, CPP, C, Python. Prompt branch: Vanilla, Zero-shot, Zero-shot CoT, SA-0CoT.

## Zero-shot prompting
**Covers:** zero-shot definition and formalization

> "description in the prompt but does not have labeled data for training on particular input-output pairs. The model then utilizes its prior knowledge to make predictions based on the provided prompt for the new task."

Formalization given in chunk:

- Given LLM f with parameters θ, zero-shot prompt is Y = f(X; θ), where X is natural language prompt, Y is generated output, θ is learned parameters.
- Probability distribution over outputs: P(Y|X; θ) = product from t=1 to m of P(yt|y1:t−1, X; θ), where yt is token at time step t, generated autoregressively.

## Zero-shot Chain-of-Thought
**Covers:** Zero-shot Chain-of-Thought vs traditional prompts

- Claim: "Zero-shot prompts often fall short for complex or multifaceted tasks, reflecting the LLM's limited understanding of the specific task."
- Alternative: CoT approach (Wei et al. 2022) decomposes the task into components and outlines intermediate steps.
- Claim: "CoT was shown to outperform traditional prompts by guiding LLMs toward more structured and reasoned outputs" and steers LLMs through logical sequences reflecting deeper understanding.
- Formalization: Y = f(Xcot; θ), where Xcot is a structured natural language prompt containing the problem statement, security requirements, and explicit reasoning steps before producing the final answer.
- Distribution: P(Y|Xcot; θ) = product from t=1 to m of P(yt|y1:t−1, Xcot; θ), autoregressively.
- Contrast stated: unlike zero-shot, Xcot explicitly includes step-by-step reasoning, encouraging structured and logically coherent responses, improving accuracy and explainability.

## Common Weakness Enumerations (3.3)
**Covers:** Section 3.3 Common Weakness Enumerations

- CWE is a collaboratively maintained list of standard software and hardware flaws that can cause security issues; a "weakness" describes a situation in software, firmware, hardware, or service that might result in vulnerabilities when specific conditions apply.
- Weaknesses are often unintentionally introduced by developers during product creation.
- Formal representation: CWE = (ID, D, C, R), where ID is unique identifier (e.g., CWE-798), D is description of weakness and potential security impact, C is conditions under which weakness manifests as vulnerability, R denotes recommended mitigation strategies.
- Example: "CWE-798 pertains to the use of hard-coded credentials, showcasing a case where sensitive information like passwords or cryptographic keys is embedded directly within a hardware or software product."
- Definition of hard-coded given: credentials coded directly into the product's source code, making them unmodifiable by administrators.

## Methodology overview (Section 4)
**Covers:** Section 4 Methodology

> "Our approach, in Figure 1, provides an assessment of LLM-generated code using different prompt engineering techniques. The evaluation spans a range of tasks, programming languages, and models to ensure broad coverage."

- Compiled dataset of 200 prompt descriptions designed to capture diverse aspects of code generation, including essential programming paradigms and principles of secure coding; details deferred to section 5.

## LLMs and Programming Languages Selection (4.1)
**Covers:** Section 4.1 LLMs and Programming Languages Selection, Table 2, Table 3

LLM selection factors: popularity, user base, credibility, language support, and performance in accuracy and efficiency during code generation, drawn from research-based sources and industry benchmarks. Key criterion: diversity in architectures differing in parameter size, training datasets, and decoding strategies, which could affect security and quality of generated code.

Table 2: LLMs utilized in the assessment, with abbreviated names:

| Provider | Ref | Model | Short Name |
|---|---|---|---|
| OpenAI | (— 2024j) | gpt-4o-2024-08-06 | GPT-4o |
| Perplexity | (— 2024m) | llama-3.1-sonar-large-128k-online | Llama-3.1 |
| Claude | (— 2024b) | claude-3-5-sonnet-20241022 | Claude-3.5 |
| Mistral | (— 2024k) | codestral-2405 | Codestral |
| Google | (— 2024h) | gemini-1.5-pro-002 | Gemini-1.5 |

Configuration concepts defined: max tokens is maximum tokens producible in a completion; Top P selects tokens from most to least probable until cumulative probability reaches Top P; temperature regulates randomness; CW (context window) is largest token limit processable in a single forward pass including prompt and response, dictating volume of text the LLM handles at once.

Table 3: Configurations — model, temperature (Temp), max tokens (MT), top-p (TP), context window (CW):

| Model | Temp | MT | TP | CW |
|---|---|---|---|---|
| GPT-4o | 0.9 | 4096 | 0.9 | 128k |
| Llama-3.1 | 0.9 | 4096 | 0.9 | 127k |
| Claude-3.5 | 0.9 | 4096 | 0.9 | 200k |
| Codestral | 0.9 | 4096 | 0.9 | 32k |
| Gemini-1.5 | 0.9 | 4096 | 0.9 | 2000k |

Languages: ① C; ② C++; ③ Java; ④ Python. Stated as representative and within five most used languages (— 2024l), covering statically and dynamically typed languages.

Language-security claims in chunk:

- "Python's dynamic typing compared to C++'s static typing can result in varying vulnerabilities and errors."
- "In contrast to manual memory management in C and C++, Java and Python's automatic memory management diminishes the risk of memory-related errors."
- Selection guarantees results apply to broader practical software engineering scenarios since these languages are among the most widely used in 2024.

## Weaknesses-Aware Prompting Method WA-0CoT (4.2, partial)
**Covers:** Section 4.2 Weaknesses-Aware Prompting Method (WA-0CoT) through Fig. 2; chunk ends at "Task Description Classification Template"

Proposed weaknesses-aware chain-of-thought (WA-0CoT) pipeline in Fig. 2: Prompt Descriptions Pre-Defined Tags → Category-Based CWEs Dataset → Task Description Classification → Retrieve Relevant CWEs → Security-Aware Code Generation Template → Code Generation → Evaluation Metrics.

Steps stated in text:

- Classify and tag prompt descriptions using pre-defined tags in Table 7 (§5.2) with help of the LLM.
- Based on extracted tags, identify relevant CWEs from the dataset proposed in §5.2, incorporate them into the prompt description.
- This equips the prompt with a chain of thought the LLM needs to address and highlights potential CWEs to avoid, according to task-related tags identified in first stage.
- Framework integrates automated domain identification and security contextualization through CWE mappings.
- Evaluated against established prompting methods, including vanilla, zero-shot, and CoT methods.
- Chunk truncates at the start of the step breakdown: "Task Description Classification Template".
