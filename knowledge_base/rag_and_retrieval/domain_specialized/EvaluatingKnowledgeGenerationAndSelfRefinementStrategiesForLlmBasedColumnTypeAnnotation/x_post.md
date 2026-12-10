> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Evaluating Knowledge Generation and Self-Refinement Strategies for LLM-based Column Type Annotation — X post

## Post

Interesting read on labeling table columns from a data-lake search study, suggesting definitions beat examples.
Each from 3 examples, fixed from its errors.
My take: keep a glossary, not examples.
Refined best in 10/12, +3.9 F1.
Do you version yours?
https://arxiv.org/abs/2503.02718

## Long version

Interesting read on labeling table columns from a data-lake search study, suggesting definitions beat examples.
Each label gets a short definition built from 3 examples, then refined using validation mistakes per label.
My take: keep a versioned glossary, not a pile of examples. One offline fix beats a reviewer re-checking every answer.
Refined definitions best in 10 of 12 setups, +3.9 F1 on average. On SOTAB V2, a table-labeling benchmark, gpt-4o goes 80.9 to 85.4; fine-tuned gpt-4o plus refined reaches 91.8. Reviewer loops mostly fail. Refined prompts are cheaper for small jobs, while fine-tuned zero-shot at $0.002 a column wins past ~94k columns.
Caveat: all definitions were made by gpt-4o itself, so the lift may flatter gpt-4o.
Do you version your label glossaries?
https://arxiv.org/abs/2503.02718

## Reply

arXiv:2503.02718, 2025

## Media

Figure 5 - initial vs refined vs comparative definitions for the label "Review"

## Why this angle

Core idea: dataset-grounded label definitions beat raw few-shot examples; the post carries it with "suggesting definitions beat examples".
Chose the glossary take from critical_thinking.md (distill-then-freeze verdict: definitions first, examples second; offline fix beats reviewer loops) with the +3.9 F1 / best-in-10-of-12 evidence, since the SOTAB peak and cost breakeven could not fit the short post and are saved for the long version.
