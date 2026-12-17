> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# jina-decision-v1: Efficient Decisions from a Token the Language Model Never Generates

**In one sentence:** jina-decision-v1 adapts Gemma 4 26B-A4B so that a separate 267-row marker inventory and a bias-free head read the final prompt state to return a distribution over caller-supplied closed answers — without generating any answer token — reaching 82.3 on its new 14-task security benchmark and 69.81 on the public Decision Index 0.3.

## Key points

- The interface is a closed decision inside control flow: the caller supplies a text state and one or more closed questions with candidate answers, and the model returns a distribution over the offered answers that the program acts on to route, block, defer, or request review.
- Probabilities are conditional on the offered answer set and are not normalized across questions, so each question is scored independently against only the markers it offers.
- The backbone is the instruction-tuned Gemma 4 26B-A4B mixture-of-experts model, with 25.2B parameters, 3.8B active per token, 30 layers, and hidden size 2816.
- Answer markers come from a separate inventory of 267 trainable rows — 255 for choice options, 10 for ordinal levels, and 2 for yes/no — while the original text-token embeddings remain frozen; the marker embedding and head add about 1.50M parameters.
- A bias-free head $W \in \mathbb{R}^{267 \times 2816}$ maps the final prompt state $h$ to one logit per marker, $s = Wh$, in a single forward pass that samples no continuation.
- The prompt contains the state, one question, the tagged options, and the cue "The marker:"; with thinking disabled, $h$ is read at the final prompt token, and questions about the same state reuse its key-value cache instead of attending to each other.
- The three low-rank finetunes with nested parameter targets are trained on one mixture of general and security decisions and averaged; the resulting weights are released at `jinaai/jina-decision-v1` under CC BY-NC 4.0.
- jina-decision-v1 scores 82.3 on the assembled security benchmark, 7.9 points above the best external system, and 69.81 on the public text Decision Index 0.3, the highest among the systems compared.

---
## Abstract

Antonis Krasakis, Emilia Garcia Casademont, Feng Wang, and Han Xiao (Jina AI by Elastic, San Francisco) present jina-decision-v1 as a model that "takes a text state and one or more closed questions and returns a distribution over the answers each question offers."

Security is the motivating gap: the public Decision Index groups its benchmarks into knowledge, language, retrieval, tools, and arts, "with no security area," so the authors assemble a security benchmark of 14 tasks over agent guardrails, policy and refusal, and security reasoning and triage, drawn from 30 open-licence source repositories.

Reported headline results:

| Benchmark | jina-decision-v1 | Comparison stated in the abstract |
|---|---|---|
| New security benchmark (14 tasks) | 82.3 | 7.9 points above the best external system |
| Public text Decision Index 0.3 | 69.81 | Highest among the systems compared |

## 1. Introduction

Many programs need a closed decision inside their control flow: a support desk routes a ticket to one of the listed teams, an agent checks whether a tool call is safe to run, and a triage system places a report on a severity scale. The program supplies the candidate answers and their meaning with each request and acts on the probability of each answer.

The risk is highest for security decisions, because "agent guardrails, prompt-injection detection, and secret-exfiltration checks run on untrusted text at every step of an agent, and one missed decision lets a harmful action through." The authors therefore assemble a security benchmark from open-licence sources with official evaluation splits and train for both it and the public Decision Index.

The model tags each candidate answer with a token from a separate marker inventory, and a small head scores the markers from the final prompt position, "so no answer string is generated." Each question is scored in its own sequence, and questions about the same state reuse its key-value cache.

The paper makes three contributions:

1. A marker parameterization for a pretrained causal decoder: offered answers are tokens from a separate table, and a small head scores them from the final prompt state.
2. A security benchmark of 14 tasks over agent guardrails, policy and refusal, and security reasoning and triage.
3. A training recipe that averages three nested low-rank updates fitted on one mixture of general and security decisions, keeping both skills in one model "where specialists trained one after another give up one for the other."

## 2. Decision Model

### Task

A request contains a state (text or a JSON value rendered as text) and one or more closed questions with caller-supplied criteria:

| Question type | Options offered | What is returned |
|---|---|---|
| _choice_ | 1–255 named options | The most probable option and the option distribution |
| _binary_ (called `noul` in the API) | Either side may have a description | The probability of yes |
| _ordinal_ (called `score`) | 2–10 ordered levels | Their distribution and expected zero-based level index |

### Architecture

The backbone is the instruction-tuned Gemma 4 26B-A4B, with 25.2B parameters, 3.8B active per token, 30 layers, and hidden size 2816. It retains the causal attention and expert routing of the backbone, and the original token embeddings remain frozen.

A separate input table holds 267 trainable marker rows, whose IDs follow the pretrained vocabulary and whose embedding scale matches the backbone:

| Marker rows | Count |
|---|---:|
| Choice options | 255 |
| Ordinal levels | 10 |
| Yes and no | 2 |
| **Total** | **267** |

A separate bias-free head $W \in \mathbb{R}^{267 \times 2816}$ maps the final prompt state $h$ to one logit per marker. The marker embedding and head add about 1.50M parameters.

Figure 1 illustrates scoring a two-option choice question: each option is tagged with a marker token whose embedding comes from the separate trainable table, text tokens keep their frozen embeddings, the marker head reads the final prompt state $h$ at the cue, and serving normalizes only over the offered markers $A = \{m_0, m_1\}$. "No answer token is generated."

### Prompt and readout

The user turn contains the state, one question, the tagged options, and the cue "The marker:" (Figure 1; Appendix D). The chat template of the backbone is applied with thinking disabled, and $h$ is read at the final prompt token.

Choice and ordinal marker IDs identify prompt slots and carry no fixed meaning. Questions about the same state do not attend to each other; the causal attention of the backbone is unchanged, so the identical token prefix forms an ordinary key-value cache — a later question reuses the cached state and prefills only the tokens that follow it.

### Inference

One forward pass over the prompt produces the marker logits $s = Wh$ and does not sample a continuation. Let $M$ be the marker inventory and $A \subseteq M$ the markers this question offers. At temperature $T > 0$, the returned distribution is over those markers only:

$$
q_i(T) = \frac{\exp(s_i/T)}{\sum_{j \in A} \exp(s_j/T)}
$$

As the paper puts it: "The answer is this distribution, and no token is generated."

**Covers:** Title, abstract, §1 Introduction, and §2 Decision Model — task definition, Gemma 4 backbone, separate marker embedding/head architecture, prompt and readout, and inference without generating an answer.
