> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# A Reality Check on Context Utilisation for Retrieval-Augmented Generation — X post

## Post

Interesting read on RAG from Hagström team, Chalmers/Copenhagen researchers, saying lab tests overstate context use.
DRUID: 5,490 real claims, live search pages.
My take: real failure is thin evidence, half had no stance.
Should evals score abstaining?
https://arxiv.org/abs/2412.17031

## Long version

Interesting read on RAG from Hagström team, Chalmers/Copenhagen researchers, saying lab tests overstate context use.
My take: real failure is thin evidence. Half the 5,490 DRUID pages, real claims with live Google/Bing results, had no stance, while lab sets always include one.
On CounterFact and ConflictQA, made-up claim sets, models overused supporting text and pushed away refuting text. On DRUID that pushback mostly vanished.
So test RAG on patchy retrieved evidence, not clean lab cases. Small caveat: only two small base models, Pythia 6.9B and Llama 3.1 8B.
Do your evals grade abstaining when evidence runs out?
https://arxiv.org/abs/2412.17031

## Reply

Hagström et al., Chalmers / University of Copenhagen, 2025.

## Media

Figure 6: accumulated context usage split by sufficient vs insufficient evidence, values under the red line indicate context-repulsion.

## Why this angle

Core idea: synthetic context-use results do not transfer to real retrieved evidence; carried by "saying lab tests overstate context use". Chose the 50%-insufficient finding as evidence because it is the strongest descriptive result and reorders evals toward abstention, with repulsion-vanishing as support in the long version. Skipped model rankings and perplexity asides as confounded per critical thinking.
