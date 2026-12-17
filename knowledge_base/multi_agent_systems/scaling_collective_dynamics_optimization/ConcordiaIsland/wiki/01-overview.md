> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents
**In one sentence:** Concordia Island is a scalable, open-ended sandbox in which hundreds of generative agents autonomously live, work, and socialize so that their longitudinal psychological responses can be systematically audited with psychometric and qualitative methods.
## Key points
- Generative agents have shown promising fidelity in simulating human behavior on lab experiments and surveys, but the paper asks whether they can sustain coherent lives and psychological responses across an entire simulated town with real-world complexity.
- Concordia Island is presented as a scalable, open-ended sandbox world in which hundreds of agents autonomously live, work, socialize, and adapt to significant life events.
- The paper presents a comprehensive evaluation suite for *synthetic psychology* to systematically evaluate these simulations.
- The suite integrates validated psychometric instruments for measuring emotion, personality, and life satisfaction with open-ended reflections about meaning and identity to audit the validity of agents' constructed inner experiences.
- Evaluation is organized around three classes of metrics: longitudinal tracking of baselines and responses to exogenous shocks such as job displacement, psychometric reliability and validity, and automated qualitative analysis.
- Automated qualitative analysis combines framework-driven auditing and inductive thematic coding to systematically evaluate the large simulation artifacts produced.
- Across a model comparison spanning agent decision-logics and base LLMs, some combinations produce self-reports with partial similarity to human emotional structure, context-appropriate emotional responses to life events, and meaningful individual differences, while also revealing systematic failure modes such as unrealistic attractor basins in long-run simulations.
---
## Title page

**Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents**

_2026-12-11_

Logan Cross [1], Stephanie C.Y. Chan [1], Davide Paglieri [1], Brian Eoff [1], Krishna Somandepalli [1], Adam Bales [1], Matija Franklin [1], William A Cunningham [2], Sasha Vezhnevets [1] and Joel Z. Leibo [1]

1. Google DeepMind
2. University of Toronto

## Abstract

> "Generative agents have demonstrated promising fidelity in simulating human behavior on lab experiments and surveys. But can such agents sustain coherent lives and psychological responses across an entire simulated town with real-world complexity?"

The abstract introduces Concordia Island as the testbed for that question:

> "We introduce Concordia Island, a scalable, open-ended sandbox world in which hundreds of agents autonomously live, work, socialize, and adapt to significant life events."

To evaluate the resulting simulations, the authors present a comprehensive evaluation suite for *synthetic psychology*:

> "This suite integrates validated psychometric instruments for measuring emotion, personality, and life satisfaction with open-ended reflections about meaning and identity to audit the validity of agents' constructed inner experiences."

The evaluation is organized around three classes of metrics:

| # | Metric class | What it tracks or checks |
|---|---|---|
| 1 | Longitudinal tracking | Agent baselines and their responses to exogenous shocks such as job displacement |
| 2 | Psychometric reliability and validity | Psychometric reliability and validity of the agents' responses |
| 3 | Automated qualitative analysis | Large simulation artifacts, using framework-driven auditing combined with inductive thematic coding |

The abstract closes with the overall finding pattern from a model comparison spanning agent decision-logics and base LLMs: some model combinations produce self-reports with partial similarity to human emotional structure, context-appropriate emotional responses to life events, and meaningful individual differences, while the simulations also reveal systematic failure modes such as unrealistic attractor basins in long-run simulations.

**Covers:** Title page and abstract introducing Concordia Island and the synthetic psychology evaluation suite.
