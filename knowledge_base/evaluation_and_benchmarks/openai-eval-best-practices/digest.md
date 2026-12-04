> [[index|Wiki]] | [[summary|Summary]]
# Evaluation best practices | OpenAI API — Digest

## 1. [[wiki/01-search-the-api-docs|Search the API docs]]
**In one sentence:** This chunk contains only API-docs search and navigation boilerplate, with no evaluation best-practice content.
- The chunk header identifies the page as "Evaluation best practices | OpenAI API" but the body holds no eval guidance.
- The chunk states the complete documentation index is in llms.txt and Markdown versions come from appending .md to the page URL.
- The search box suggests the terms "responses create", "reasoning_effort", "realtime", and "prompt caching".
- The captured navigation lists Evaluation with exactly two entries: "Evaluation best practices" and "Promptfoo".
- The navigation also captures unrelated sections (Agents API/SDK, Realtime API, ChatKit, fine-tuning, safety, infrastructure, Codex, plugins, ads, workspace agents).
- No graders, datasets, thresholds, sample sizes, or eval procedures appear anywhere in this chunk.

## 2. [[wiki/02-community|Community]]
**In one sentence:** This chunk is mostly docs-site navigation boilerplate (Community/Blog/Topics/Programs/Spaces links) with embedded eval-guide content stating that evals are structured tests for nondeterministic AI systems, built via objective–dataset–metrics–run/compare–continuously-evaluate, and placed wherever nondeterminism enters the architecture.
- Generative AI is variable (same input can yield different output), so traditional software testing is insufficient and evals are the way to test AI systems despite variability.
- Evals are structured tests measuring model performance for accuracy, performance, and reliability, and are one of the only ways to improve LLM-app performance (through fine-tuning).
- Eval scores are often numerical between 0 and 1, but scores alone are not enough — combine metrics with human judgment and calibrate automated scoring with human feedback.
- The eval workflow has five components: define objective (success criteria), collect dataset (synthetic, domain-specific, purchased, human-curated, production, historical), define metrics, run and compare, and continuously evaluate (run on every change, monitor nondeterminism, grow the set).
- Transcript-summarization example targets: on a held-out set of 1000 reference transcripts → summaries, ROUGE-L of at least 0.40 and coherence of at least 80% using G-Eval.
- Docs Q&A example targets: context recall of at least 0.85, context precision over 0.7, and 70+% positively rated answers.
- Evaluations should favor discrimination-style tasks (pairwise comparisons, classification, scoring against criteria) over open-ended generation, because LLMs are better at discriminating between options.
- The Evals platform is being deprecated: existing content remains available during transition, becomes read-only for existing users on October 31, 2026, and shuts down November 30, 2026.

## 3. [[wiki/03-single-agent-architectures|Single-agent architectures]]
**In one sentence:** A single agent with instructions and developer-defined tools dynamically chooses which tool to call, which adds tool-selection nondeterminism that must be evaluated for instruction following, functional correctness, tool selection, and data precision.
- Unlike workflows, agents solve unstructured problems requiring flexible decision-making by dynamically selecting among tools, introducing a new opportunity for nondeterminism.
- Tools are developer-defined chunks of code the model can execute, from small helper functions to API calls, e.g. `check_order_status(order_id)` taking an order ID and calling an API.
- The customer-service example gives the single agent three tools — order lookup, password reset, and product FAQ — so when asked "What is my order status?" it can ask for the order ID, creating a more natural user experience.
- Instruction following is evaluated by whether the model acts per instructions, prioritizes the system prompt over conflicting user prompts, stays focused on triage, and attempts to extract an Order ID.
- Functional correctness is evaluated by whether outputs are accurate, relevant, and thorough, including whether intent determination matches the expected intent.
- Tool selection is evaluated by whether the agent picks the correct tool (e.g. the order lookup tool for an order-status question), and data precision by whether it passes correct arguments extracted from history (e.g. the user-provided order ID).
- As tools and tasks grow, a single agent may struggle to follow instructions or pick the correct tool; multi-agent architectures specialize agents with triage/handoff, but should be driven by evals since starting multi-agent adds unnecessary complexity that slows time to production.

## The argument in five moves
1. The fetch opens with docs-site search and navigation boilerplate carrying no eval substance beyond the page title.
2. Evals are introduced as structured tests for nondeterministic generative AI, scored numerically but requiring human judgment and calibration.
3. A repeatable eval workflow is defined — objective, dataset, metrics, run/compare, continuous evaluation — with concrete transcript-summarization and docs-Q&A targets.
4. Eval placement follows nondeterminism across architectures: single-turn interactions and multi-step workflows are evaluated per step for instruction following and functional correctness.
5. Single agents add tool-selection and data-precision nondeterminism, evaluated with tool-choice and argument-extraction checks.
6. Growth beyond a single agent — multi-agent handoffs, metric/human/LLM-judge evaluators, edge cases, and using mature evals to improve performance — is decided by evals rather than adopted up front.
