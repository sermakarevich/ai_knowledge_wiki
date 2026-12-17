> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Training Ablations and Related Work
**In one sentence:** ACs pay an encoder pass before prefill — worth it only with a small or precomputed encoder — but reconstruction-first training lets All-Layer KVs and Hidden Residuals match a text-plus-LoRA reader with the reader frozen, and ACs extend harness/model co-design to the architectural level by adding harness-declared encoders and write modes beyond the token interface.
## Key points
- With 0.6B and 1.7B encoders, ACs reach the first token in 48 ms and 65 ms respectively, against 81 ms for text, while a 4B encoder is slower than text at this short context at 114–117 ms for every write mode.
- The 1.9× speedup of Section 3.1 comes from an encoder smaller than the reader and ten times more documents, and when documents are turned into ACs in advance, as in corpus compression, All-Layer KVs reach the first token in 26 ms.
- Reconstruction before task training is necessary for Input Embeddings and Hidden Residuals.
- With enough task data the reader can stay fully frozen: All-Layer KVs come within 0.5 points of a reader LoRA on text and Hidden Residuals within 1.9 points, while Input Embeddings need the reader adapted.
- Encoder size sets the tradeoff between accuracy and speed for the same amount of training.
- Prior harness, prompt, and agent post-training methods change code, prompts, or weights but keep the token interface, whereas ACs add AC encoders and write modes to this design space and remain complementary, including with a reader LoRA.
- Across four workloads, ACs make visible information that harnesses currently discard — retrieval results, long-context documents, compactions, and subagent trajectories — while keeping the model itself frozen and remaining compatible with the completions API.
---
## Prefill but pay for an encoder pass

ACs still pay for an encoder pass before prefill. At the short context tested, only encoders smaller than the reader win on time-to-first-token:

| Configuration | Time to first token |
| --- | --- |
| ACs with 0.6B encoder | 48 ms |
| ACs with 1.7B encoder | 65 ms |
| Text | 81 ms |
| ACs with 4B encoder, every write mode | 114–117 ms |
| All-Layer KVs precomputed for corpus compression | 26 ms |

> "Note that the 1.9× speedup of Section 3.1 comes from an encoder smaller than the reader and ten times more documents. When the documents are turned into ACs in advance, as in corpus compression, All-Layer KVs reach the first token in 26 ms."

**Takeaway on training and freezing the reader:**

> "Reconstruction before task training is necessary for Input Embeddings and Hidden Residuals. With enough task data, the reader can stay fully frozen: All-Layer KVs come within 0.5 points of a reader LoRA on text, and Hidden Residuals within 1.9 points, while Input Embeddings need the reader adapted. The encoder size then sets the tradeoff between accuracy and speed for the same amount of training."

## Figure 7: Training and ablations on controlled HotpotQA

![Figure 7 panel](images/source-p11-1.png)

![Figure 7 panel](images/source-p11-2.png)

![Figure 7 panel](images/source-p11-3.png)

> "_Figure 7._ Training and ablations on controlled HotpotQA (200 dev questions, gold documents in the top 20; Qwen3-4B-Instruct-2507 reader). (a) Reconstruction first vs. task training from scratch. (b) Reader trained vs. frozen, trained on about 90k questions (1,000 dev questions; the text + LoRA curve is trained on the same questions). (c) Input-Embedding encoder sizes. (d) Time to first token, one request."

The figure panels cover: (a) reconstruction first, (b) train the reader?, (c) encoder size, and (d) time to first token. In panel (d) the chunk text gives 48 ms for the 0.6B encoder, 65 ms for the 1.7B encoder, 114–117 ms for the 4B encoder across write modes, and 26 ms for precomputed All-Layer KVs, against 81 ms for text.

## 4 RELATED WORK

### Harness design and harness/model co-design

Automated harness design keeps the model fixed and searches over agent code or workflows (Hu et al., 2025; Zhang et al., 2025b;a; Lee et al., 2026) or over prompts (Agrawal et al., 2026); Tressoir unifies online, offline and human-in-the-loop design and evolution of multi-agent systems (Ngom et al., 2026). Agent post-training instead fine-tunes or RL-trains the model inside a given harness (Chen et al., 2023; Pan et al., 2025; Jin et al., 2025). Joint methods alternate weight updates with harness search (Kim et al., 2026) or optimize weights and prompts together (Soylu et al., 2024; Bo et al., 2026).

> "All of these change code, prompts or weights but keep the token interface. ACs add AC encoders and write modes to this design space and are complementary; our reader model can also take a LoRA adapter."

### Multimodal and structured-data encoders

Multimodal models (Li et al., 2023; Liu et al., 2023a) and models for graphs, tables, point clouds and molecules (Perozzi et al., 2024; Su et al., 2024; Xu et al., 2024; Liu et al., 2023b) connect a side encoder to the language model for each input modality. Most write the encoder's outputs to the input embeddings; Flamingo instead adds gated cross-attention layers (Alayrac et al., 2022), and Qwen3-VL also adds visual features to the hidden states of the first three LLM layers (Bai et al., 2025), similar to Hidden Residuals. ACs apply this mechanism to the harness's own data, with encoders declared by the harness.

### Compressing context into latent values

Context compressors train a model to turn text into a few tokens, vectors or per-layer keys and values that it then conditions on (Mu et al., 2023; Ge et al., 2024; Zhang et al., 2025d), or to read a small encoder's output through cross-attention (Yen et al., 2024). Closest to these experiments are xRAG, which maps a retriever's embedding of each document into the model as one token (Cheng et al., 2024), as in the retrieval QA setting, and LLoCO, which compresses long contexts offline and adds in-domain LoRA fine-tuning (Tan et al., 2024), as in corpus compression.

> "Each method fixes the encoder, what it compresses and where the result is written; with ACs, the harness makes these choices at any turn."

### Trained, fitted and evicted KV caches

Prefix-Tuning, Cartridges and Attention Matching learn or fit compact KVs for a fixed task or document (Li & Liang, 2021; Eyuboglu et al., 2025; Zweiger et al., 2026). All-Layer KVs include this case — the corpus compression experiment refines the Attention Matching fit by gradient descent — and add KVs computed online by AC encoders. Methods that shrink an existing cache by evicting entries (Zhang et al., 2023; Li et al., 2024; Kim et al., 2025) are orthogonal.

### Latent communication between agents

Latent multiagent methods replace text messages between models with expected output embeddings (Pham et al., 2024), KV caches (Fu et al., 2026; Shi et al., 2026; Zou et al., 2026), last-layer hidden states (Du et al., 2026) or latent thoughts extracted from agent states (Zheng et al., 2025), all derived from the sender's internal states. In the paper's multi-agent experiment, a harness-declared AC encoder instead reads each subagent's full trajectory, so the subagents run unchanged.

### Context management in agents

Long-horizon agents often summarize their history as it grows, which can lose critical details. Context-Folding and AgentFold train agents to fold completed sub-tasks into a condensed record (Sun et al., 2025; Ye et al., 2025), ACON optimizes compression guidelines (Kang et al., 2026), and MEM1 trains agents to keep a compact internal state (Zhou et al., 2025). These methods improve what the agent keeps in its context; ACs change how it is represented, and the two compose.

## 5 CONCLUSION

> "In conclusion, we argued that harness/model co-design should extend to the architectural level, allowing a harness to communicate with a model beyond its native token channel. ACs let the harness program encoders that turn arbitrary information into latent values written as input embeddings, hidden residuals, or KV pairs. Our method remains compatible with the completions API and applies to any harness. Across four workloads, ACs make visible information that harnesses currently discard, be it retrieval results, long-context documents, compactions or subagent trajectories, while keeping the model itself frozen. We also provide insights for training ACs with each write mode, including when the model itself can stay frozen, and judging accuracy/efficiency tradeoffs."

The chunk then begins the **REFERENCES** section (starting with Adams et al. and continuing through entries around D); those bibliography entries are covered by the following reference chunks.

**Covers:** End of the training/efficiency ablations — time-to-first-token ("prefill but pay for an encoder pass"), Figure 7 on controlled HotpotQA (reconstruction-first, reader adaptation, encoder size, time-to-first-token) — Section 4 Related Work, Section 5 Conclusion, and the start of References.
