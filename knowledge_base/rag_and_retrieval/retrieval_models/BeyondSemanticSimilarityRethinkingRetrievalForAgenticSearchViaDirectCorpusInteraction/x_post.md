> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Beyond Semantic Similarity: Rethinking Retrieval for Agentic Search via Direct Corpus Interaction — X post

## Post
Interesting read on agentic search from Li et al., researchers: grep raw files, no retriever.
Grep + reads, no index, check exact spans.
Take: resolution over recall, same Sonnet 4.6, 69% to 80% on BrowseComp-Plus, hard research QA.
Small only, try it?
https://arxiv.org/abs/2605.05242

## Long version
Interesting read on agentic search from Li et al., researchers across Texas A&M, Stanford and others: let the agent grep raw files, not call a retriever.
No index. The agent chains grep and reads, combines exact clues, and checks each hit in context.
Take: resolution beats recall.
Same Claude Sonnet 4.6, a frontier model, goes 69% to 80% on BrowseComp-Plus, hard research QA, while cost falls $1440 to $1016. Even read + grep alone beats the dense baseline 61% to 45%.
Caveat: breadth collapses. Growing 100K to 200K docs doubles tool calls per question, 38.5 to 86.9, and cuts accuracy 13.6 points. So I see hybrid as the end state: dense search for the first anchor, grep and read to verify after.
Would you run grep-first on your own docs?
https://arxiv.org/abs/2605.05242

## Reply
Li et al., arXiv May 2026.

## Media
none

## Why this angle
Core idea: agentic search should replace the top-k similarity retriever with direct grep/read access to raw files; carried by "grep raw files, no retriever" and "Take: resolution over recall".
Chose the matched-backbone BrowseComp-Plus gain (69% to 80%, $1440 to $1016) over the larger QA (+30.7) and ranking (+21.5) gaps because the critical thinking flags those as inflated by weaker baselines and small samples; kept the breadth-collapse caveat because it bounds the claim to small corpora and motivates the hybrid end state.
