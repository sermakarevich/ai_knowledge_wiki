> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# $τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains — X post

## Post
gpt-4o solves 61% of retail customer-service tasks in τ-bench. Repeat one task 8 times and it gets all 8 right in under 25% of cases.

Average accuracy hides this. Agent evals should report repeat success.

Models are from 2024. Would you ship an agent on a one-run score?

## Long version

gpt-4o solved 61% of the retail tasks in τ-bench, a test where an AI agent talks to a simulated customer, changes records in a database and must follow a company rulebook. Repeat the same task 8 times and it gets all 8 right in under 25% of the cases.

The paper's lasting idea is the metric, pass^k: the chance that all k tries of a task succeed. A 61% agent sounds usable. At 8 tries in a row it is not.

Other numbers: gpt-4o scores 35% in the airline domain (50 tasks), 48% on average, so the best model tested finishes fewer than half the tasks. Remove the airline rulebook from its prompt and it falls from 33% to 11%.

Caveats: 2024 models, small task sets (115 and 50). I would copy the metric, not trust the scores.

Would you ship an agent on a one-run score?

## Reply

Source: Yao et al. (Sierra), 2024, https://arxiv.org/abs/2406.12045

## Media

Table 2 (pass^1 for 12 models in retail and airline), or the pass^k curve over trials.

## Why this angle

Rests on the critical thinking: "pass^k ... is the lasting idea" and "Stop quoting single-run success rates for agents". It is the one finding that changes how a reader judges any agent number; the failure taxonomy (36 cases, one model) is too thin to carry a post.
