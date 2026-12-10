[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Discussion: main advance, limitations, and future work
**In one sentence:** iWSP's advance is building models that are simultaneously predictive and interpretable by having an agent hand-write and revise weights from measured performance, but current agents only recombine known shallow motifs, searches are slow and observational, and future work points to explaining black boxes, expert-in-the-loop adaptation, and dataset auditing.
## Key points
- The core advance is replacing train-then-explain with an agent that writes a model by hand and revises it based on measured performance.
- Applied across domains, iWSP produces readable transformers for algorithmic tasks and fairly accurate encoding models of brain responses to different modalities.
- iWSP materializes explicit hypotheses as readable, testable, revisable model weights, aligning scientific explanation with data-driven predictive power.
- In neuroscience it enables a grounded, prior-based search for stimulus features driving brain activity, versus manual multi-experiment search or opaque large data-driven searches.
- An ancillary benefit is exposing dataset confounds for future discovery, e.g. the start/end-of-scan signal in the language dataset (Sec. 4.2), likened to the pneumonia-risk GAM where asthma predicted lower mortality due to more aggressive care (ref. 121).
- Limitation: agents do not invent new computational principles; they combine known motifs (textbook algorithms in Sec. 3; Gabor filters, divisive normalization, modulation filters in Secs. 4.1 and 4.3).
- Limitation: models use shallow motifs (parallel banks of one- or two-stage computations into a linear readout; few rule-based transformer stages), so iWSP matches pretrained nets in early visual cortex but trails in ventral visual cortex, harder language tasks, and speech ECoG; programming deep hierarchies without backprop remains open.
- Limitations at method level: reliance on faithful agent explanations of weight edits (supported by audits and text-bottleneck rebuilds in Secs. 3, 4.1–4.3 but needing continued vetting), slow costly search (hundreds of candidates, large token budget), and observational neuroscience (few subjects, within-population generalization, no causal interventions — e.g. area attributions from one 865-line visual-cortex model).
---
## Main advance
**Covers:** Section 6, opening paragraphs (p. 12)

> "The main advance in this work is a method to build models that are both predictive and interpretable: instead of training a model and explaining it afterward, an agent writes it by hand and revises it based on its measured performance."

- iWSP applied across domains yields readable transformers for algorithmic tasks and fairly accurate brain-response encoding models across modalities.
- Broader claim: iWSP materializes explicit hypotheses as model weights that can be read, tested, and revised.
- Neuroscience framing: field seeks stimulus features selectively driving brain activity; traditionally manual search across experiments (refs. 118, 119), while data-driven methods (refs. 13–15, 17, 120) explore larger model spaces but sometimes fail to yield human-understandable findings; iWSP offers grounded prior-based search.
- Ancillary benefit: making datasets usable for future discovery by surfacing confounds — signal at start and end of each scan in language dataset (Sec. 4.2); analogy to past study (ref. 121) where a GAM predicting pneumonia risk found asthma lowered predicted death risk because asthmatics got more aggressive care; interpretability matters more as data-driven methods grow stronger, for confounds and reward hacking (refs. 3, 122, 123).

## Limitations
**Covers:** Section 6, "Limitations" paragraph (p. 12)

- Agents do not invent genuinely new computational principles; they explore and combine known motifs from prior knowledge (textbook algorithms on synthetic tasks, Sec. 3; Gabor filters, divisive normalization, modulation filters on brain data, Secs. 4.1 and 4.3); creatively distinct unfamiliar hypotheses remain beyond current models.
- Discovered models rely on shallow motifs: brain encoding searches assemble parallel banks of one- or two-stage computations into a linear readout; NLP transformers stack only a few rule-based stages.
- Programming deep hierarchical representations without backpropagation remains open; this likely explains matching pretrained networks in early visual cortex while trailing deeper models in ventral visual cortex, harder language tasks, and speech ECoG.
- Method relies on agent written explanations staying faithful to weight edits; audits and text-bottleneck rebuilds (Secs. 3, 4.1–4.3) support this for current frontier models, but stronger agents need continued vetting against opaque heuristics.
- Neural-dataset search is slow and costly: hundreds of candidate evaluations and large token budget, though costs fall as LLMs get faster and cheaper.
- Neuroscience experiments are observational: relatively few subjects, generalization within similar populations, no causal interventions; visual-cortex area attributions and driving images reflect hypotheses in one 865-line model on search-guiding data — which explicit computations predict responses, not unique causal brain mechanisms.

## Future work
**Covers:** Section 6, "Future work" paragraph (p. 12)

- Use iWSP to explain black-box models by approximating them with an interpretable network, improving over toy models in mechanistic interpretability (refs. 43, 107, 108, 124, 125).
- In data-scarce domains (neuroscience, medicine), use iWSP explainability to let domain experts help improve model adaptation (refs. 28, 126–130).
- Use iWSP as automated audit of widely used datasets; apply to broader domains including other neuroscience modalities and beyond.
- Verbatim close: "The capability of frontier models to do these weight-level tasks is exciting for domains like science, and is highly verifiable, making it possible to rapidly improve at this capability. We hope iWSP will help move toward a future in which the models we rely on for science are ones that we can interpret and trust."
