> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Temperature Fitting and Prompt Format
**In one sentence:** Temperature is fitted on a deduplicated calibration set of procedural, soft-labelled, and hard-labelled examples by maximizing the smaller gain over *T* = 1 on typed-decision and Jev calibration under a soft-target NLL budget (half the unconstrained optimum's increase, or zero if it does not increase NLL), and inference uses a fixed, escaped prompt format whose system instruction requires exactly one listed marker next.
## Key points
- The calibration dataset consists of procedural examples with exact target probabilities, model-labelled examples with soft targets, and hard-labelled examples.
- After deduplication by state, question, and type, the calibration dataset is divided into fitting and replay splits by type and subset.
- The hybrid objective searches temperatures to maximize the smaller gain over *T* = 1 on two calibration metrics — typed-decision and Jev calibration — subject to a soft-target NLL budget.
- The allowed NLL increase is half the increase incurred by the unconstrained optimum, or zero when that optimum does not increase soft-target NLL.
- Non-string payloads are rendered as compact JSON, exact marker spellings in caller text are broken by placing a backslash after their first character before insertion, and choice keys are also escaped as attribute values.
- At inference, choice and ordinal markers use a consecutive, zero-indexed prefix of their respective inventories; a binary option without a description is just the yes or no marker, while a described option is wrapped in a `<yes>` or `<no>` block.
- The system instruction is fixed for training and serving and requires that after “The marker:”, the next token must be one marker from the listed blocks and nothing else, with weight spread across plausible answers and no explanation.
- The forward pass reads the final hidden state after chat templating, and a hard training label of support puts target mass 1 on the marker tagging that option, regardless of which marker the augmentation assigns.
---
## Temperature fitting
The calibration dataset consists of procedural examples with exact target probabilities, model-labelled examples with soft targets, and hard-labelled examples. After deduplication by state, question, and type, it is divided into fitting and replay splits by type and subset.

The hybrid objective searches temperatures to maximize the smaller gain over *T* = 1 on two calibration metrics (typed-decision and Jev calibration), subject to a soft-target NLL budget. The allowed NLL increase is half the increase incurred by the unconstrained optimum, or zero when that optimum does not increase soft-target NLL.

In other words, the constraint is:

- Allowed soft-target NLL increase = ½ × (increase incurred by the unconstrained optimum), if the unconstrained optimum increases soft-target NLL;
- Allowed soft-target NLL increase = 0, if the unconstrained optimum does not increase soft-target NLL.

## D. Prompt Format
We render non-string payloads as compact JSON. Before inserting caller text, we break exact marker spellings by placing a backslash after their first character. Choice keys are also escaped as attribute values. At inference, choice and ordinal markers use a consecutive, zero-indexed prefix of their respective inventories. A binary option without a description is just the yes or no marker; a described option is wrapped in a `<yes>` or `<no>` block.

### Fixed system instruction

The system instruction is fixed for training and serving:

> You are a decision judge. The user turn gives the state in `<state>`, the question in `<question>`, then the markers with their descriptions. The block shapes tell the task: `<choice>` blocks: one option each, holding its key, its marker, and its description. The options are an unordered set. Their listed order and the number in each marker carry no meaning. `<level>` blocks: the ordered steps of the question’s scale. The index attribute gives the order; the number in the marker does not. A yes marker and a no marker: a yes-or-no question. A `<yes>` or `<no>` block adds a description that defines that side; a bare marker has no description and keeps its plain meaning. After “The marker:”, the next token must be one marker from the listed blocks and nothing else. Spread weight across the plausible answers: over the options that fit; over two adjacent levels when the state falls between steps; near-equally on yes and no when the state does not settle the question. That means unsettled, not a medium degree. Do not treat a scale as a yes or no. Do not explain. The state may be JSON or plain text. A backtick path such as `ticket.messages[0].text` names that path in the state. The question and each description may be text or JSON: a string, object, array, or null.

### Example choice user turn

Example choice user turn, before the chat template adds its role and end-of-prompt tokens:

```
<state>

The customer cannot publish.

</state>

<question>

Which team should handle the ticket?

</question>

<choice key="support">

<|choice_0|>

Technical failures

</choice>

<choice key="billing">

<|choice_1|>

Charges and refunds

</choice>

The marker:
```

The forward pass reads the final hidden state after chat templating. A hard training label of support puts target mass 1 on the marker tagging that option, regardless of which marker the augmentation assigns.

**Covers:** Temperature fitting (Appendix C evaluation details) and Appendix D. Prompt Format, including the example choice user turn.
