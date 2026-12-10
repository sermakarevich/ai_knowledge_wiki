> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Demystifying the Lifecycle of Failures in Platform-Orchestrated Agentic Workflows — X post
## Post
Interesting read on agent fails from Ma et al., CAS/SMU testers, suggesting fix the start not the symptom
307 fails on Dify and Coze, agent builders: 32% surface away from origin
Blind fixes break 13.9% of runs, 2.8% with cause known. Replay traces first?
https://arxiv.org/abs/2509.23735
## Long version
Interesting read on agent fails from Ma et al., CAS/SMU testers, suggesting fix the start not the symptom
307 fails on Dify and Coze, agent builders: 32% surface away from origin
Blind fixes break 13.9% of runs, 2.8% with cause known. Replay traces first?
Attribution needs replay: 46.3% to 65.8% with re-rollout checks. Diagnosis needs where plus what: 9.6% to 45.6% with location and taxonomy together.
Fixes jump 16.3% to 66.8% with both. So I keep full traces and configs, never patch the symptom node.
Scope is narrow: 10 Dify/Coze workflows with oracle help, so upper bound. Still worth trialing on one real pipeline. What would you gate first?
https://arxiv.org/abs/2509.23735
## Reply
Ma et al., CAS / SMU, 2026
## Media
Figure 1 Iceland-in-July travel-constraints example (aurora itinerary failure)
## Why this angle
Core idea: failures in low-code agent workflows start in one node but surface in another, so repair only works from the earliest decisive cause. Quote carrying it: "suggesting fix the start not the symptom".
Chose the 32% non-local plus 13.9% to 2.8% new-failure pair over attribution scores because it carries the actionable take: gate auto-fixes on location plus cause. Left the taxonomy and node-type splits for the long version.
