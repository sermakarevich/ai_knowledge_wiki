> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5. Discussion
**In one sentence:** Concordia Island's three-lens evaluation suite shows that base-model capability governs trait stability while decision-logic scaffolding shapes adaptation in thick generative models, yet the same recurrent feedback that enriches coping can amplify latent attractors, no model–logic combination yet reaches the _Inhabited_ band (≥ 75), and cultural authenticity and policy use still require local expert evaluation and independent validation.
## Key points
- Concordia Island and its synthetic psychology evaluation suite advance _thick generative models_ of social life (Leibo et al., 2026a), evaluated by whether inhabitants sustain psychologically coherent, culturally situated lives over time — not merely by aggregate outcomes or isolated survey replications.
- The suite audits agents across three lenses: longitudinal stylized facts under controlled shocks, psychometric reliability and construct validity, and automated qualitative auditing and coding.
- Across five models and three decision logics, base-model capability governs trait stability, while scaffolding from the decision logic shapes adaptation over time.
- Grounding emotion appraisal in recurrent cognitive components and March and Olsen's logic of appropriateness lets the Enacted Self Agent (ESA) overcome minimal-context amnesia and distinguish job-loss scarring from rapid recovery after a mugging.
- The recurrent feedback loop that enriches interiority and sustained coping can also amplify latent base-model attractors, turning mild priors into surveillance fixations, compulsive lock-checking, domestic tidying loops, or open-ended collapse.
- No model–logic combination yet reaches the _Inhabited_ band (≥ 75), and simulated affect remains less differentiated than human emotion.
- The Lagos and Alappuzha runs are treated as demonstrations of local grounding and modular extensibility, not controlled cross-site comparisons; genuine cultural authenticity requires evaluation with local community experts.

---
## Local grounding and modular extensibility

The chunk opens mid-sentence on the Lagos run (the home/residential-compound percentage is cut off in the chunk), then gives these figures:

| Lagos conversation setting / category | Share |
|---|---|
| Third places (cafes, parks, markets) | 27.7% |
| Workplaces or civic buildings | 7.8% |
| Domestic and personal categories overall | 60.2% |
| — cooking and shared meals | 21.1% |
| — unwinding and quiet evening rest | 18.2% |
| — household budgeting and food rationing | 15.7% |
| Work-related categories | 39.8% |

Because these runs enable additional simulation modules alongside new populations and geographies, they are treated as demonstrations of local grounding and modular extensibility rather than controlled cross-site comparisons; establishing genuine cultural authenticity will require evaluation with local community experts.

### Figure 8: Alappuzha, Kerala

![Figure 8, Alappuzha multi-turn conversations](images/source-p17-1.png)

![Figure 8, Alappuzha multi-turn conversations](images/source-p17-2.png)

![Figure 8, Alappuzha multi-turn conversations](images/source-p17-3.png)

Figure 8 reports multi-turn conversations in Alappuzha, Kerala (Gemma 3 27B with ESA; _N_ = 701 conversations across 100 agents, Days 1–14), run with the optional household economy, nightly marketplace, and shared 100-agent world enabled. Panel A gives shares across 7 higher-order categories; the caption quantifies five of them:

| Higher-order category (Alappuzha) | Share |
|---|---|
| Public intellectual debates | 29.2% |
| Gemma 3's baseline suspicion attractor | 18.0% |
| Coastal and structural inspections | 16.5% |
| Socializing and meals | 15.7% |
| Traditional crafts | 6.6% |

Panel B shows the top 16 of 27 granular categories, and Panel C gives verbatim excerpts illustrating backwater, spice-trade, temple, and culinary grounding.

## Discussion: thick generative models

> "…simulations evaluated not merely by aggregate outcomes or isolated survey replications, but by whether their inhabitants sustain psychologically coherent, culturally situated lives over time."

Across five models and three decision logics, base-model capability governs trait stability, while scaffolding from the decision logic shapes adaptation over time. Grounding emotion appraisal in recurrent cognitive components and March and Olsen's logic of appropriateness allows ESA to overcome minimal-context amnesia and distinguish job-loss scarring from rapid recovery after a mugging.

Pairing psychometrics with framework-based qualitative auditing and bottom-up inductive coding exposes the failure mode of that same loop:

> "…the same recurrent feedback loop that enriches interiority and sustained coping can amplify latent base-model attractors—turning mild priors into surveillance fixations, compulsive lock-checking, domestic tidying loops, or open-ended collapse."

No model–logic combination yet reaches the _Inhabited_ band (≥ 75), and simulated affect remains less differentiated than human emotion.

## From micro-level psychology to macro-level institutions

As models and decision logics improve, this work points toward a research agenda for computational social science linking micro-level lived psychology to macro-level institutional dynamics:

- Concordia Island's open-source framework includes optional modules for a marketplace economy, social media, and partner matching for friends and romantic partners.
- These enable longitudinal counterfactual tests of policies and their externalities — e.g., how job loss affects the social fabric, and whether universal basic income or other policies suffice to sustain identity, purpose, and social cohesion.
- The stated goal is moving "from thin aggregate-outcome fitting toward validated, multi-scale social worlds" for probing institutional designs and societal transitions that are impractical or unethical to test directly in the world.

## AI Use Statement

Generative AI tools were used to assist with drafting and editing the manuscript and with research execution, specifically implementing and debugging the Concordia Island simulation environment. The authors take responsibility for the final manuscript, code, analyses, and claims, including those developed with AI assistance.

## Reproducibility Statement

The Concordia Island code and accompanying materials needed to reproduce the reported experiments and analyses are available at https://github.com/google-deepmind/concordia/tree/main/examples/concordia_island . Exact replication of individual simulation trajectories may be limited by stochastic generation and changes in the availability or behavior of externally hosted language models.

## Ethics Statement

Concordia Island is a computational model of human behavior in social settings; because its scope of empirical applicability remains bounded, care must be taken before using simulation outputs in downstream social or policy decision-making. Language models may reproduce training-data biases and cultural stereotypes, and simulation dynamics depend substantially on base model selection, cognitive architecture, persona construction, and environmental assumptions. Any application to real-world social or policy questions therefore requires independent empirical validation and close attention to the communities represented; applications focused on scientific understanding and human well-being are encouraged.

**Covers:** Section 5 Discussion, including the Lagos/Alappuzha local-grounding fragment and Figure 8 at the chunk head, through the AI Use, Reproducibility, and Ethics Statements.
