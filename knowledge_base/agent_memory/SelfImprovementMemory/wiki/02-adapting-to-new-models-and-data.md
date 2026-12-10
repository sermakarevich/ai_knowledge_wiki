> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Adapting to New Models and Data

**In one sentence:** When a harness optimized in one setting is carried to a new policy model or a new task distribution, inherited edits can stop helping or actively hurt, so the optimizer must decide which mechanisms to retain, revise, replace, or remove — which motivates carrying the source improvement experience alongside the harness.

## Key points
- Harness optimization is usually conducted within a fixed setting, but must often continue after a benchmark or policy-model change while preserving a compatible executable interface.
- Model adaptation arises in two settings: multi-model serving (one shared harness supports different policy models) and model evolution (new versions replace earlier ones within a family).
- Modifications suited to one policy can interact differently with another even when the benchmark stays fixed: an Opus-evolved harness starts at 68.41 on Gemini, below the seed harness's 73.89 (Figure 4).
- With the policy fixed, a different task distribution can expose failures source optimization did not address — e.g. a completion gate checking whether commands ran successfully may need to check whether a feasible solution is also optimal.
- A useful source fix may need revision before it helps the target: the source-evolved FewShotAll harness starts at 72.92 on the target suite, below the seed's 75.72 (Figure 3).
- The evolved harness alone leaves key questions unanswered: why an edit was proposed, what it was expected to fix, and what happened when tested.
- Without that history, target optimization may repeat earlier attempts or change inherited components without knowing their purpose.

---

## Adapting to a new model

> "Adapting to a new model. Model adaptation arises in two settings: multi-model serving, where one shared harness supports different policy models, and model evolution, where new versions replace earlier ones within a model family."

- Both settings motivate reusing an evolved harness and its improvement experience instead of independently optimizing a harness for every model or release.
- Yet modifications suited to one policy can interact differently with another, even when the benchmark stays fixed (cited as Yang et al., 2026; Yu et al., 2026d in chunk).
- Workspace experiment number: Opus-evolved harness starts at 68.41 on Gemini, below the seed harness's 73.89 (Figure 4).
- Claim: the optimizer must determine which inherited mechanisms still help and which need revision.

## Adapting to new data

> "Adapting to new data. With the policy fixed, a different task distribution can expose failures that source optimization did not address."

- Example mechanism from chunk: "A completion gate that checks whether commands ran successfully, for example, may need to check whether a feasible solution is also optimal."
- Text-classification experiment number: the source-evolved FewShotAll harness starts at 72.92 on the target suite, below the seed's 75.72 (Figure 3).
- Claim: "A useful source fix may therefore need revision before it helps the target."

## Why the harness alone is not enough

> "In either transition, the evolved harness alone leaves important questions unanswered: why was an edit proposed, what was it expected to fix, and what happened when it was tested?"

- Source optimization produces this evidence (rationale, expected fix, test outcome), but it need not accompany the harness.
- Without this history, target optimization may repeat earlier attempts or change inherited components without knowing their purpose.
- Research question posed in chunk: "whether the experience gained during source optimization can help the harness adapt to new models or data."

**Covers:** chunk 02-formance-on-other-benchmarks-or-models — introduction challenges (adapting to a new model; adapting to new data), Figures 3–4 numbers
