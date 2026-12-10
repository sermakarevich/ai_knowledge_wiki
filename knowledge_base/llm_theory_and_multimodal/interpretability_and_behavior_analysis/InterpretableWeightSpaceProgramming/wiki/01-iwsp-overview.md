[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Interpretable weight-space programming builds transparent transformers
**In one sentence:** Interpretable weight-space programming (iWSP) has an LLM agent iteratively hand-write model weights and features directly in code without backpropagation, guided by a fixed evaluator's performance metric, to produce compact interpretable transformers and brain encoding models that are audited by an LLM judge and a rebuild-from-description test.
## Key points
- iWSP disallows any gradient-based training: the agent must draw on prior knowledge and reason over previous trials to hypothesize, "hand-craft", and refine human-interpretable computations, mirroring a human scientist's workflow.
- The loop is: LLM agent reads a task prompt and writes a model whose weights are set directly in code, then a fixed evaluator compares output with target y and returns a performance metric that guides the next revision.
- Each weight change is generally guided by prior knowledge and accompanied by a written explanation plus the resulting change in performance; LLM audits confirm the interpretability of the hand-crafted models.
- The paper validates iWSP first on canonical benchmarks such as arithmetic and sentiment classification, finding agents can craft compact, accurate networks directly.
- Applied to neural encoding across vision, language, and audition: in visual cortex iWSP outpredicts existing interpretable baselines, uncovers distinct computations across early/higher visual areas, and generalizes to unseen data.
- In language fMRI iWSP surfaces a confound in the data, and in auditory ECoG it systematically discovers interpretable acoustic features that predict neural activity.
- Interpretability audit has two parts: an LLM judge audits every saved model for training, rule violations, and uninterpretable edits; and a bottleneck test where an agent describes the best model in at most 200 words and a fresh agent session rebuilds it from that text alone.
- For algorithmic/NLP tasks original and rebuilt models achieve very similar performance (2 rebuilds per task, Fig. 1c); the joint claim is that iWSP aligns high predictive performance with human-interpretable scientific discovery.
---
## Abstract: what iWSP is and what it achieves
**Covers:** Abstract (arXiv:2611.18114v1 [cs.CE] 13 Nov 2026; authors Yash Mehta, Chandan Singh, Weijia Xu, Richard J. Antonello, Adeen Flinker, Nima Mesgarani, Michael F. Bonner, Nebojsa Jojic, Jianfeng Gao — Microsoft Research, Johns Hopkins University, Columbia University, New York University; code at github.com/csinva/weight-space-programming-autoresearch)

- Motivation stated verbatim: "Neural networks are powerful predictors, yet their opacity limits their usefulness in science, where the goal is explanation rather than mere prediction."
- Neuroscience example: "deep encoding models accurately predict brain activity in response to natural stimuli, but struggle to reveal which stimulus features drive those predictions."
- Method definition: "we introduce interpretable weight-space programming (iWSP), a method in which an LLM agent iteratively builds interpretable models by explicitly programming their weights and features in code, without gradient-based training (backpropagation)."
- Without backprop "the agent must draw on its prior knowledge and reason over previous trials to hypothesize, 'hand-craft', and refine human-interpretable computations mirroring the workflow of a human scientist."
- "LLM audits confirm the interpretability of the hand-crafted models."
- Two-stage validation: (1) "constructing transformers for canonical benchmarks such as arithmetic and sentiment classification, finding that LLM agents can successfully craft compact, accurate networks directly"; (2) "build neural encoding models across vision, language, and audition."
- Encoding results: "In the visual cortex, iWSP outpredicts existing interpretable baselines, uncovers distinct computations across early/higher visual areas, and generalizes to unseen data. In language fMRI, iWSP surfaces a confound in the data and in auditory ECoG, it systematically discovers interpretable acoustic features that predict neural activity."
- Overall claim: "these results establish iWSP as a general paradigm for aligning high predictive performance with human-interpretable scientific discovery."

## Introduction: from hand-written weights to the iWSP loop
**Covers:** Section 1 Introduction

- Historical framing: "In the early days of artificial neural networks, McCulloch and Pitts wrote every connection of small networks by hand to make them compute logical functions. The values of these weights were interpretable, allowing one to understand how the models worked."
- Contrast: "as massive networks trained with backpropagation have improved their performance, models have sacrificed this interpretability," raising "concerns around regulatory compliance, safety, and alignment" and limiting fields "such as neuroscience and social science, where trustworthy interpretation is often itself the end goal."
- Encoding-model context: "large neural-network based 'encoding models' that predict brain responses to natural stimuli, like images or text" are "often difficult to interpret, making it difficult to connect features of the input stimulus to brain activity."
- Loop mechanics: "iWSP guides a frontier agent to directly write a model while disallowing any training. Then, a fixed evaluator measures its performance, and the agent revises it iteratively (Fig. 1)."
- Consequence of disallowing training: "requires the agent to reason and implement each change in text/code, so weight changes are generally guided by the agent's prior knowledge and each change is accompanied by a written explanation and resulting change in performance."

## Figure 1: loop, evaluators, and audit design
**Covers:** Figure 1a–1c and caption

| Setting | Hand-written object | What the fixed evaluator does | Performance metric |
|---|---|---|---|
| Algorithmic / NLP tasks (e.g. `12345+67890=` → `080235`) | A handwritten transformer that directly outputs the answer token by token; example code sets entries like `model.layer1[0, 3] = 1.0`, `model.layer1[1, 0] = -4.0`, `model.layer2[0, 1] = 2.5`, `model.layer2[2, 4] = -1.5` | Generates the answer token by token; compares the output with y | Exact-match accuracy |
| Brain encoding models | A handwritten neural network that outputs feature embeddings | Fits ridge regression from those features to recorded responses, evaluates on visible stimuli | Pearson correlation |

- Audit panel (Fig. 1b): "After the search, an LLM judge audits every saved model for training, rule violations and uninterpretable edits."
- Bottleneck test: "an agent (Opus 5.5) describes the best model in at most 200 words and a fresh session of the agent rebuilds it from that text alone, shown here for an addition task."
- Worked example quoted: "This model adds in one cross-attention read, treating the sum as an angle on a ten-sector ring..." for an Addition model with 27 parameters.
- Readout (Fig. 1c): "In the algorithmic/NLP tasks for example, we find that the original and rebuilt models achieve very similar performance (2 rebuilds per task)" — axes shown as Rebuilt (%) vs Original (%), with Algorithmic at ~100 hidden accuracy and NLP spanning ~50–100.

## Relation to prior work
**Covers:** Introduction closing paragraph (literature placement)

- "One line of work builds inherently interpretable models, though their constrained form often limits accuracy on hard problems."
- "Recent work uses autosearch to discover effective programs to solve hard problems," and "Such programs can be translated into neural networks using a domain-specific language or alternatively these weights can be generated by training a network to do so."
- "In weight-space programming, the agent instead reads and edits the weights itself, potentially guided by mechanistic interpretability approaches, such as computing activation differences."
- The paper's extension: "we require that weight-space edits be interpretable and then iteratively update weights to optimize a performance objective."
- Interpretability guarantee: "we audit the resulting models (both manually and with LLMs as a judge), and quantitatively test whether they can be rebuilt from a short text description (Fig. 1b)."
