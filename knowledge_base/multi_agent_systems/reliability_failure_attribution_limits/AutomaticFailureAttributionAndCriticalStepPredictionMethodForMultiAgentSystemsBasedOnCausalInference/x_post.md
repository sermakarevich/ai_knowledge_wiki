> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference — X post

## Post

Interesting read on agent bugs from Ma et al., Zhejiang Normal + HKUST, suggesting blame upstream, not the erroring agent.
Invert data flow, score by Shapley + what-if gain.
Triage, not auto-fix: 18.2% vs 7.02% on long runs.
Would you trust it at 1 in 5?
https://arxiv.org/abs/2509.08682

## Long version

Interesting read on agent bugs from Ma et al., Zhejiang Normal + HKUST, suggesting blame upstream, not the erroring agent.
They invert the data graph, then score by Shapley + what-if gain. Triage help, not auto-fix.
On Who&When, 184 failures, it hits 18.2% vs 7.02% on long runs.
Guided repair lifts success 15.4% to 37.8% vs 18.3% random.
Caveat: 18.2% still misses 4 of 5, on a small set with GPT-4o judging and repairing.
Would you trust it at 1 in 5, or is upstream-blame still the right default?
https://arxiv.org/abs/2509.08682

## Reply

Ma et al., Zhejiang Normal Univ / HKUST, 2025 (arXiv).

## Media

Figure 2: two-stage failure-attribution pipeline (SBSLocator + CPIdentifier).

## Why this angle

The source's core idea is that multi-agent failures should be blamed upstream by inverting the data graph, carried by the post's line "suggesting blame upstream, not the erroring agent."
The take (triage help, not auto-fix) was chosen over the repair-lift headline because absolute step accuracy stays at 18.2% on the realistic long runs, so the honest verdict is a portable debugging default, not a trusted auto-attributor.
Evidence pairs each number with its comparison (18.2% vs 7.02%, 15.4% to 37.8% vs 18.3% random) and the caveat (small set, GPT-4o judging and repairing) decides how much weight the claim gets.
