> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Lost in Implicit Routing: How LLM Agents Fail to Load Relevant Skills at Scale — X post
## Post
Interesting read on skills from Liu et al, HKU/HUST, saying agents stop loading needed skills past ~100 skills.
SkillsBench, a skills test: recall 73.6% to 27.4%, half of runs load nothing.
Preselect 5 up front, stop showing the full list. Agree?
https://arxiv.org/abs/2610.18522v1
## Long version
Interesting read on skills from Liu et al, HKU/HUST, saying agents stop loading needed skills past ~100 skills.
SkillsBench, a test of agents using skill files: as distractors grow 0 to 1,000, recall falls 73.6% to 27.4% and zero-load rises 9.3% to 51.6%.
Recognition survives. Same models still pick the right skills at 73.9% with selection only.
My take: above ~100 skills, preselect 5 first and stop showing the full list. At 100 skills it lifts recall 53.3% to 73.0% and cuts agent input from ~1,952k to ~500k tokens; at 10k use hybrid retrieval-plus-LLM.
Numbers mix task slices, so read them as direction, not exact. Preselect up front. Agree?
https://arxiv.org/abs/2610.18522v1
## Reply
Liu, Chen and Zhang (HKU/HUST), 2026, SkillsBench routing study.
## Media
Figure 3, implicit-routing scaling by execution: Pass@3, loaded-skill recall and zero-load rate vs added distractors.
## Why this angle
The source's core idea is that agents stop loading needed skills once libraries pass ~100 skills, and the post carries it in "agents stop loading needed skills past ~100 skills".
The recall collapse (73.6% to 27.4%) was chosen over Pass@3 because task success hides the failure; the preselect-5 prescription was chosen because it is the cheap, actionable fix the evidence supports.
