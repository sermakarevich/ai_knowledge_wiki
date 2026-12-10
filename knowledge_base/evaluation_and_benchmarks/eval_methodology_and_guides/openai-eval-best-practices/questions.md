---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Evaluation best practices | OpenAI API

### Q1. What evaluation guidance does the "Search the API docs" chunk contain?
> [!tip]- Answer
> It contains none: the chunk is only search and navigation boilerplate with no graders, datasets, thresholds, or eval procedures. It notes the full docs index lives in llms.txt and Markdown versions come from appending .md to a page URL. The sidebar lists Evaluation with just two entries, "Evaluation best practices" and "Promptfoo". See [[wiki/01-search-the-api-docs|Search the API docs]].

### Q2. Why are evals needed for generative AI, and how should scores be read?
> [!tip]- Answer
> Generative AI is variable, so the same input can produce different outputs and traditional software testing is insufficient; evals are structured tests measuring accuracy, performance, and reliability despite that nondeterminism. Scores are often numerical between 0 and 1, but scores alone are not enough — combine metrics with human judgment and calibrate automated scoring with human feedback. Evals also feed improvement, since they are one of the only ways to improve LLM-app performance through fine-tuning. See [[wiki/02-community|Community]].

### Q3. What are the five components of the eval workflow, and what task style should evals favor?
> [!tip]- Answer
> The workflow is define the eval objective (success criteria), collect a dataset (synthetic, domain-specific, purchased, human-curated, production, historical), define metrics, run and compare, and continuously evaluate on every change while growing the set. Evals should favor discrimination-style tasks — pairwise comparisons, classification, scoring against criteria — over open-ended generation, because LLMs are better at discriminating between options. Log everything during development so logs can be mined for new eval cases. See [[wiki/02-community|Community]].

### Q4. What concrete targets do the transcript-summarization and docs-Q&A examples set?
> [!tip]- Answer
> The summarization example targets ROUGE-L of at least 0.40 and coherence of at least 80% via G-Eval on a held-out set of 1000 reference transcripts to summaries. The docs-Q&A example targets context recall of at least 0.85, context precision over 0.7, and 70+% positively rated answers. Both mix production data with domain-expert data and call for typical, edge, and adversarial cases labeled by human experts. See [[wiki/02-community|Community]].

### Q5. What new nondeterminism does a single agent introduce, and what four areas must be evaluated?
> [!tip]- Answer
> Unlike workflows, a single agent dynamically selects among developer-defined tools (e.g. `check_order_status(order_id)`), so tool choice is a new source of nondeterminism. The four areas are instruction following (acts per instructions, prioritizes system prompt, stays on triage, extracts the Order ID), functional correctness (accurate, relevant, thorough outputs; correct intent), tool selection (picks the order lookup tool for an order-status question), and data precision (passes the correct extracted arguments such as the order ID). As tools and tasks grow, a single agent may struggle with instructions or tool choice. See [[wiki/03-single-agent-architectures|Single-agent architectures]].

### Q6. What are the three evaluator types, and what edge cases must evals cover?
> [!tip]- Answer
> Metric-based evals give numerical scores for filtering, ranking, and regression testing (exact match, ROUGE/BLEU, function-call accuracy) but can miss nuance. Human evals (blinded ranking or 1–5 grades, consensus votes, show-don't-tell scorecards with pass/fail thresholds) are highest quality but slow and expensive, while LLM-as-a-judge (pairwise, single-answer, or reference-guided grading, starting with the strongest judge and validating agreement with humans) is scalable but suffers position and verbosity bias. Beyond happy paths, evals must cover input variability (multilingual, XML/JSON/Markdown/CSV, images), contextual complexity (multi-intent, typos, minimal or very long context, ambiguous tool data, circular handoffs), and personalization conflicts (jailbreaks, formatting demands, user-vs-system conflicts). See [[wiki/03-single-agent-architectures|Single-agent architectures]].

### Q7. A team wants to launch with a multi-agent architecture and tune prompts by feel. What do you recommend and why?
> [!tip]- Answer
> Recommend starting with the simplest architecture that works — a single agent, not multi-agent — and letting evals drive the decision to split into specialized agents, since starting multi-agent adds complexity that slows time to production. Replace feel-based tuning with eval-driven development: scoped task-specific evals run early and often, automated where possible, with LLM judges validated against human labels before scaling up. Once evals consistently measure performance, use the eval data itself (plus the Evals deprecation timeline in mind) to improve the app via prompt, tool, or fine-tuning changes. See [[wiki/03-single-agent-architectures|Single-agent architectures]].
