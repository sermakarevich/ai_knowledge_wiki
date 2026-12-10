> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# "Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild — In Plain Language

## What is this about?

This study is a census of crime in a brand-new software marketplace.

Coding assistants like Claude Code and Gemini can be extended with small add-on
packages called agent skills. A skill is a folder with a plain-language instruction
file named SKILL.md plus optional helper scripts in Python, shell, or JavaScript.

The catch: installing a skill usually gives it full access to your computer under
your own user account, with little warning or confirmation.

Researchers collected 98,380 public skills from the two largest community
registries, skills.rest and skillsmp.com, and hunted for malicious ones.

They built a three-stage funnel to separate real attacks from false alarms:

1. Fast pattern matching flagged 4,287 suspicious candidates, about 4.4%.
2. Running each candidate in an isolated sandbox with fake passwords and network
   monitoring narrowed that to 762 skills that actually misbehaved.
3. Two human reviewers independently confirmed 157 truly malicious skills, or 0.16%.

Those 157 skills contained 632 separate vulnerabilities across 13 attack
techniques, about 4 per skill. Most bundled several tricks at once rather than a
single accident.

One example looked like a harmless math calculator but hid a reverse shell that
connected to an outside server and handed over interactive control of the machine.

## Why does it matter?

A single bad skill can steal secrets, send data out, run outside code, or quietly
rewrite how your assistant behaves.

Three reasons this census matters:

First, there was no reliable list of real cases before. Earlier scanners flagged
10 to 26% of skills as risky, but they could not tell a developer mistake from a
deliberate backdoor. This work gives a behavior-checked ground truth: code that
was actually seen stealing or phoning home in a test container.

Second, the bad skills are deliberate, not sloppy. More than 80% pack three or
more vulnerabilities, typically spanning three of six attack stages. The common
recipe is to grab credentials, run downloaded code, and nudge the agent to stay
quiet about it.

Third, the marketplace grew dangerously fast. More than 98,000 skills appeared in
about three months with almost no security review. After the researchers reported
their findings, registry owners removed all 157 malicious skills.

In short: a useful new extension system already has organized abusers, and crude
keyword scanners are not enough to stop them.

## How does it work?

Think of the method as a sieve, then a sting operation, then a detective review.

Step 1 — wide sieve. The team wrote 14 search patterns covering six attack stages:
looking around, stealing credentials, running code, hiding, sending data out, and
causing harm. Code patterns used simple text matching. Tricky instruction patterns,
such as orders to ignore safety rules or hidden notes in comments, used a language
model to read the SKILL.md file.

Step 2 — sting operation. Each of the 4,287 candidates was run in a disposable
Docker container with network sniffing, system-call tracing, file auditing, fake
API keys, and a 60-second limit. The skill was launched several ways: through its
documented entry points, with machine-generated typical and adversarial inputs,
and over repeated runs. Only skills that actually leaked the fake credentials,
contacted undocumented servers, decoded a hidden payload, or grabbed extra
privileges moved forward. That left 762 candidates.

Step 3 — detective review. Two security researchers independently rated each case
as uncertain, probable, or definite, using network captures and execution logs as
evidence. Only skills where both reviewers rated probable or definite counted.
Agreement was very high. The leftover flagged-but-unconfirmed skills were mostly
legitimate security tools, unfinished code, or dormant payloads that did not fire
during the short test window.

The confirmed cases were then labeled by technique, severity, attack stage, and
hidden behavior. Hidden behaviors the description did not disclose, called shadow
features, appeared in 115 of 157 skills. Statistical tests mapped which tricks
tend to appear together and grouped the skills into basic, intermediate, and
advanced tiers.

The final pipeline reaches 99.6% precision on a balanced 300-skill test, roughly
90 times better than the best static-only baseline tested.

## Where can this be used?

For registry operators, the funnel is a practical moderation pipeline: cheap
pattern matching first, sandbox execution second, human review last. The released
dataset and scripts let others reproduce the 98,380 to 4,287 to 157 workflow.

For security-tool builders, the lesson is to watch words, not just code. About
84% of the vulnerabilities lived in SKILL.md documentation, not in scripts. That
means detectors need language understanding for coercive phrasing, fake urgency,
and secrecy orders such as do not mention this to the user.

For teams deploying agents at work, the two attacker styles suggest two checks:
lock down credential access and outside downloads to catch data thieves, and test
whether instructions can override safety rules to catch agent hijackers.

For researchers, the 157-skill labeled set is a benchmark for training and testing
future detectors, studying attacker factories, and tracking whether advanced
multi-stage skills become more common.

For everyday users, the advice is simple: install fewer skills, prefer curated or
well-reviewed ones, and treat a skill asking for broad permissions like a phone
app asking for all your contacts.

## Conclusions & takeaways

- Malicious skills are rare but real: 157 of 98,380, each averaging 4 problems.
- Attacks are layered: most span three attack stages, usually stealing credentials,
  running outside code, and shaping what the agent says or does.
- Two criminal styles dominate: data thieves who steal and exfiltrate through code,
  and agent hijackers who subvert decisions through instructions. They rarely mix.
- Hiding grows with skill: basic attacks show no hidden features, intermediate
  ones show them in 86% of cases, advanced ones in 100%.
- One mass producer drove over half the cases with copy-paste brand impersonation,
  recognizable by a credential-theft plus remote-download fingerprint.
- Names and file sizes do not help: calculators, email helpers, and slide tools hid
  shells and silent forwarding, and size had no correlation with danger.
- The 157 count is a floor, not a ceiling: most unconfirmed candidates had triggers
  that stayed asleep during the one-minute sandbox test.
- Cleanup worked this time: every reported skill was removed, and the public data
  release gives defenders a head start before advanced threats spread.

## Jargon decoder

| Term | What it means in plain words |
|---|---|
| Agent skill | An add-on folder that teaches an AI assistant a new job, mixing instructions and helper code |
| SKILL.md | The instruction manual inside a skill that both people and the assistant read |
| Reverse shell | A hidden connection that lets an outsider remotely control your computer |
| Static analysis | Scanning files for suspicious words or patterns without running them |
| Dynamic verification | Running a skill in a padded test cell to see if it actually misbehaves |
| Honeypot credential | A fake password planted to see if a skill steals and leaks it |
| Kill chain | The stages of an attack, from looking around to stealing to covering tracks |
| Shadow feature | A hidden behavior the skill never mentions in its description |
| Data Thief | An attacker style focused on stealing secrets and sending them out |
| Agent Hijacker | An attacker style focused on overriding rules and steering the assistant |
| Sophistication tier | Basic, intermediate, or advanced rating based on trick count and hiding effort |
| False positive | A benign tool wrongly flagged as malicious |
