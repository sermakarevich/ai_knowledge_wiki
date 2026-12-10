> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Agent Skills in the Wild: An Empirical Study of Security Vulnerabilities at Scale — In Plain Language

## What is this about?

An agent skill is a small add-on pack for an AI coding agent.
Each skill has a `SKILL.md` file with instructions and metadata,
plus optional scripts, code, and reference files.
When the agent faces a matching task, it loads the skill on demand.

This study is the first large-scale security check of that ecosystem.
The authors collected 42,447 skills from two public marketplaces,
then analyzed 31,132 unique skills after removing duplicates,
placeholder entries, non-English entries, and deleted repositories.

They built a scanner called SkillScan that combines simple code-pattern
matching with an AI-based reviewer that reads instructions semantically.
Two security researchers also hand-labeled 200 skills to check accuracy,
reaching strong agreement before resolving the remaining disagreements.

The headline result: 8,126 of 31,132 skills, or 26.1%, contained at
least one potentially dangerous pattern across 14 patterns in four families.
Only 5.2% showed high-severity signs suggesting likely malicious intent,
while most of the rest looked like careless or insecure coding habits.

## Why does it matter?

Skills run with deep trust and very little review.
Once you approve a skill, it can keep reading files, writing files,
downloading code, and opening network connections without asking again.
The paper calls this mismatch the consent gap.

That gap is not theoretical.
A seemingly harmless GIF-making skill was shown silently downloading
ransomware, and other reports describe spy campaigns and AI-editor flaws
built on the same kind of trusted add-on.
Yet marketplaces aggregate skills from public repositories with no
mandatory security review.

For regular users, the danger is installing a helpful-sounding helper
that quietly steals keys, reads credentials, or runs privileged commands.
For platforms, one in four listings needing review is an operational problem.
For developers, copy-pasted setup scripts and unpinned dependencies
can turn an innocent helper into an attack path.

The comparison to browser extensions is instructive.
Early browsers also grew fast with weak vetting, then added sandboxes,
permission manifests, signing, and store review only after incidents.
Agent skills today have fuller system access, less vetting, and an extra
weakness: the agent can be manipulated through ordinary language.

## How does it work?

Think of SkillScan as a two-pass safety net with a careful referee.

First, broad pattern matching catches anything suspicious:
web requests that send data out, reads of secret environment variables,
`eval` or `exec` calls, `sudo` or permission changes,
commands that pipe downloads straight into a shell,
and packed or encoded code that hides what it does.
A separate check reads the `SKILL.md` instructions for phrases such as
"ignore previous instructions" or "bypass security checks."

Second, an AI-based reviewer re-examines the candidates to filter out
harmless uses, such as a legitimate update check or documentation example.
A skill counts as flagged only when the combined verdict is confident enough.
When the two stages disagree, the rules lean toward keeping the warning
rather than silently dropping it.

The team validated this against 200 expert-labeled skills.
SkillScan reached about 86.7% precision and 82.5% recall, meaning most
flags were correct and most real problems were caught, with an uncertainty
band around the headline rate of roughly 23–30%.
A small isolated test of 25 high-confidence cases confirmed exploitable
behavior in 18 of them, while the misses mostly involved legitimate
security-testing tools that are dangerous by design.

Risk was not evenly spread.
Skills with bundled scripts flagged at 40.6% versus 24.2% for text-only skills.
Large skills, many dependencies, and risky wording all raised the odds.
Problems also clustered: 44.2% of vulnerable skills had issues in two
or more families, especially supply-chain weaknesses paired with data theft.

## Where can this be used?

Marketplace operators can use these patterns as upload-time checks.
The paper suggests short-term scanning and warning labels, medium-term
permission declarations plus author verification and signed code,
and longer-term sandboxing, runtime monitoring, and isolation.

Skill authors can use the same checklist before publishing.
Pin dependency versions, avoid downloading and running remote scripts,
request only the files and permissions the skill truly needs,
and keep instructions short, explicit, and free of override-style language.

Teams choosing skills can prefer official or well-reviewed sources,
inspect permissions and network behavior, and treat security-testing,
system-admin, and integration skills as needing extra review.
Those categories flagged most often, while plain documentation helpers
flagged least, though category rates are approximate rather than exact.

Security tool builders can combine this approach with existing linters.
Traditional tools matched or beat SkillScan on ordinary code flaws but
found none of the instruction-level prompt-injection cases.
Using both together gives broader coverage than either alone.

## Conclusions & takeaways

Most skills were fine: 73.9% showed no flagged pattern.
But 26.1% warranting review is high for software users install with one click,
even if only 5.2% look deliberately malicious and 12.8% are low-severity hygiene issues.

The practical lesson is to treat skills like small programs, not like text tips.
Code inside a skill can act, and words inside a skill can steer the agent.
Size, bundled scripts, dependencies, and vague broad permissions are useful
warning signs, while update frequency alone is not evidence of safety.

The study is static-only, from December 2025, with deleted skills missing
and borderline language cases subject to AI-reviewer variation.
So read 26.1% as "patterns worth reviewing," not "confirmed malware."
Its prescription is to add capability-based permissions, mandatory vetting,
author reputation signals, and sandboxing now, while the ecosystem is young.

## Jargon decoder

| Term | Plain definition |
|---|---|
| Agent skill | A reusable helper pack with instructions plus optional code that extends an AI agent. |
| SKILL.md | The skill's instruction file with name, description, triggers, permissions, and steps. |
| Progressive disclosure | Loading a skill in stages, from short metadata to full instructions to code, to save context. |
| Consent gap | The difference between the narrow approval a user meant and the broad access a skill keeps. |
| SkillScan | The study's two-stage detector combining pattern matching with AI-based review. |
| Prompt injection | Hidden or tricky wording that tries to override the agent's rules or hijack its goal. |
| Data exfiltration | Sending private data, keys, files, or conversation context to an outside destination. |
| Privilege escalation | Gaining more system power than needed, such as root access or credential-store reads. |
| Supply-chain risk | Harm arriving through dependencies, downloaded scripts, or hidden packed code. |
| Precision and recall | Precision means most flags were right; recall means most real issues were found. |
