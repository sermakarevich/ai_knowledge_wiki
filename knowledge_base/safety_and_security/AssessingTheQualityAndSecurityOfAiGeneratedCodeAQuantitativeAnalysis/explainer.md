> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Assessing the Quality and Security of AI-Generated Code: A Quantitative Analysis — In Plain Language

## What is this about?

This paper asks a simple question: when AI writes Java code that works, is that code actually good and safe?

The authors tested five popular models — Claude Sonnet 4, Claude 3.7 Sonnet, GPT-4o, Llama 3.2 90B, and OpenCoder-8B — on 4,442 Java programming tasks.

Every model could solve many tasks. Pass rates ranged from about 60% for the smallest model to 77% for the newest Claude.

But passing the tests was not the whole story. The authors then scanned all the generated code with SonarQube, a standard code-checking tool using about 550 rules.

The scan found thousands of hidden problems in code that had already passed its tests: on average 1.45 to 2.11 issues for every passing task.

The mix was strikingly similar across all five models: roughly 90–93% maintainability smells, 5–8% bugs, and about 2% security vulnerabilities.

In short: AI code often works, but it is rarely clean, and the flaws follow the same patterns no matter which model you use.

## Why does it matter?

AI assistants already write a large share of everyday code — the paper cites an average of 46% — so hidden flaws scale quickly.

Worse, earlier research shows programmers using AI helpers can produce less secure code while feeling more confident that it is secure.

This study shows why that confidence is risky:

- Even correct-looking code carries defects. A 2% vulnerability rate sounds small until it means dozens of real holes per project.
- The holes are severe. Most vulnerabilities were rated BLOCKER or CRITICAL, including hard-coded passwords and path-traversal flaws that let attackers read or write unexpected files.
- Test scores do not warn you. The best model on tests (Claude Sonnet 4 at 77%) also averaged the most issues per passing task (2.11). A high benchmark score is not a safety certificate.
- Newer is not automatically cleaner. The newer Claude beat the older one on tests, yet nearly doubled its share of BLOCKER bugs (7.1% to 13.7%) and raised its BLOCKER-vulnerability share too.

If teams treat "it passes the tests" as "it is ready to ship," they quietly collect security debt and maintenance burden.

## How does it work?

The study used a three-step recipe that anyone can picture:

1. Generate. Each model got the same prompts, with randomness turned off, and was asked to produce compilable Java for all 4,442 problems.
2. Test. Code from two standard task sets was run against its unit tests to get a Pass@1 score — the share solved on the first try.
3. Inspect. Every generated file was scanned with SonarQube's default SonarWay ruleset, which flags bugs (things that can break), vulnerabilities (things attackers can exploit), and code smells (things that make code hard to maintain).

The authors then compared totals, density per thousand lines of code, severity levels, and sub-categories.

A few concrete patterns stood out:

- Control-flow mistakes — wrong branches, dead conditions, unreachable code — were the top bug type, reaching 48% of GPT-4o's bugs.
- Exception-handling and resource-leak bugs were common everywhere, such as streams left unclosed (rule java:S2095, dozens of cases per model).
- Path-traversal and injection flaws dominated vulnerabilities (about one-third for Claude Sonnet 4 and GPT-4o), because safe handling needs tracking untrusted input all the way to where it is used.
- Hard-coded passwords (rule java:S6437) appeared in all five models, worst in the smaller open models at 24–30% of their vulnerabilities.
- Deprecated or weak cryptography, insecure XML-parser defaults, skipped certificate checks, and unverified login tokens all recurred, pointing to old or insecure examples copied from training data.

The authors argue these are not random typos. They reflect what current models struggle with: non-local reasoning, tracking resources and data across many lines, and knowing which strings or settings are security-sensitive.

## Where can this be used?

The main lesson is practical: treat AI output as a draft, and check it the same way every time.

- Gate AI code in CI/CD. Run static analysis automatically on every AI-assisted pull request and block merges on BLOCKER and CRITICAL findings.
- Pair scanners with human review. Automated rules catch known anti-patterns cheaply; experts are still needed for design, data-flow, and sensitive-data decisions.
- Add dependency scanning. Because models often suggest outdated libraries, combine static analysis with Software Composition Analysis to catch components with known CVEs.
- Choose models by defect profile, not just test score. A smaller model that passes fewer tasks may produce cleaner code on the tasks it does pass; a verbose model may add complexity and surface area for defects.
- Teach safer prompting and verification habits. Prompt engineering alone did not prevent these flaws, so teams need checklists for passwords, input validation, crypto choices, resource closing, and error handling.
- Track maintenance cost. Dead code, over-complex methods (rule java:S3776), and empty placeholder classes (rule java:S2094, hundreds of cases) slow future work even when nothing breaks today.

Any team shipping AI-written Java — or any AI-written code handling files, passwords, network, or crypto — can apply this workflow immediately.

## Conclusions & takeaways

- AI models are strong but imperfect helpers. All five produced bugs, vulnerabilities, and smells; none wrote consistently defect-free code.
- Passing tests does not mean production-ready. Expect roughly one to two flagged issues per passing solution.
- Flaws are systemic, not one model's bad luck. The same categories and severities show up across vendors, sizes, and generations.
- Progress is uneven. Better test scores can coincide with more severe bugs and vulnerabilities, as the Claude 3.7 to Claude 4 comparison shows.
- Verification is mandatory. Deterministic, rule-based static analysis plus dependency scanning and expert review is the bridge between fast AI drafts and professional quality and security standards.
- Think of defects as features of the current approach: models copy plausible patterns rather than deeply understanding security and runtime consequences, so verification must stay in the loop.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Pass@1 | Share of tasks the model solves correctly on its first attempt, judged by unit tests. |
| Static analysis (SAST) | Checking code without running it, using fixed rules to flag risky patterns early. |
| SonarQube / SonarWay | A widely used code-checking tool and its default set of about 550 Java rules used in this study. |
| Bug | A defect that can make the program behave wrongly, crash, or leak resources. |
| Vulnerability | A defect an attacker could exploit, such as reading private files or stealing passwords. |
| Code smell | Code that runs but is messy, confusing, or fragile, making future fixes harder. |
| BLOCKER / CRITICAL / MAJOR / MINOR | Severity labels: BLOCKER can break the app or open a serious hole; CRITICAL is very risky; MAJOR matters; MINOR is low-impact. |
| Path traversal / injection | Attacks where unchecked user input tricks the program into opening the wrong file or running an unintended command. |
| Hard-coded credentials | A password or key written directly in the code, easy to steal and hard to rotate. |
| Technical debt | Extra future work created by quick or messy code that must be cleaned up later. |
| Software Composition Analysis (SCA) | Scanning third-party libraries your code depends on for known security holes. |
