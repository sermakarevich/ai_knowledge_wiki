[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Evaluation Results: Best Performance Conditions
**In one sentence:** Root-cause identification peaks at 45.6% accuracy only when taxonomy and failure location are supplied together, and that attribution knowledge is then used to drive a four-expert repair framework with targeted strategies such as format verification and model upgrade.
## Key points
- Best accuracy of 45.6% is reached only when both taxonomy and failure location are provided simultaneously.
- Taxonomy and localization play complementary roles: taxonomy defines the space of plausible failure mechanisms while location grounds reasoning in concrete execution traces.
- Together they jointly constrain both the semantic and structural dimensions of the problem, enabling more precise and stable root cause identification.
- The 45.6% ceiling itself shows that identifying the root cause is a very challenging task.
- Repair strategies are derived by analyzing how specific failure causes manifest in workflows, identifying actionable strategies that directly target the underlying issues.
- Response format errors (F1.2) from misaligned output formats are repaired by adding a format verification module / format validation and interface alignment.
- Knowledge or reasoning limitations (F1.4) from insufficient model capability are repaired by model capability upgrade or augmentation (e.g., replacing with GPT-4 / Claude-Sonnet-4).
- The automatic repair framework uses a failure repair team of four specialized experts working in a staged manner, inspired by SWE-agent [32] and Agentless [30], leveraging failure trajectories, workflow configurations, and any available failure-location/root-cause information.
---
## Best-performance condition
**Covers:** evaluation results and best-performance conditions

> "The best performance is achieved when both taxonomy and failure location are provided simultaneously, with accuracy reaching 45.6%."

> "This synergy indicates that taxonomy and localization play complementary roles. Taxonomy offers an abstract causal framework that defines the space of plausible failure mechanisms, while failure location grounds this reasoning in concrete execution traces."

> "Together, they jointly constrain both the semantic and structural dimensions of the problem, enabling more precise and stable root cause identification."

> "Meanwhile, the 45.6% accuracy rate also indicates that identifying the root cause is a very challenging task."

| Condition | Accuracy |
|---|---|
| Taxonomy + failure location provided simultaneously | 45.6% |

## Repair strategy taxonomy (Section 4.3.1)
**Covers:** Section 4.3.1 Repair Strategy Taxonomy and Figure 5 examples

> "We systematically study what are the repair strategies for repairing failed agentic workflows. By analyzing how specific failure causes manifest in agentic workflows, we identify the actionable strategies that directly target the underlying issues, as shown in Figure 4."

> "Figure 5 illustrates two failure modes and the corresponding repair method in agentic workflows: response format errors (F1.2) and knowledge or reasoning limitations (F1.4)."

| Failure mode | Cause stated in chunk | Repair stated in chunk |
|---|---|---|
| F1.2 Response Format Error | "arises from misaligned output formats" | "repaired via adding format verification module" / "Format validation and interface alignment (Add format verification code)" |
| F1.4 Knowledge or Reasoning Limitation | "stems from insufficient model capability, requiring upgrades or external augmentation for effective comprehension and debugging" | "Model capability upgrade or augmentation (Replace with GPT-4 / Claude-Sonnet-4)" |

Figure 5 verbatim examples preserved from the chunk:

- F1.2 prompt: "Retrieve the top 3 relevant documents from the knowledge base and return their titles and URLs in JSON format."
- F1.2 faulty output: "Here are the top 3 relevant documents I found: 1. Amazon's 2024 Annual Report, https://....."
- F1.4 faulty case: "The following error occurs, please explain why. ValueError: Cannot broadcast shape (3,128) into shape (3,64),…"
- F1.4 faulty output (GPT-3.5): "It may be caused by incompatible data types or a corrupted index. Try reinitializing the index or restarting.." — characterized in the chunk as "(Lack of knowledge, provide generic debugging advice)".

## Automatic repair performance setup (Section 4.3.2)
**Covers:** Section 4.3.2 Automatic Repair Performance

> "We construct a repair framework based on popular agent-based methods in traditional program repair domain. Drawing inspiration from established methods such as SWE-agent [32] and Agentless [30], we construct a failure repair team consisting of four specialized experts, who collaboratively perform the repair task in a staged manner, with each expert responsible for a distinct phase of the repair process."

> "During this process, the experts leverage failure trajectories, workflow configurations, as well as explicit information about failure locations and root causes (if any) to guide their decisions and actions."

> "This setting enables us to examine how failure attribution and root cause knowledge contribute to effective and reliable workflow repair. Accordingly, we apply two other experimental settings based on whether to use failure attribution and root cause information"
