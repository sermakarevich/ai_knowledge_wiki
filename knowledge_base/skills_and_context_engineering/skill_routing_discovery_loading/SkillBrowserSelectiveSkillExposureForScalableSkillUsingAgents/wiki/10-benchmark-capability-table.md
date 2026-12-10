[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Benchmark Capability Types and Instances
**In one sentence:** The five original SRA-Bench subsets total 3,970 instances and 622 skills across distinct capability types, with 26,262 total candidate skills including web-collected distractors, and representative query–gold-skill pairs illustrate each subset.
## Key points
- TheoremQA covers theorem application with 747 instances and 320 skills, evaluated as single, rule-based.
- LogicBench covers logical reasoning patterns with 760 instances and 19 skills, evaluated as single, rule-based.
- CHAMP covers mathematical concepts with 223 instances and 89 skills, evaluated as multi, rule-based.
- MedCalcBench covers medical calculators with 1,100 instances and 55 skills, evaluated as single, rule-based.
- BigCodeBench covers software libraries with 1,140 instances and 139 skills, evaluated as multi, execution-based.
- The five subsets subtotal 3,970 instances and 622 skills, while the complete retrieval corpus contains 26,262 candidate skills including web-collected distractor skills.
- ToolQA evaluation counts are reported separately from the five SRA-Bench subsets in Table 5, and Table 6 retains complete queries without truncation.
---
## Source statistics (Table 5)
**Covers:** benchmark capability-type instance table

| Benchmark | Capability Type | # Inst. | # Skills | Evaluation |
|---|---|---:|---:|---|
| TheoremQA | Theorem application | 747 | 320 | Single, rule-based |
| LogicBench | Logical reasoning patterns | 760 | 19 | Single, rule-based |
| CHAMP | Mathematical concepts | 223 | 89 | Multi, rule-based |
| MedCalcBench | Medical calculators | 1,100 | 55 | Single, rule-based |
| BigCodeBench | Software libraries | 1,140 | 139 | Multi, execution-based |
| Subtotal | – | 3,970 | 622 | – |

> "Table 5: Source statistics for the five original SRA-Bench subsets; ToolQA evaluation counts are reported separately."
> "The complete retrieval corpus additionally contains web-collected distractor skills, resulting in 26,262 candidate skills in total."

## Representative instances and gold skills (Table 6)
**Covers:** benchmark capability-type instance table

| Benchmark | Query Example | Gold Skill Name |
|---|---|---|
| TheoremQA | "How many ways are there to divide a set of 8 elements into 5 non-empty ordered subsets?" | Lah Numbers |
| LogicBench | "If an individual decides to take a temporary break from their professional responsibilities, it can contribute to their overall sense of rejuvenation. however, if they choose to burden themselves with additional tasks, they may find themselves feeling overwhelmed. in this scenario, we are aware that at least one of the following statements holds true: (1) mike takes a break from work, or (2) he do not experience overwhelming feelings. [...] what conclusion can be considered the most appropriate? choice_1: Luke takes a break from work and feels refreshed. choice_2: Mike takes on more tasks and feels overwhelmed. choice_3: Mike takes a break from work and feels overwhelmed. choice_4: he will feel refreshed or he doesn't take on more tasks" | Bidirectional Dilemma |
| CHAMP | "Let a string consist of digit 1, 2, 3. How many such strings of length 6 have adjacent digit differing by less than or equal to 1?" | Rule of Sum (Addition Principle) |
| BigCodeBench | "Calculates the average of the sums of absolute differences between each pair of consecutive numbers for all permutations of a given list. Each permutation is shuffled before calculating the differences. Args: – numbers (list): A list of numbers. Default is numbers from 1 to 10. [...] You should write self-contained code starting with: import itertools from random import shuffle def task_func(numbers=list(range(1, 3))):" | random – Core API and Common Patterns; itertools – Iterator Building Blocks |
| MedCalcBench | "Patient Note: An 87-year-old man was admitted to our hospital for anorexia for several days, high-grade fever from the previous day, and liver dysfunction. [...] Task: What is the patient's Creatinine Clearance using the Cockroft-Gault Equation in terms of mL/min? You should use the patient's adjusted body weight in kg instead of the patient's actual body weight if the patient is overweight or obese based on their BMI. If the patient's BMI's normal, set their adjusted body weight to the minimum of the ideal body and actual weight. If the patient is underweight, please set their adjusted body weight to their actual body weight. You should use the patient's medical values and health status when they were first admitted to the hospital prior to any treatment." | Creatinine Clearance (Cockcroft–Gault Equation) |

> "Table 6: Representative instances and their annotated gold skills from the five SRA-Bench subsets used in our evaluation. Complete queries are retained without truncation."
