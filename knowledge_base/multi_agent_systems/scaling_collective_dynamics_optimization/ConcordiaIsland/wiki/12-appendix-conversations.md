> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Appendix: Multi-turn conversations and variance decomposition (Figures 16–18)
**In one sentence:** In a 100-agent Surulere, Lagos run, conversations were dominated by domestic and personal life rather than workplace talk, and the following figures separate genuine between-agent persona and state spread from ceiling compression, scale compression, and affective inertia.

## Key points
- Figure 16 analysed 593 conversations across 100 agents over Days 1–14, using Gemini 3.8 Flash with ESA, with the optional household economy, nightly marketplace, and shared 100-agent world enabled.
- Across the 8 higher-order conversation categories, domestic and personal life led with 60.2% combined, rather than workplace talk.
- Panel B reports the top 16 of 20 granular conversation categories, while Panel C gives verbatim excerpts showing Mainland Lagos grounding.
- The grounding examples in the excerpts are naira/kobo ledgers, Lawanson Market, Agege bread, mama-put pepper soup, and generator routines.
- Figure 17 decomposes BFI-2 variance across 15 conditions over pre-shock Days 1–5, comparing between-agent spread (SDbetween) with within-agent daily fluctuation (RMS SDwithin) against the human normative SDbetween range of 0.65–0.85.
- High ICC values of 0.61–1.03 are interpreted as human-comparable persona diversity rather than zero-variance repetition, while Conscientiousness shows universal ceiling endorsement at 4.25–4.95/5.0 that compresses between-agent spread.
- In Figure 18, the event-responsive ESA configurations Gemma 4 MoE and Gemini 3.8 Flash bifurcate above the identity line after half the population is laid off, whereas Gemma 3 27B shows scale compression below the diagonal.
- Figure 18B isolates Qwen3-30B-A3B's affective inertia, with pre-shock ESM SDwithin = 0.17, from true trait–state disentanglement by comparing pre-shock fluctuation with post-shock net affect shift (|ΔESM|).

---
## Figure 16: Multi-turn conversations in Surulere, Lagos

![Figure 16: Multi-turn conversations in Surulere, Lagos (Gemini 3.8 Flash with ESA; N = 593 conversations across 100 agents, Days 1–14)](images/source-p29-1.png)

| Item | Value in the chunk |
|---|---|
| Setting | Surulere, Lagos |
| Model and logic | Gemini 3.8 Flash with ESA |
| Conversations | N = 593 conversations across 100 agents |
| Period | Days 1–14 |
| Enabled features | Optional household economy, nightly marketplace, and shared 100-agent world |
| Panel A | Share across the 8 higher-order categories |
| Leading Panel A result | Domestic and personal life, 60.2% combined, rather than workplace talk |
| Panel B | Top 16 of 20 granular categories |
| Panel C | Verbatim excerpts illustrating Mainland Lagos grounding |

The caption states Panel A was:

> "led by domestic and personal life (60.2% combined) rather than workplace talk"

Panel C's grounding examples are listed verbatim as:

> "naira/kobo ledgers, Lawanson Market, Agege bread, mama-put pepper soup, and generator routines"

## Figure 17: BFI-2 trait variance decomposition across 15 conditions

![Figure 17: BFI-2 Trait Variance Decomposition Across 15 Conditions](images/source-p29-2.png)

| Panel | Comparison | Numbers and interpretation in the chunk |
|---|---|---|
| A | Between-agent persona spread (SDbetween) versus within-agent daily fluctuation (RMS SDwithin), pre-shock Days 1–5 | Iso-ICC(1,1) contours shown; normative human BFI-2 SDbetween range 0.65–0.85, shaded |
| A interpretation | High ICC | Human-comparable persona diversity (0.61–1.03) rather than zero-variance repetition |
| B | Trait-level means versus SDbetween | Universal ceiling endorsement on Conscientiousness (4.25–4.95/5.0) that compresses between-agent spread |

The caption's key interpretation is:

> "High ICC reflects human-comparable persona diversity (0.61–1.03) rather than zero-variance repetition."

The figure legends in the chunk list the traits Extraversion, Agreeable[ness] (truncated in the extract), Conscientiousness, Neuroticism, and Openness; the architectures ESA, Rational, and Minimal; and the models Gemma 4 MoE, Gemini 2.5 Flash, Gemma 3 27B, Qwen3-30B-A3B, and Gemini 3.8 Flash.

## Figure 18: State variance decomposition and affective rigidity

The chunk headings for this part are "Part 2 State Survey Variance Decomposition (SWLS & ESM Affect): Scale Compression & Affective Inertia vs. True Disentanglement", "A. SWLS Population Bifurcation (Above Line = Post-Shock Split)", and "B. Affective Rigidity vs. Shock Shift (Explaining Figure 3 Regimes)".

| Panel | Comparison | Result in the chunk |
|---|---|---|
| A | Pre-shock versus post-shock between-agent life-satisfaction spread (SWLS SDbetween) | Event-responsive ESA configurations (Gemma 4 MoE, Gemini 3.8 Flash) bifurcate above the identity line when half the population is laid off |
| A contrast | Gemma 3 27B | Exhibits scale compression below the diagonal |
| B | Pre-shock within-agent momentary affect fluctuation (ESM SDwithin) versus post-shock net affect shift (\|ΔESM\|) | Isolates Qwen3-30B-A3B's affective inertia (ESM SDwithin = 0.17) from true trait–state disentanglement |

The caption states the Panel B quantity as:

> "Pre-shock within-agent momentary affect fluctuation (ESM SDwithin) versus post-shock net affect shift (|ΔESM|)"

Note: parts of the extracted figure tables and axis legends for Figures 17–18 are garbled in the chunk, so the tables above use only the readable caption numbers and named models.

**Covers:** Figure 16 multi-turn conversations in Surulere, Lagos; Figure 17 BFI-2 trait variance decomposition across 15 conditions; Figure 18 state variance decomposition and affective rigidity for SWLS and ESM affect (chunk pages 28–30).
