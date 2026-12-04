> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Context Engineering Fundamentals

**In one sentence:** Because context is a finite resource that degrades model focus as it grows (context rot), building capable agents means curating the smallest possible set of high-signal tokens across system prompts, tools and examples, rather than just writing better prompts.

## Key points
- Context engineering is the natural progression of prompt engineering: it covers curating and maintaining the optimal set of tokens during LLM inference, including everything outside the prompt (system instructions, tools, MCP, external data, message history).
- Prompt engineering is a discrete task of writing instructions; context engineering is iterative, and the curation happens each time we decide what to pass to the model, because an agent in a loop keeps generating new data.
- Context rot: as the number of tokens in the window grows, the model's ability to accurately recall information from it decreases; this shows up in all models, though some degrade more gently.
- The cause is architectural: transformers let every token attend to every other token, giving n² pairwise relationships for n tokens, and models see fewer long sequences in training, so they have fewer specialized parameters for context-wide dependencies.
- The result is a performance gradient, not a hard cliff: models stay capable at long contexts but with reduced precision for retrieval and long-range reasoning. Context has diminishing marginal returns and an "attention budget".
- The guiding principle: find the smallest possible set of high-signal tokens that maximizes the likelihood of the desired outcome.
- System prompts should sit at the "right altitude", between brittle hardcoded if-else logic and vague guidance that falsely assumes shared context; minimal does not mean short.
- Tools should be self-contained, non-overlapping and token-efficient; examples should be a few diverse, canonical ones, not a laundry list of edge cases.

---

## Context engineering vs. prompt engineering
- Context: "the set of tokens included when sampling from a large-language model (LLM)". The engineering problem is optimizing the utility of those tokens against the inherent constraints of LLMs.
- The central question shifts from finding the right words to: "what configuration of context is most likely to generate our model's desired behavior?"

| | Prompt engineering | Context engineering |
|---|---|---|
| Scope | Writing and organizing LLM instructions, especially system prompts | Curating and maintaining the optimal set of tokens during inference, including information outside prompts |
| Typical use | One-shot classification or text generation | Agents running over multiple turns and longer time horizons |
| Nature | Discrete task | Iterative; curation happens each time we decide what to pass to the model |

- Managing the entire context state: system instructions, tools, Model Context Protocol (MCP), external data, message history.
- An agent running in a loop generates more and more data that could matter for the next turn, so information "must be cyclically refined". Context engineering is "the art and science of curating what will go into the limited context window from that constantly evolving universe of possible information."

## Why context engineering is important to building capable agents
- LLMs, like humans, lose focus or get confused at a certain point. Needle-in-a-haystack-style benchmarks revealed context rot.
- Context must be treated as "a finite resource with diminishing marginal returns". Like human working memory, LLMs have an "attention budget"; every new token depletes it by some amount.
- Mechanism: the transformer architecture gives n² pairwise relationships for n tokens; as context grows, the ability to capture them is stretched thin, creating tension between context size and attention focus.
- Training data skews toward shorter sequences, so models have less experience with context-wide dependencies.
- Position encoding interpolation lets models handle longer sequences by adapting to the originally trained smaller context, at some cost to token position understanding.

## The anatomy of effective context
Guiding principle: the "smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome."

| Component | Guidance | Failure mode |
|---|---|---|
| System prompts | Extremely clear, simple direct language, at the right altitude; organize into sections (`<background_information>`, `<instructions>`, `## Tool guidance`, `## Output description`) with XML tags or Markdown headers | Hardcoded brittle logic (fragile, costly to maintain) vs. vague high-level guidance (no concrete signals, falsely assumed shared context) |
| Tools | Contract between agent and information/action space; return token-efficient information and encourage efficient behavior; self-contained, robust to error, clear intended use; descriptive, unambiguous parameters | Bloated tool sets covering too much functionality or with ambiguous decision points |
| Examples (few-shot) | Curate a set of diverse, canonical examples portraying expected behavior | Stuffing a laundry list of edge cases into the prompt |

- Formatting of prompts is likely becoming less important as models become more capable.
- Prompting process: start with a minimal prompt on the best available model, then add clear instructions and examples based on failure modes found in testing.
- Tool test: "If a human engineer can't definitively say which tool should be used in a given situation, an AI agent can't be expected to do better." A minimal viable tool set also makes pruning context over long interactions more reliable.
- Examples are "the 'pictures' worth a thousand words" for an LLM.
- Overall: keep context "informative, yet tight". The next topic is dynamic retrieval of context at runtime.

**Covers:** From the introduction through "The anatomy of effective context" (system prompts, tools, examples), ending at the lead-in to runtime retrieval.
