> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Introduction and Activation Context
**In one sentence:** The paper argues that harnesses should stop being forced to flatten everything into text tokens and instead programmatically write specialized latent values — Activation Contexts — directly into the main model as embeddings, hidden residuals, or KV pairs, which in the reported evaluations (with the main model frozen) preserves information with far fewer tokens across four workloads.

## Key points
- Current harnesses communicate with models only via text or audiovisual token channels, so everything must be flattened into native tokens and whatever does not fit is summarized or dropped — for example, long trajectories are compacted into summaries, subagents return only their final answers, and retrieval shows only a few candidates.
- Current harness/model co-design is largely an extension of post-training (generate trajectories with the harness, reinforce the correct ones) and leaves the harness–model communication channel unchanged, so the truncation losses remain fundamentally unaddressed.
- The proposed alternative is Activation Context (AC): the harness dynamically programs specialized sub-models (AC encoders) that turn arbitrary information into latent values written into the model as input-layer embeddings, hidden-layer residuals, or directly ingested key-value (KV) pairs.
- There are three write modes: Input Embeddings replace token embeddings and every layer above is derived from them; Hidden Residuals additionally write to selected layers; All-Layer KVs write keys and values into every layer's cache without a forward pass.
- AC encoders can compute ACs online (e.g., for a compacted trajectory or retrieved documents), or ACs can be trained offline in advance without an encoder (encoder-free ACs) and plugged in on demand (e.g., a document reused across queries).
- In all four evaluated workloads the main model stays frozen and only its inputs are trained: retrieval QA matches or exceeds text accuracy with 9–19× fewer tokens; LongHealth corpus compression matches the 79.5% full-text accuracy with 10× fewer tokens and reaches 81.5% with further training; compacted-trajectory resumption preserves full-context information while compacting 5.6× faster than text summarization; multi-agent synthesis picks a correct run on 86.6% of DeepMath-103K problems where only some subagents are right, versus 76.5–77.2% for text-based synthesis.
- Training generally keeps the main model frozen (a joint LoRA adapter is also supported), starts from a general reconstruction phase before task-specific training, and — with enough training data — the encoder alone suffices without adapting the main model.

---
## Abstract: the problem and the claim

> "Agent harnesses communicate with models via text or audiovisual token channels. Current harness/model codesign, largely an extension of post-training, leaves this channel fixed, forcing the harness to flatten all values into native tokens and truncate information at critical points: long trajectories are compacted into summaries, subagents return only their final answers, and retrieval shows only a few candidates."

> "We propose an alternative form of co-design at the architectural level. The harness dynamically programs specialized sub-models that turn arbitrary information into _Activation Contexts_ : latent values written into the model as input-layer embeddings, hidden-layer residuals or directly ingested key-value (KV) pairs. Previously elided or summarized information can then be efficiently made visible to the model without overflowing its context window."

The abstract states the evaluation scope plainly:

> "We evaluate Activation Contexts on four workloads to show their ability to preserve information with fewer tokens. In all four, the model itself stays frozen; only its inputs are trained."

## 1 Introduction: information loss in text-only harnesses

A harness is defined in the chunk as "the code that orchestrates LLM calls, executes generated commands and provides context." The introduction argues the loss is most visible in long-horizon, multi-agent harnesses such as those used for coding and deep research:

- **Compaction:** a long trajectory is replaced with a short text summary, "forcing the agent to rederive or lose what the summary left out."
- **Subagents:** subagents return only their final answers to the main agent, without the internal process behind them.
- **Retrieval:** only a limited number of candidates can be shown, for cost and context reasons.
- **Reused corpora:** a domain-specific corpus reused across many queries must either occupy the context window in full and cost a prefill operation every time it is used, or be cut down to selected passages, losing information.

Current co-design does not fix this. The chunk describes it as largely an extension of post-training: it generates trajectories with the given harness (or synthesizes them with an oracle agent), then reinforces the correct ones to better align the model with the harness. That approach is simple and general, and applies out-of-the-box to any harness and domain — but "since the communication channel between the harness and model remains unchanged, the limitations above remain fundamentally unaddressed."

## Our approach: treat harness data like a modality

The inspiration is multimodal models, where a side model tailored to an input modality (e.g., vision transformers for images, audio encoders for audio) attaches vector embeddings to the main model's input stream. These embeddings form a dense, continuous "vocabulary" better adapted to the modality than text tokens. The paper argues the harness's own data — trajectories, subagent outputs, retrieved documents — should be treated the same way and have encoders of their own. It further argues that, unlike most multimodal approaches that write only to the input stream, nothing prevents writing to internal activations or KVs for more representational power, "which we find substantially increases the information conveyed."

In the proposed interface, the harness declares arbitrary data types, maps them to specific sub-models, and determines how they plug into the main model as latent values. A harness places ACs in its trajectory "the same way it places images today," and chooses one of three write modes (Figure 1b):

![Figure 1: the three Activation Context write modes](images/source-p2-1.png)

| Write mode | What is written | Effect described in the chunk |
|---|---|---|
| Input Embeddings | Replace token embeddings | Every layer above is derived from them |
| Hidden Residuals | Additionally write to the hidden states of selected layers | Writes beyond the input stream to selected layers |
| All-Layer KVs | Keys and values ingested directly into every layer's KV cache | Written without a forward pass |

Two production modes are distinguished:

- **Online AC encoders** compute ACs at run time, as for a compacted trajectory or retrieved documents.
- **Encoder-free ACs** are trained offline in advance without an encoder and plugged in on demand, as for a document reused across queries (Figure 1a). For these, the written values themselves are treated as trainable parameters, starting from a closed-form fit and refined with gradient descent.

Practical constraints stated in the chunk:

- "To keep the KV cache correct, writes only apply to the ongoing turn and are subsequently cached."
- "The interface is inspired by the completions API and is compatible with existing harnesses."
- Input Embeddings and Hidden Residuals are supported through vLLM; All-Layer KVs are supported through a custom engine.
- Training recommendation: start from a general reconstruction phase before task-specific training. The chunk reports that both the reconstruction phase and the choice of write mode matter, and that with enough training data the encoder alone suffices without adapting the main model (ablations are deferred to Section 3.5).

## Relation to prior work

The chunk frames several lines of work as special cases of Activation Context:

- Multimodal models, encoders for structured data (graphs, tables, 3D scenes, molecules), and context compressors such as ICAE and xRAG write encoder-produced embeddings.
- Prefix-Tuning, Cartridges, and Attention Matching fit all-layer KVs offline for a fixed task or document; gist tokens predict them from a prompt.
- Recent latent multi-agent methods pass hidden states or KVs between models.

The claimed gap: "To our knowledge, none of these works frames the problem as general harness/model co-design meant to handle the variety of events a harness has to deal with." Activation Context is presented as putting them behind a programmable, general-purpose interface usable by any harness seamlessly (including existing ones) and trainable for any domain.

## Results preview (as stated in the introduction)

| Workload | Activation Context result | Text / full-context baseline in the chunk |
|---|---|---|
| Retrieval QA on HotpotQA (top 100 BM25 results) | 58.0% accuracy using 1.3k tokens; matches text over the top 200 with about 19× fewer tokens | 54.4% accuracy for the same results as text, using 12.1k tokens |
| Corpus compression on LongHealth | Matches 79.5% after 0.5M training tokens; reaches 81.5% after 1M training tokens, with 10× fewer tokens than the full context (abstract) | Full 60k-token context: 79.5%; Attention Matching: 75.3%; Cartridges: 69% after 100M training tokens (abstract: ~100× more training tokens at the same size) |
| Resuming compacted agent trajectories from Long Code Arena | At 10× compression, solves as many tasks as the full context (69.5% vs 69.0%); on the hardest quarter needs 27.7k continuation tokens; 5.6× faster to compute than the summary | Full context: 69.0% solved, 28.9k continuation tokens on the hardest quarter; text summary: 33.4k continuation tokens |
| Multi-agent synthesis on DeepMath-103K | A synthesizer reading subagent trajectories as ACs picks a correct run on 86.6% of problems where only some subagents are right | Textual synthesis: 76.5–77.2% |

## Our contributions

The introduction lists three contributions:

- A richer interface for harness/model co-design at the architectural level: the harness declares AC encoders or encoder-free ACs and writes them into the model in three modes, while keeping the KV cache correct and staying compatible with the completions API.
- A study of how to train ACs for task specialization, covering the role of a reconstruction phase before task-specific training, the choice of write mode, and whether the main model needs to be adapted.
- An evaluation on four agentic workloads, each tied to a source of information loss in current harnesses, where ACs improve accuracy, token efficiency, or both.

## 2 Activation Context

This section is introduced as describing "the Activation Context interface, its three write modes, the training of AC encoders, and how the inference engine serves ACs." Only its first subsection begins in this chunk.

### 2.1 Background: the Completions Interface

The chunk describes the current interface the harness uses (Figure 2, top):

- Each call sends a trajectory: a list of messages with roles (system, user, assistant, tool), whose content is a list of typed parts such as text or images.
- The model replies with the next assistant message, which may contain tool calls; the harness executes them and appends their results as tool messages before the next call.
- An inference engine sits between the two. It renders the messages into tokens with the chat template, maps text tokens to embeddings and image or audio parts to vectors from a modality encoder, and runs the model.

**Covers:** Title, abstract, Section 1 (Introduction, including Our Approach, Relation to prior work, Results, and Our Contributions), and the start of Section 2 through 2.1 Background: the Completions Interface.
