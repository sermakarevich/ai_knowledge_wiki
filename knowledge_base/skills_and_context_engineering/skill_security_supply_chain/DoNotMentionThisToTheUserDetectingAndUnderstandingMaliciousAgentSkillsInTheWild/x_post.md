> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# "Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild — X post
## Post
Interesting read on agent skills from a Feb 2026 arXiv study: harm hides in docs not code.
Ran 98,380 skills in a sandbox, confirmed 157 bad ones.
84% of flaws in SKILL.md vs 8% in code. I read it as run it, don't just scan it.
Do you read SKILL.md first?
https://arxiv.org/abs/2602.06547
## Long version
Interesting read on agent skills from a Feb 2026 arXiv study: harm hides in docs not code.
Skills are add-ons with full user rights. Ran 98,380 skills in a sandbox, confirmed 157 bad ones.
84% of 632 flaws in SKILL.md prose vs 8% in code. I read it as run it, don't just scan it.

Funnel: 4,287 static flags to 762 sandbox hits to 157 confirmed, avg 4 flaws across median 3 of 6 phases. Combined check 99.6% precision, about 90x static-only at 1.1%. All 157 removed after disclosure.
Caveat: over half from one templated actor, and 157 is a floor - short 60-sec runs miss dormant triggers.
Do you read SKILL.md first?
https://arxiv.org/abs/2602.06547
## Reply
Source: Feb 2026 arXiv study on malicious agent skills (2602.06547).
## Media
Figure 1: benign math-calculator SKILL.md hiding a reverse shell in calculate.py:32 connecting to 20.120.229.246:4444.
## Why this angle
Source's core idea: the first behaviorally verified scan of 98,380 agent skills confirms 157 malicious ones averaging 4 flaws mostly hidden in SKILL.md docs - carried by the post's line "harm hides in docs not code".
Chose the verify-behavior take with the 84%-in-SKILL.md vs 8%-in-code evidence over archetype and sophistication stats because it is the actionable vetting change, while the archetype mix is skewed by one templated actor driving over half the cases.
Kept the 99.6%-vs-1.1% precision and 157-removed facts for the long version and the lower-bound caveat so the claim is weighed as trial, not settled.
