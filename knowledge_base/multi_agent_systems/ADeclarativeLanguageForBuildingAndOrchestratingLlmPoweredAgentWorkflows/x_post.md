> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# A Declarative Language for Building And Orchestrating LLM-Powered Agent Workflows — X post

## Post

Interesting read on agents from Ivan Daunis, PayPal engineer: agent logic as config, not code.
One file runs in Java, Python, Go, no redeploy.
Trial: version behaviors like configs. 78% to 89% success, one self-reported test.
Who edits guarded configs?
https://arxiv.org/abs/2512.19769

## Long version

Interesting read on agents from Ivan Daunis, PayPal engineer: agent logic as config, not code.
One file runs in Java, Python, Go, and changes ship without redeploying.
My take: trial it, version and roll back behaviors like configs.
Portable core yes, percentage deltas unproven.
Sharp split: tools for open choices, functions for side effects.
PayPal shop test on 1,000 sessions: 78% to 89% success, 9.2 to 6.4 steps, 850 to 220 lines, changes in 2.0 hours not 8.5, but one domain, one model, self-reported.
Who edits guarded configs?
https://arxiv.org/abs/2512.19769

## Reply

Ivan Daunis (PayPal), arXiv Dec 2025.

## Media

none

## Why this angle

Core idea: agent workflows should be data, not code — carried by the post's line "agent logic as config, not code".
Chose the version-and-roll-back take from the verdict ("trial", portable core over percentage deltas) with the 78% to 89% success delta as the single carrying number, caveat folded into the same line; left out the tools-vs-functions split and the line-count and latency numbers from the short post to stay in 280 characters, kept them in the long version.
