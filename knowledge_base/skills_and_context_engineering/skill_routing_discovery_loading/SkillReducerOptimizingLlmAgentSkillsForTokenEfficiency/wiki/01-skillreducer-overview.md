> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# SkillReducer Overview: Token-Efficiency Problem for LLM Agent Skills

**In one sentence:** LLM coding-agent skills inflate context-window cost and dilute attention, so the authors motivate SkillReducer by quantifying that injection cost.

## Key points

- LLM-based coding agents rely on skills, described as pre-packaged instruction sets that extend agent capabilities.
- Every token of skill content injected into the context window incurs both monetary cost and attention dilution.
- Skill content is injected into context upon invocation, making the cost recurring per use.
- Because context tokens are expensive, this injection incurs significant costs.
- At current API pricing, a 10,000-token skill costs $0.03 to $0.15 per invocation.
- Teams with frequent agent usage can spend hundreds of dollars (sentence truncated in chunk).
- The authors state they conduct a large-scale study to understand the severity of this problem (study details truncated in chunk).

---

## Title and authorship

The chunk contains only the paper title fragment, author list, and affiliations:

- Title: "SkillReducer: Optimizing LLM Agent Skills for Token Efficiency"
- Authors: Yudong Gao, Zongjie Li, Yuanyuan Yuan, Zimo Ji, Pingchuan Ma, Shuai Wang.
- Affiliations: The Hong Kong University of Science and Technology; Tsinghua University; Zhejiang University of Technology.
- Contact addresses given: {ygaodj, zligo, zjiag, shuaiw}@cse.ust.hk, yyyuan@mail.tsinghua.edu.cn, pma@zjut.edu.cn.

**Covers:** SkillReducer motivation and token-efficiency problem for LLM agent skills

## Abstract fragment: cost of skill injection

Verbatim claims present in the chunk:

- "LLM-based coding agents rely on skills, pre-packaged instruction sets that extend agent capabilities, yet every token of skill content injected into the context window incurs both monetary cost and attention dilution."
- "To understand the severity of this problem, we conduct a large-scale" (truncated).
- "upon invocation. Because context tokens are expensive, this injection incurs significant costs."
- "At current API pricing, a 10,000-token skill costs $0.03 to $0.15 per invocation, and teams with frequent agent usage can spend hundreds of" (truncated).

No methods, results, tables, or SkillReducer design details are present in this chunk.

**Covers:** SkillReducer motivation and token-efficiency problem for LLM agent skills
