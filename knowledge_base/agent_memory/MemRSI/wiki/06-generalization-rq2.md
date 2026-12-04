> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Generalization (RQ2): Beyond Accuracy on Training Benchmarks
**In one sentence:** One Mem-Gallery-trained memory policy improves memory on Mem-Gallery plus seven unseen settings, helps managers of all sizes, and stays useful when a different answer agent reads the memory.
## Key points
- One Mem-Gallery manager policy, applied unchanged with no target training or checkpoint selection, improves over MemRSI-Env on Mem-Gallery and in all seven unseen settings (eight settings total).
- The same policy matches or exceeds UniversalRAG and NGM throughout (Table 3 in source).
- Largest gains are where histories are long or mixed: +10.4 points on MemLens, +11.3 on LongMemEval-v2 Enterprise, and +11.1 points of exact match on PersonaMem (Fig. 10 in source).
- On LongMemEval-v2, the two retrieval baselines fall to 24.0 on average while the learned memory stays at 53.3, linked in the chunk to retrieval pipelines favoring conversational context (Wu et al., 2026).
- With the answer agent fixed, training improves every manager on both Mem-Gallery and MemEye (Fig. 4 in source): Gemma4-4B by more than 20 points on both, Qwen3.5-9B by 4–6, and Qwen3.8-27B by 1–4.
- Keeping the evolved 9B bank fixed and changing the reader (two Qwen models, GPT, and Claude) gives every answer agent 3.8 to 6.3 points more with the learned bank than with the MemRSI-Env bank (Fig. 5 in source).
- The chunk's claim about what transfers: how the manager organizes a history, not fit to particular questions, and the memory itself rather than fit to the 9B answer agent used in training.
---
## Goal of this section
**Covers:** Section 4.3 Generalization (RQ2)

> "Beyond accuracy on the training benchmarks, a useful memory policy should also generalize to new histories, model backbones, and answer agents. This section therefore applies the Mem-Gallery policy to unseen benchmarks, repeats policy learning with other manager backbones, and reads the learned memory with other answer agents."

## Unseen histories and benchmarks
**Covers:** Section 4.3, unseen-benchmark transfer

- Apply the Mem-Gallery manager unchanged to each target history, with no target training or checkpoint selection.
- It improves over MemRSI-Env on Mem-Gallery and in all seven unseen settings.
- It matches or exceeds UniversalRAG and NGM throughout (Table 3).
- Biggest gains where histories are long or mixed:

| Setting | Gain reported |
|---|---|
| MemLens | 10.4 points |
| LongMemEval-v2 Enterprise | 11.3 points |
| PersonaMem | 11.1 points of exact match |

- LongMemEval-v2 contrast: "its web and enterprise histories are far from conversational, and the two retrieval baselines fall to 24.0 on average, consistent with the reported bias of retrieval pipelines toward conversational context (Wu et al., 2026), while the learned memory stays at 53.3."
- Chunk conclusion: "What transfers is therefore how the manager organizes a history, not a fit to particular questions."

## Different manager backbones
**Covers:** Section 4.3, manager-size transfer (Fig. 4)

- With the answer agent fixed, training improves every manager on both Mem-Gallery and MemEye.
- "The smaller the manager, the larger the gain."
- Reported gains:

| Manager | Gain on both benchmarks |
|---|---|
| Gemma4-4B | more than 20 points |
| Qwen3.5-9B | 4–6 points |
| Qwen3.8-27B | 1–4 points |

- Chunk explanation: "An untrained small model writes poor memory and has the most to gain, but even the 27B manager, which already writes a strong bank, still improves."

## Different answer agents
**Covers:** Section 4.3, reader transfer (Fig. 5)

- Keep the evolved 9B bank fixed and change who reads it: two Qwen models, GPT, and Claude.
- "Every answer agent scores 3.8 to 6.3 points higher with the learned bank than with the MemRSI -Env bank."
- Chunk conclusion: "The improvement therefore lies in the memory itself rather than in a fit to the 9B answer agent used during training."
