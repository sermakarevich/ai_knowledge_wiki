# Evaluation best practices | OpenAI API

**Article:** [Evaluation best practices | OpenAI API](https://platform.openai.com/docs/guides/evaluation-best-practices) — OpenAI, 2026

## Human Readable TL;DR

Artificial intelligence answers can change even when you ask the same question twice, so normal software tests do not work well for it. This guide shows how to write clear tests that check whether the system does what you want in real situations. It recommends testing early and often, saving real examples of problems, and having people check the automatic scores to keep them honest. As your system grows from simple answers to helpers that use tools and hand work to each other, you add new checks at each place where mistakes can happen.

## TL;DR

This guide defines evals as structured, task-specific tests for nondeterministic LLM applications and lays out an eval-driven development loop: define a success objective, collect a production-representative dataset, define metrics, run and compare iterations, and run continuous evaluation on every change. It maps where to evaluate across four architectures — single-turn interactions, workflows, single-agent, and multi-agent — with evaluation areas expanding from instruction following and functional correctness to tool selection, data precision, and agent handoff accuracy. It compares three evaluator families — metric-based, human, and LLM-as-a-judge with pairwise, single-answer, and reference-guided patterns — with practical guidance on calibration, bias control, and rubric design, plus systematic coverage of edge cases and a path from measurement to improvement via fine-tuning and the Evals API. The page also notes the Evals platform deprecation, with read-only access from October 31, 2026 and shutdown on November 30, 2026.

---

## Problem & Motivation

Generative AI is variable: the same input can produce different outputs, which makes traditional deterministic software testing insufficient for AI architectures. Teams need a repeatable way to know whether changes help or hurt accuracy, performance, and reliability, and to catch regressions as prompts, models, tools, and conversation history evolve. Without disciplined evals, teams fall back on generic academic scores, datasets that do not match production traffic, or informal impressions of quality, and they discover failures only after shipping. The guide therefore frames evaluation as a continuous practice that both measures current behavior and provides the data needed to improve the application through iteration and fine-tuning.

## Main Original Ideas

1. **Evals as structured tests for nondeterminism.** Evals are positioned not as industry benchmarks in isolation or as generic numeric scores alone, but as custom tests built for your own application that measure performance despite variability and become one of the only levers for improving LLM-app behavior.

2. **Five-part eval-driven workflow.** The core loop is to define an objective with concrete success criteria, collect a dataset from synthetic, domain-specific, purchased, human-curated, production, and historical sources, define metrics tied to the objective, run and compare implementations, and continuously evaluate on every change while monitoring for new nondeterminism and growing the set over time.

3. **Architecture-mapped evaluation points.** Complexity is mapped across single-turn interactions, workflows with multiple model steps, single agents that dynamically choose tools, and multi-agent triage and handoff systems, with the rule that evals belong wherever nondeterminism enters. Single-turn and workflow evals focus on instruction following and functional correctness evaluated both end-to-end and per step, while agents add tool selection, data precision for extracted arguments, and handoff accuracy for decision boundaries.

4. **Discrimination-first task design.** Because language models are stronger at choosing between options than at open-ended generation, the guide recommends reshaping eval tasks toward pairwise comparisons, classification, and scoring against specific criteria or reference answers, including reformatting questions into multiple-choice forms to enable automated grading without losing task integrity.

5. **Combined evaluator stack with human calibration.** Three complementary evaluator types are combined rather than used alone: fast quantitative metrics for filtering and regression testing, high-quality but slow and expensive human review with blinded ranking and calibrated scorecards, and scalable model graders that must be validated for agreement with human labels before optimizing for cost or latency, with explicit controls for position bias, verbosity bias, and rubric clarity.

## Key Findings

Scores in the zero-to-one range are useful benchmarks but are not sufficient on their own, and automated metrics must be combined with human judgment with ongoing agreement checks to ensure the right questions are being answered. Concrete target-setting is demonstrated through two worked examples: transcript summarization judged on a held-out set of one thousand reference pairs for ROUGE-L of at least 0.40 and coherence of at least eighty percent with G-Eval, and documentation question-answering judged for context recall of at least 0.85, context precision above 0.7, and more than seventy percent positively rated answers, both built from mixes of production feedback, expert-created references, and log history covering typical, edge, and adversarial cases.

For agents, evaluation must verify that the system prompt is prioritized over conflicting user prompts, that intent classification and final outputs remain accurate and thorough, that the correct tool is selected for the request, and that arguments such as order identifiers are correctly extracted from history. As tools and tasks grow, a single agent may fail to follow instructions or choose correctly, and multi-agent specialization with dedicated triage, order, account, and sales roles can help, but the guide finds that the move to multi-agent should be driven by eval evidence because premature distribution adds complexity that slows time to production. Reliable grading requires pairwise or pass-fail designs for stability, the most capable judge available at the start with later validation of cheaper alternatives, length controls, reasoning before scoring, detailed rubrics with scored examples, and consensus across reviewers, while edge coverage must include multilingual and non-text inputs, varied formats and modalities, multi-intent and typo-laden requests, short and very long contexts, ambiguous tool outputs, incorrect or repeated tool calls and circular handoffs, jailbreaks, formatting demands, and prompt conflicts.

## Suggestions & Future Directions

The guide offers a set of working principles to adopt: evaluate early and often with scoped tests at every stage, keep tests tied to real-world distributions and capabilities, log everything during development so logs can be mined for new eval cases, structure tasks to allow automated scoring, treat evaluation as an ongoing journey rather than a one-time gate, and use human feedback to calibrate automated scoring. It warns against overly generic metrics alone, biased datasets that misrepresent production, vibe-based assessment or postponing evals until after launch, and uncalibrated automation. Once evals consistently measure performance, the recommended direction is to shift from pure measurement to improvement using the eval data, including fine-tuning, and to draw on further resources such as the OpenAI Cookbook, guidance on evaluating model performance and summarization tasks, and documentation for graders and the Evals API, while planning migration off the deprecating Evals platform.

## Authors & Institutions

This is official OpenAI API documentation from OpenAI, presented as a practical guide for developers building on the OpenAI platform rather than as an authored research paper with individual named authors.
