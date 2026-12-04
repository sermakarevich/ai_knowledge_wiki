> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AI-Use Statement and Declarations
**In one sentence:** This chunk contains the paper's AI-use, ethics, and reproducibility declarations plus the start of the references and Appendix A, stating AI-assisted writing/coding/analysis with author responsibility, benchmark-only human-subject scope with audited hosted-model use, and code-only public release with retained task-level outcomes in a separate supplement.
## Key points
- The authors led the research while AI tools assisted with writing, coding, and analysis, and the authors revised, checked, and take full responsibility for the final paper.
- The work uses existing agent benchmarks and collects no new human-subject data.
- Experiments invoke hosted language-model services with model identities, token usage, failures, and costs recorded for audit, while credentials and private service metadata are excluded from released artifacts.
- Applications involving safety-critical instructions require a separate safety assessment beyond the task-success and token metrics studied here, with deployment trade-offs discussed in Section 6.
- The public code repository provides the core predictor, evaluation utilities, data-collection code, and DeepSeek Harness plugin.
- The separate review supplement contains retained task-level outcomes, embeddings, and scripts for recomputing main metrics, RQ3 curves, threshold sweeps, selection components, and Ridge controls.
- The public release contains code only; experimental protocols and proofs appear in the appendix.
---
## AI Use Statement
> "The authors led the research, with AI tools providing assistance in writing, coding, and analysis. The authors revised and checked the content and take full responsibility for the final paper."

## Ethics Statement
> "This work uses existing agent benchmarks and collects no new human-subject data. Experiments invoke hosted language-model services; model identities, token usage, failures, and costs are recorded for audit, while credentials and private service metadata are excluded from released artifacts."

> "Applications involving safety-critical instructions require a separate safety assessment beyond the task-success and token metrics studied here. Deployment trade-offs are discussed in Section 6."

## Reproducibility Statement
> "The public code repository provides the core predictor, evaluation utilities, data-collection code, and DeepSeek Harness plugin."

> "The separate review supplement contains retained task-level outcomes, embeddings, and scripts for recomputing main metrics, RQ3 curves, threshold sweeps, selection components, and Ridge controls."

> "The public release contains code only; experimental protocols and proofs appear in the appendix."

## References (partial in this chunk)
- Begins with Task2Vec (Achille et al., 2019), Self-RAG (Asai et al., 2024), Generalized random forests (Athey et al., 2019), optimal transport for domain adaptation (Courty et al., 2017), uplift modeling benchmark (Diemert et al., 2021), selective classification (El-Yaniv and Wiener, 2010), OpenAI function calling (Eleti et al., 2023), and SWE-Skills-Bench (Han et al., 2026), continuing through SkillRouter / policy learning references on page 12 of the paper.
- No result claims are made in this section; it is a citation list only.

## Appendix A start (Proofs and Generalization Guarantees)
- A.1 Reading guide states the argument proceeds "from the evidence needed to identify a gain, through prediction error for one task, to the consequences for skill-use decisions," then averages over new tasks, with policy evaluation as a separate step asking "what recorded executions tell us about a chosen policy's value."
- Notation fixes the agent and supplied-skill condition and writes τ(t) for τ(t, s), with Equation (9) defining the noise factor vw(t) and error radius Bδ(t).
- Figure 5 dependency summary is reproduced in-chunk: A.2 starting point (unseen-task gain needs support–target relation), A.3 local prediction, A.4 decisions, A.5 new tasks, plus separate A.6 evaluation argument.
- A.2 Proposition 4 ("No free lunch for unseen-task gain") states that without a restriction relating τ(t⋆) to support-task gains, two data-generating processes can agree on all observed support executions yet satisfy τ⁺(t⋆) > 0 versus τ⁻(t⋆) ≤ 0, so no predictor can uniformly identify the target gain sign.

**Covers:** AI-use / ethics / reproducibility statements through references (pp. 10–12) and Appendix A.1–A.2 opening (Figure 5, Eq. 9, Proposition 4)
