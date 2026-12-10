[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Experiments: Website-Design Workflow and Dynamic Update
**In one sentence:** In website-design trials Flow achieved an 80% success rate with detailed interactive sections while baselines produced simplistic or incomplete sites, and dynamic workflow updating sharply raised error-handling success rates (87–93% vs 0–67% without updating).
## Key points
- Flow achieved an 80% success rate across five website-design trials, with one trial failing to generate an HTML website and the other four producing detailed, interactive sections.
- Flow's venue section included travel information and local transportation options, and its registration section was fully functional with a complete table, input boxes, and a submit button.
- MetaGPT created complete HTML and CSS meeting basic functionality but its outputs were overly simplistic, missing content and key sections like the required venue and map.
- CAMEL's outputs were executable in four out of five runs but lacked necessary elements, achieving only basic functions; it restricts communication to only two agents regardless of task complexity.
- One CAMEL result generated complete HTML code but omitted the CSS file, and in one (unnamed baseline) attempt each website section contained only one or two sentences without maps, tables, or interactive features.
- After the "Define the website structure" subtask completes, Flow restructures the workflow so CSS development proceeds from the generated HTML structures and elements (Fig. 3(a)).
- In the Gobang game example (Fig. 3(b)), Flow adds a bridging subtask to handle gaps and can add two new subtasks to replace bad ones, including additions such as "[UI module redesign]" and "[Reimplement AI]".
- With random masking of subtask outputs replaced by "none" over five trials, dynamic updating raised success rates to 87% (Website Design), 93% (Gobang Game Development), and 93% (LaTeX Beamer Writing), versus 46%, 0%, and 67% without updating.
---
## Figure 3: workflow and dynamic update
**Covers:** chunk lines 1–36 — Figure 3 caption and workflow diagrams

Fig. 3(a) shows website design with "no newly added subtask, only the workflow is updated": the initial workflow generates subtasks including "[Define the website structure]", "[Develop CSS]", "[Create Location page]", "[Create Registration page]", "[Create Speaker page]", "[Create Contact page]", and "[Integrate html css]", and the workflow "is refined based on the generated data of Define the website structure".

Fig. 3(b) shows "Gobang Game Development: adding two new subtasks to replace bad ones", with tasks "[Define the game rules]", "[Develop the game logic]", "[Design the game UI]", "[Integrate the component]", "[Test and Verify]", "[Implement naive AI]", plus added "[UI module redesign]" and "[Reimplement AI]"; the caption notes "Two tasks completed with no output".

## Website-design baseline comparison
**Covers:** chunk lines 38–52 — website-design trial outcomes

| Framework | Reported outcome |
|---|---|
| Unnamed baseline attempt | Each section contained only one or two sentences and lacked interactive features and essential elements like maps or tables |
| MetaGPT | Managed to create complete HTML and CSS, meeting basic functionality requirements and showcasing code generation capabilities; outputs overly simplistic, missing content and key sections like the required venue and map |
| CAMEL | Executable in four out of five runs, but did not include all necessary elements, achieving all basic functions only; restricts communication to only two agents regardless of task complexity; one result generated complete HTML but omitted the CSS file |
| Flow | 80% success rate across five trials; one trial failed to generate an HTML website; the four remaining trials each had detailed introductions per section plus interactive functionality (venue section with travel information and local transportation; registration section with complete table, input boxes, and submit button) |

## Workflow update based on generated data
**Covers:** chunk lines 54–66 — Section 5, Fig. 3(a) and Fig. 3(b) update process

> "Update based On Generated Data Fig. 3(a) demonstrates the update process of Flow in the conference website creation example. Upon completion of the first subtask, the system identifies potential changes and redundancies, triggering a restructuring process to improve efficiency."

Once the subtask "Define the website structure" is completed, the generated data — HTML structures and elements — is sufficient to proceed with CSS creation, so "the workflow is updated to incorporate the development of CSS based on the completed 'Define the website structure' subtask."

> "Fig. 3(b) illustrates a result of our dynamic updating process, where the system, upon receiving information about completed subtasks, decides to add a bridging subtask to handle gaps and ensure that the workflow continues smoothly."

## Error handling with dynamic updating
**Covers:** chunk lines 68–86 — masking experiment and Table 4

To evaluate the update mechanism, random masking replaced certain subtasks' outputs with "none" before passing them to the next agent; five trials were conducted and success scores recorded, with comparison limited to Flow with vs. without updating because "other frameworks employ a sequential workflow".

| Task (Table 4: Success Rate (%) of Error handling with dynamically updating) | Flow w/o Update | Flow |
|---|---|---|
| Website Design | 46 | 87 |
| Gobang Game Development | 0 | 93 |
| LaTeX Beamer Writing | 67 | 93 |

The chunk attributes the Interactive Game gap to the second agent continuing despite missing input from the previous agent, causing "a major disconnect in the code" that "often results in Python being unable to compile due to missing or mismatched components", and notes website design likewise loses required elements; it concludes "the ability to dynamically update the agent workflow to address such issues is essential" given errors from LLM-agent limitations or underperformance.

## Conclusion stated in chunk
**Covers:** chunk lines 88–96 — Section 6 Conclusion

> "We present Flow, a novel LLM-based multi-agent framework that can dynamically adapt to unforeseen challenges for general task executions. By dynamically updating the agentic workflow using AOV graphs, our framework has largely fulfilled the modularity requirements to complete complex tasks."

Demonstration is described as case studies on website design, game development, and LaTeX Beamer writing plus general benchmark tasks, with the finding that "Flow improves execution efficiency, offers better error tolerance, and delivers overall stronger performance" through objective metrics and human feedback.
