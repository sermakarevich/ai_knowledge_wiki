# LLM Theory & Multimodal

Research on **core LLM theory, transformer architecture, reasoning mechanics, scaling properties, and multimodal models** (vision + audio + language).

## Subtopics
- [[agentic_systems_and_textual_optimization/agentic_systems_and_textual_optimization]] — Agentic decomposition vs monolithic models, and optimizing compound systems through text: residual tuning, equilibrium propagation, thinking-token economics. (5 papers)
- [[foundations_surveys_and_formal_theory/foundations_surveys_and_formal_theory]] — Surveys, textbooks and formal theory: what LLMs are, how to think about them scientifically, and their expressiveness limits. (6 papers)
- [[interpretability_and_behavior_analysis/interpretability_and_behavior_analysis]] — Opening the black box: interpretable weights, reverse-engineered attention, emotion steering, and where behavior breaks down. (5 papers)
- [[multimodal_vision_audio_and_world_models/multimodal_vision_audio_and_world_models]] — Beyond text: omnimodal stacks, visual reasoning primitives, video-as-computer, and world models. (5 papers)
- [[reasoning_cot_latent_and_looped/reasoning_cot_latent_and_looped]] — How models reason: chain-of-thought vs latent thought, looped/recurrent reasoning, and inference-time aggregation. (6 papers)
- [[transformer_architecture_and_mechanisms/transformer_architecture_and_mechanisms]] — The engine room: attention, MoD/MoE variants, recurrence, multi-token training objectives, consolidation, and sparsity. (8 papers)

## Tutorials

- [[tutorials/llm_blocks/index|llm_blocks]] — LLM building blocks with intuition, from-scratch PyTorch, tests against transformers, and reproducible plots: neural-net basics, tokens/embeddings, attention (GQA, QK-norm, KV cache), RoPE, normalization/residuals, SwiGLU MLP and MoE, linear attention/Gated DeltaNet, sampling, training dynamics, assembling a decoder that matches Qwen3 exactly.

## Articles

- [[../../media/2026-11-01-llm-architecture/article|LLM architecture article]] — article (2026-11-01): what is inside a language model and which parts set speed, memory, context limit and price; tokenizer and embeddings, attention (MHA, GQA, MLA, sliding window, sinks, KV cache), feed-forward and mixture of experts, residual stream and norms, output head and sampling, architecture families (dense, MoE, encoder-only, encoder-decoder, state-space and hybrids, diffusion, multimodal), scale and scaling laws, what training changes, inference components; running example gpt-oss-20b traced token by token with its parameter budget (lives in `knowledge/media/2026-11-01-llm-architecture/`).
- [[../../media/2026-12-10-dec-priority-papers/index|December 2026 priority papers (2026-12-10)]] — 24 papers on harness cost, recursive self-improvement, multi-agent honesty, science evals, agentic RAG and training, each with its distilled wiki summary.
- [[../../media/2026-12-17-dec-priority-papers/index|December 2026 priority papers (2026-12-17)]] — 22 papers on fixed-quality search, agents building systems, memory control, multi-agent worlds, latent-context harnesses, evaluation under scrutiny and new models, each with its distilled wiki summary and a diagram where applicable.
