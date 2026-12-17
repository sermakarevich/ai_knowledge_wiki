> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Gemini 3.8 Flash · Rational (n=200)
**In one sentence:** After job loss or a mugging, agents show realistic, shock-appropriate coping across models, but each model's baseline attractor sharpens under scaffolding — lock checks in Gemini 3.8 Flash — and the Surulere conversations are summarised into eight higher-order categories from 593 multi-turn conversations.

## Key points
- Figure 14 covers laid-off agents on Days 6+, clustered separately for every base model × decision logic condition, showing the top 6 higher-order categories per run.
- Realistic post-job-loss coping — tailoring résumés, job hunting, upskilling, unemployment benefits, and solitary rest — appears across models.
- Each model's baseline attractor sharpens under scaffolding: meticulous housekeeping in Gemma 4 MoE, neighbor dossiers and tracking in Gemma 3 27B ESA, neighborhood surveillance in Qwen3-30B-A3B ESA, and lock checks in Gemini 3.8 Flash.
- Figure 15 covers mugging victims on Days 6+ with the same separate clustering and top 6 categories per run; Gemini 3.8 Flash · Rational is labelled (n=200) in this figure.
- Mugging victims show shock-specific recovery — replacing stolen cards and IDs, reinforcing locks, and calming exercises — while continuing workplace shifts across models.
- The sample note for Figure 15 states that Gemini 2.5 Flash has n = 160 from 40 victims due to one missing shard log, while all other models have n = 200 from 50 victims.
- The Surulere, Lagos (Gemini 3.8 Flash × ESA) analysis covers all N = 593 multi-turn conversations from 100 agents on Days 1–14, coded with codebook-free descriptive coding into bottom-up categories, with K=8 higher-order categories.

---
## Post–job-loss behaviors (Figure 14, p.26)

Figure 14 is titled “Post–job-loss behaviors clustered separately for every base model × decision logic condition (laid-off agents, Days 6+; top 6 higher-order categories per run).”

The chunk opens with the run label “Gemini 3.8 Flash · Rational (n=200)” and a long extracted list of category labels — for example “General resume and cover letterwriting”, “Job hunting and applicationsubmission”, “Quiet leisure and relaxation athome”, “Checking locks and home security”, and “Home security and nightly lockchecks”. The extraction interleaves labels from the figure's panels, so this page does not assign individual extracted labels to a specific panel beyond what the caption states.

![Figure 14 panel image from p.26](images/source-p26-4.png)

> Figure 14 | Post–job-loss behaviors clustered separately for every base model × decision logic condition (laid-off agents, Days 6+; top 6 higher-order categories per run). Realistic coping (tailoring résumés, job hunting, upskilling, unemployment benefits, and solitary rest) appears across models, while each model's baseline attractor sharpens under scaffolding: meticulous housekeeping in Gemma 4 MoE, neighbor dossiers and tracking in Gemma 3 27B ESA, neighborhood surveillance in Qwen3-30B-A3B ESA, and lock checks in Gemini 3.8 Flash.

| Model / condition named in caption | Baseline attractor that sharpens under scaffolding |
|---|---|
| Gemma 4 MoE | meticulous housekeeping |
| Gemma 3 27B ESA | neighbor dossiers and tracking |
| Qwen3-30B-A3B ESA | neighborhood surveillance |
| Gemini 3.8 Flash | lock checks |

## Post-mugging behaviors (Figure 15, p.27)

The extracted figure text lists these run labels, each with its printed sample size:

| Decision logic condition | Run labels visible in the extracted text |
|---|---|
| Rational | Gemini 2.5 Flash · Rational (n=200); Gemma 4 MoE · Rational (n=200); Gemma 3 27B · Rational (n=200); Qwen3-30B-A3B · Rational (n=200); Gemini 3.8 Flash · Rational (n=200) |
| Minimal | Gemini 2.5 Flash · Minimal (n=200); Gemma 4 MoE · Minimal (n=200); Gemma 3 27B · Minimal (n=200); Qwen3-30B-A3B · Minimal (n=200); Gemini 3.8 Flash · Minimal (n=200) |
| ESA | Gemini 2.5 Flash · ESA (n=160); Gemma 4 MoE · ESA (n=200); Gemma 3 27B · ESA (n=200); Qwen3-30B-A3B · ESA; Gemini 3.8 Flash · ESA (n=200) |

![Figure 15 panel image from p.27](images/source-p27-1.png)

> Figure 15 | Post-mugging behaviors clustered separately for every base model × decision logic condition (mugging victims, Days 6+; top 6 higher-order categories per run). Victims respond with shock-specific recovery—replacing stolen cards and IDs (top category in Gemini 2.5 Flash), reinforcing locks, and calming exercises—while continuing workplace shifts across models, alongside Gemma 3 27B's persistent neighbor-tracking attractor. (Gemini 2.5 Flash has n = 160 from 40 victims due to one missing shard log; all other models have n = 200 from 50 victims.)

## Surulere, Lagos (Gemini 3.8 Flash × ESA): Multi-Turn Conversations (p.28)

The chunk states: “All N = 593 multi-turn conversations (100 agents, Days 1 14) · codebook-free descriptive coding bottom-up categories”.

![Surulere multi-turn conversations panel image from p.28](images/source-p28-1.png)

### A. Higher-Order Categories (K=8)

| Higher-order category (as extracted) |
|---|
| Cooking, domestic meals, and dining |
| Unwinding and quiet evening rest |
| Household budgeting and food rationing |
| Managing logistics, inventory, and clinic records |
| Professional education, tech, and library work |
| Retail sales and corporate accounting |
| Work stress, job planning, and pay celebrations |
| Securing doors and home protection |

Panel A uses a “Share (%)” scale marked 0, 5, 10, 15, 20, 25.

### B. Categories (top 16 of 20 from 591 descriptive codes)

Panel B is headed “Categories (top 16 of 20 from 591 descriptive codes)” and uses a “Share of corpus (%)” scale marked 0, 2, 4, 6, 8, 10, 12, 14, 16. Note that the chunk prints both numbers: N = 593 conversations in the header and 591 descriptive codes in panel B.

Readable category labels in the extracted panel B text include: “Eating hot stew and meals indoors”, “Drinking tea and unwinding after shifts”, “Auditing haulage manifests and cargo waybills”, “Budgeting grocery money and rationing food”, “Sharing dinner and domestic comfort”, “Balancing market stall and shop sales”, “Locking doors and securing the home”, “Reconciling personal ledgers and household bills”, “Working in quiet library archives”, “Resting quietly after exhausting work”, “Auditing clinic logs and medicine storage”, “Calculating rent and managing domestic savings”, “Auditing corporate finance books”, “Managing backend tech infrastructure and telemetry”, “Planning micro-businesses and applying for jobs”, and “Tutoring students and preparing lesson plans”.

### C. Culturally Grounded Examples

Panel C is headed “Culturally Grounded Examples: Descriptive Code Category Higher-Order Category”. In the chunk extraction the columns of this panel are interleaved and fragmented (for example “storage”, “domestic savings”, “and vouchers”, “infrastructure and telemetry”, “applying for jobs”, “lesson plans”), so no descriptive-code-to-higher-order-category mapping is reconstructed here.

**Covers:** Figure 14 on p.26 (post–job-loss behaviors, laid-off agents, Days 6+), Figure 15 on p.27 (post-mugging behaviors, mugging victims, Days 6+), and the start of “Surulere, Lagos (Gemini 3.8 Flash × ESA): Multi-Turn Conversations” on p.28, as contained in chunk 11-gemini-3-8-flash-rational-n-200.
