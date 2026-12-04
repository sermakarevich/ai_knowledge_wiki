> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Safety and Alignment

**In one sentence:** Reflection trained a separate safety-and-alignment teacher, merged it with a large-scale RL teacher through multi-teacher on-policy distillation, organized Beam's principles into three tiers, and plans to release the weights under Apache 2.0 this month.

## Key points
- A second model was trained from the pretrained checkpoint with a separate SFT and RL pipeline on data targeting the principles Beam should follow.
- The two teachers (a large-scale RL teacher and a dedicated safety and alignment teacher) were merged via multi-teacher on-policy distillation (MOPD).
- Principles come in three tiers: rules not to break, qualities to satisfy consistently, and a default interaction style.
- Alignment RL environments often used non-verifiable rewards judged by a generative reward model, yet still shaped behavior predictably.
- Forecasting RL gains from the pre-RL checkpoint beat the Best-of-N ceiling alone: r = 0.79 versus r = 0.46. This let the team iterate on rubrics and reward design and squash hallucinations and excessive formatting.
- Safety training used deliberative alignment (Guan et al., 2024) to put the safety policy into the model's reasoning. The dataset was built adversarially over rounds: train a model, generate prompts that elicit harmful or over-refusing behavior, fold successful attacks back into the next SFT mixture.
- Safety RL used single-turn, multi-turn, jailbreak, and agentic scenarios with a simulated adversary pressuring a tool-using model, to cut over-refusals and harmful compliance at once.
- Safety evaluation results will appear in the model technical report, and the internal safety evals will be open-sourced. Weights will be released under Apache 2.0 this month.

---

## Training setup
"Our safety and alignment work involved training a second model from our pretrained checkpoint using a separate SFT and RL pipeline on data specifically targeting the principles by which the model should abide. We merged the capabilities of the two teachers – a large-scale RL teacher and a dedicated safety and alignment teacher – via multi-teacher on-policy distillation (MOPD)."

## Three tiers of principles
| Tier | Content |
|---|---|
| 1. Rules not to break | Follow the safety policies; maintain identity as an AI agent |
| 2. Qualities to satisfy consistently | Use the context given, make accurate claims, acknowledge uncertainty, transparently follow the user's request |
| 3. Default style | Direct, thorough, efficient, proactive in anticipating what the user may need next |

## Predictable RL on non-verifiable domains
- Figure 10: "Alignment & safety RL predictably shapes Beam's behavior across non-verifiable domains. From the pre-RL checkpoint, we are able to accurately forecast (dashed line) improvement in training reward (dots)."
- Many environments used non-verifiable rewards judged by a generative reward model.
- Forecast vs. Best-of-N ceiling: r = 0.79 against r = 0.46.
- Result: faster iteration on rubrics and reward design; fewer hallucinations and less excessive formatting; better overall interaction quality.

## Safety training
- Deliberative alignment (Guan et al., 2024) incorporates the safety policy directly into the model's reasoning.
- Adversarial, iterative dataset: each round trains a model, generates prompts that elicit harmful or over-refusing behavior, and folds successful attacks into the next SFT mixture.
- Safety RL scenarios: single-turn, multi-turn, jailbreak, and agentic, with a simulated adversary pressuring a tool-using model to take unsafe actions.
- Goal: "simultaneously reduce over-refusals and harmful compliance."

## Evaluation commitments
Results will be published in the model technical report. Reflection "will open-source safety evaluations we developed and used internally to create a shared, inspectable standard that the open ecosystem can test against and contribute to."

## The Path Ahead
- The preview is available to a select group of users, with a waitlist.
- "This month, we will release the weights under an Apache 2.0 license, along with documentation and the full stack for running, evaluating, and fine-tuning the model."
- Launch with distribution partners and integration with open source libraries and harnesses.
- "Beam is the first model in a series"; the next models are already in training, aiming to bring the open frontier closer to the frontier of intelligence.

**Covers:** "Safety and Alignment" and "The Path Ahead" sections (the trailing "Latest articles" listing, "Building Frontier Open Intelligence", August 9, 2025, is only a link).
