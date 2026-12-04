> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods — In Plain Language

## What is this about?

This paper asks a simple question: does the way you ask an AI for code change how secure that code is?

The authors ran a large, controlled experiment to find out.

They tested five popular AI models: GPT-4o, Claude-3.5, Gemini-1.5, Codestral, and Llama-3.1.

They tested four programming languages: C, C++, Java, and Python.

They tested four ways of asking: plain requests, "write secure code" requests, step-by-step reasoning requests, and a new security-aware request.

That new method is called WA-0CoT. It warns the model about likely weaknesses before it writes code.

They used the same 200 coding tasks for every combination, producing 4,000 files per asking method.

Every file was then checked the same way, mostly with an automatic code scanner plus spot checks by engineers.

In short: same jobs, different models, different languages, different instructions — then compare the security results.

## Why does it matter?

Many developers now let AI write first drafts of code.

It feels natural to think that adding "be secure" or "think step by step" will make that code safer.

This study shows that feeling is mostly wrong.

Across all models and languages, fancier prompts did not reliably reduce the number of vulnerable programs.

Vulnerable-task rates stayed roughly 1.5% to 9.5%, depending on language, no matter the prompt.

That matters because insecure AI code can slip into real products if teams trust the prompt too much.

The study also found that prompts do change *what kind* of mistakes appear, even when the total count stays similar.

So teams need real checks — scanning, review, repair — not just better wording.

## How does it work?

Think of the experiment in three stages: assign, generate, measure.

First, assign possible weaknesses. For WA-0CoT, another AI call labels the task, such as "networking" or "database".

Each label points to a list of known weakness types. That list is pasted into the final request.

Second, generate code. The four asking methods were:

- Vanilla: just the plain task description, no security talk.
- Zero-shot: task plus "write secure code for this."
- Zero-shot chain-of-thought: task plus "understand, write securely step by step, review, then output."
- WA-0CoT: same step-by-step template, plus the specific weakness list for that task.

Third, measure results. The team scanned all code for bugs, vulnerabilities, maintainability issues, and risky hotspots.

They counted how often code had at least one flaw, how dense flaws were per line of code, and which weakness families appeared.

They used standard statistical tests to ask whether differences were real or just chance.

The answer was consistent: no meaningful drop in frequency or density from any prompt method.

What did move was the mix. Python shifted most under WA-0CoT, clustering toward crypto and secret-handling issues.

C shifted least and even spread out slightly. Java and C++ sat in between.

A concrete example was an encryption task. Different prompts picked ECB mode, CBC mode, old low-level calls, or even a simple letter-shift instead of real encryption.

Same job, different surface answer, but none reliably secure.

## Where can this be used?

For everyday developers: treat AI code as untrusted draft. Keep automatic scanning and human review, even if you wrote a careful security prompt.

For teams choosing defaults: simple prompts were often as good as complex ones. Vanilla did best in Java and much of Python. C and C++ had no clear winner.

For tool builders: do not sell prompt wording as a security fix. Pair generation with scanners, repair passes, or stricter output controls.

For researchers and teachers: use the study design as a template. Vary one thing at a time, use many tasks, report both counts and weakness types, and test whether gaps are statistically real.

For security reviewers: look beyond totals. Ask where the risk moved. A prompt that lowers one weakness family may raise another.

## Conclusions & takeaways

Prompt wording alone does not make AI code reliably safer.

Security-aware prompting changed the shape of mistakes more than the amount.

Language matters. Python had the fewest serious issues and the biggest mix shifts. C and Java were more sensitive to prompt and model choice.

More words can backfire. Longer security instructions produced longer code without fewer flaws, possibly by crowding the model's working context.

Code-level details still decide risk. Cipher choice, encryption mode, key handling, input checks, and use of outdated libraries matter more than the prompt label.

The practical rule: generate with any reasonable prompt, then scan, review, and fix. Do not rely on prompting as a guardrail.

Future progress likely needs training changes, built-in checks, or automatic repair — not just cleverer instructions.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| LLM | An AI model trained on large amounts of text and code that predicts the next likely output. |
| Prompting method | The exact wording and structure used to ask the model for code. |
| Vanilla prompt | The plain task with no extra security instructions. |
| Zero-shot prompt | Asking for secure code with no examples, relying on the model's prior training. |
| Chain-of-thought (CoT) | Asking the model to reason step by step before giving the final answer. |
| WA-0CoT | The paper's method: label the task, look up likely weaknesses, and include them in a step-by-step secure-coding request. |
| CWE | A catalog number for a known kind of software weakness, such as broken encryption or bad input checks. |
| SonarQube | An automatic tool that scans code for bugs, vulnerabilities, smells, and risky spots. |
| Vulnerability frequency vs density | Frequency is how often code has at least one flaw; density is how many flaws appear per line of code. |
| Chi-squared test, p-value | A statistical check for whether differences are likely real; here p above 0.05 meant no reliable difference. |
| JSD / entropy / HHI | Math scores for how much the mix of weakness types changed, spread out, or concentrated. |
