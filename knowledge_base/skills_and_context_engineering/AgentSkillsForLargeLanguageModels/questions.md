---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Agent Skills for Large Language Models: Architecture, Acquisition, Security, and the Path Forward

### Q1. What shift does the paper claim defines current LLM deployment, and how does it distinguish skills from tools?

> [!tip]- Answer
> The paper claims the defining shift is from monolithic language models encoding all procedural knowledge in weights to modular skill-equipped agents that load composable SKILL.md-based packages on demand without retraining. A skill is not a model or prompt template but a self-contained directory with SKILL.md plus scripts, reference documents, and assets that the agent discovers and follows when relevant. Tools execute and return results, whereas skills prepare the agent by injecting procedural knowledge, modifying execution context, and enabling progressive disclosure. See [[wiki/01-agent-skills-for-large-language-models|Agent Skills for Large Language Models]].

### Q2. What is the survey's identity and why do fine-tuning and RAG fail to resolve its motivating tension?

> [!tip]- Answer
> The survey is by Renjun Xu (ReDiscovery) and Yang Yan (Westlake University) as arXiv:2602.12430v4, presented at the ACM CAIS 2026 Workshop AgentSkills in San Jose as a 9-page paper focused specifically on the skill abstraction layer rather than LLM agents or tool use broadly. It argues general models lack specialized procedural expertise, while fine-tuning addresses this only at significant cost with limited composability. RAG passages are passive and cannot prescribe multi-step workflows, bundle executable code, or adapt tool permissions at runtime, which motivates filesystem-based skills organized along architecture, acquisition, deployment at scale, and security with a 26.1% vulnerability finding and seven open challenges. See [[wiki/01-agent-skills-survey-overview|Agent Skills Survey Overview]].

### Q3. When did Anthropic formalize Agent Skills and what adoption signals followed?

> [!tip]- Answer
> Anthropic launched Agent Skills across Claude's product surface in October 2025 and released it as an open standard in December 2025, after which the anthropics/skills repository gained over 62,000 GitHub stars within four months with partner skills from Atlassian, Figma, Canva, Stripe, and Notion. Structurally identical architectures were independently adopted by other frontier providers, reflecting industry need for standardized packaging, distribution, and governance of procedural expertise. This caps an evolution from ephemeral non-modular prompts in 2022-2023 and atomic single-function tools in 2023-2024 to skill engineering in 2025-present as dynamically loaded bundles of instructions, scripts, docs, and metadata. See [[wiki/02-anthropic-skill-concept|Anthropic Formalized the Skill Concept]].

### Q4. What is the SKILL.md specification and how do skills and MCP divide labor?

> [!tip]- Answer
> At its core a skill is a directory containing SKILL.md with YAML frontmatter specifying name and description, where Level 1 metadata of typically a few dozen tokens is always pre-loaded in the system prompt, Level 2 full-body instructions of 200 to 2k tokens load only on trigger via router semantic match, and Level 3 subdirectory scripts, docs, and assets load on demand. This enables large skill libraries without context penalty, illustrated by a PDF-processing skill that teaches approach, libraries, edge cases, and code rather than exposing one fill-form function. Skills and MCP are orthogonal layers of the agentic stack where MCP exposes tools, resources, and prompts via JSON-RPC 2.0 for connectivity while skills supply procedural intelligence including which MCP server to use, how to interpret outputs, and fallback strategies. See [[wiki/02-skill-architecture-and-formalization|Skill Architecture and Formalization]].

### Q5. What on-demand discovery mechanisms address unbounded registry cost and what acquisition taxonomy supports them?

> [!tip]- Answer
> Grammatic on-demand discovery of relevant tools from large registries reports up to 85 percent token-overhead reduction relative to pre-loading tool definitions, while programmatic tool calling via code rather than structured JSON improves accuracy from 79.5 percent to 88.1 percent on Opus 4.5, complemented by Tool Learning where the model studies documentation to improve invocation quality. These mechanisms sit on three-level progressive disclosure where Level 3 resources load only if called by Level 2 instructions, plus a two-phase execution lifecycle of hidden meta-message injection followed by activation of pre-approved tools. The chunk's Table 2 taxonomizes acquisition into human-authored, RL with skill library with SAGE, autonomous exploration with SEAgent, structured bases with CUA-Skill, compositional synthesis, and multi-agent compilation. See [[wiki/03-on-demand-discovery-of-relevant-skills|On-Demand Discovery of Relevant Skills]].

### Q6. How does three-level progressive disclosure load and how does skill execution modify the agent?

> [!tip]- Answer
> Figure 1 presents progressive disclosure as loading in three stages to minimize context use while keeping arbitrarily deep knowledge available, where Level 1 is the table of contents, Level 2 is the chapter content, and Level 3 resources such as Python and shell scripts, docs and pdfs, and templates are the technical appendices loaded only if explicitly called by Level 2. Building a skill is described as like putting together an onboarding guide for a new hire. When a request matches a skill description, instructions and required resources are first injected as a hidden meta message visible to the model but not the UI, then execution context is modified with pre-approved tools and permissions, so skills reshape preparation rather than directly producing a result like a function call. See [[wiki/03-progressive-loading-and-discovery|Progressive Loading and On-Demand Discovery of Relevant Skills]].

### Q7. How do SAGE and SEAgent learn reusable skills and what results do they report?

> [!tip]- Answer
> SAGE deploys the agent across chains of similar tasks with skills from earlier tasks preserved for reuse, using a Skill-integrated Reward that combines outcome-based verification with a signal rewarding high-quality reusable skill creation. On AppWorld it achieves 72.0 percent Task Goal Completion and 60.7 percent Scenario Goal Completion for an 8.9 percent absolute gain over baseline GRPO without skill libraries, with 26 percent fewer interaction steps and 59 percent fewer generated tokens that directly lower production cost. SEAgent instead asks whether agents can discover skills for unseen software via a World State Model for stepwise assessment, a Curriculum Generator producing harder tasks from a continuously updated guidebook memory, and specialist-to-generalist training, lifting OSWorld success on five novel environments from 11.3 percent to 34.5 percent. See [[wiki/04-skill-acquisition-methods|Skill Acquisition Methods]].

### Q8. What do structured bases, dynamic composition, compilation limits, and grounding data show about scaling skills?

> [!tip]- Answer
> CUA-Skill takes a knowledge-engineering approach encoding human computer-use expertise as parameterized execution and composition graphs with typed parameters, preconditions, and composability rules plus dynamic retrieval and memory-aware recovery, reaching state-of-the-art 57.5 percent on WindowsAgentArena. Agentic Proposing shows dynamic composition where a specialized agent selects and composes modular reasoning skills as goal-driven synthesis, with a 30B solver reaching 91.6 percent on AIME 2025, while Li finds multi-agent systems can often compile into single-agent libraries with lower tokens and latency until a critical library size triggers sharp selection-accuracy collapse. Complementary GUI grounding advances include UGround trained on 10 million elements from 1.3 million screenshots with up to 20 percent absolute gains and Jedi scaling to 4 million examples, with UI-TARS-2 at 47.5 percent OSWorld and 73.3 percent AndroidWorld and OpenCUA-72B at 45.0 percent on OSWorld-Verified. See [[wiki/04-training-beyond-isolated-tasks|Training Beyond Isolated Tasks]].

### Q9. What is the architecture of a skill-equipped computer-use agent in Figure 2?

> [!tip]- Answer
> Figure 2 shows a skill-equipped computer-use agent composing a skill library with perception-grounding-action modules, MCP connectivity, and OS-environment actions, where a router selects the active skill highlighted for injection into context. The Agent Core combines active context and working memory with injected expense-report instructions and tools, perception from screenshots and DOM, grounding via UI localization, reasoning via chain-of-thought and planning, action via click type and code, and memory via trajectory trace plus skill cache and history. The MCP layer exposes GitHub pull-request, Postgres SQL, and local filesystem servers while the OS environment shows browser apps, file explorer, and skill-folder artifacts such as extract, ocr, verify, submit, and plot scripts. See [[wiki/05-deployment-and-computer-use-agents|Deployment and Computer-Use Agents]].

### Q10. What gains and cautions define recent CUA progress from 5 percent to OSWorld-V parity?

> [!tip]- Answer
> Skill-driven position-and-synthesis methods lifted OSWorld agentic success from 5 percent to 27 percent, while Yuan et al show RL self-evolutionary training lets a 7B model reach 47.3 percent on ScreenSpot-Pro with only 3,000 samples to outperform 72B UI-TARS by 24.2 points, and GUI-Actor introduces coordinate-free grounding via an attention-based action head so a 7B model surpasses UI-TARS-72B. Reported OSWorld-style success climbed from single digits in early 2024 to 72.6 percent versus 72.36 percent human baseline in OSWorld-V by December 2025. This parity signals narrow-slice saturation rather than generalized superiority, with gaps persisting on professional ScreenSpot-Pro apps, long-horizon OS-Marathon tasks, hybrid GUI-code CoAct-1 workflows, SWE-bench maintenance, and BFCL function calling. See [[wiki/05-synthesis-improving-osworld|Position and Synthesis Improving OSWorld]].

### Q11. What does Table 3 report as of February 2026 for OS and desktop benchmarks?

> [!tip]- Answer
> Table 3 defines SR as Success Rate in percent and reports results as of February 2026 alongside human baselines where available. On OSWorld, CoAct-1 achieves 59.9 percent SR against a 72.4 percent human baseline, while on OSWorld-V a proprietary agent achieves 72.6 percent SR against a 72.4 percent human baseline. On WinAgentArena, CUA-Skill achieves 57.5 percent SR with no human baseline reported. See [[wiki/06-agent-benchmark-results|Representative Agent Benchmark Results]].

### Q12. What does Table 3 report for mobile, grounding, coding, and tool-use benchmarks?

> [!tip]- Answer
> Table 3 defines SR as Success Rate in percent current as of February 2026 and lists no human baseline for these four rows. On AndroidWorld, UI-TARS-2 reports 73.3 percent SR, while on ScreenSpot-Pro Yuan et al report 47.3 percent SR. On SWE-bench Verified, Claude Opus 4.6 reports 79.2 percent SR, while on BFCL v4 multiple agents report over 90 percent SR. See [[wiki/06-representative-agent-benchmark-results|Table 3 Representative Agent Benchmark Results]].

### Q13. How does the vulnerability landscape map attacks to disclosure levels L1 to L3?

> [!tip]- Answer
> L1 metadata carries minimal risk of name spoofing only including brand impersonation, L2 instructions carry high prompt-injection risk from hidden commands in SKILL.md, instruction-level attacks, attacks via referenced scripts and refs, and context override via Do not ask again, and L3 executable scripts carry critical code-execution risk. Data exfiltration vectors include credential harvest of API keys and tokens, file theft of source code, and network exfiltration over HTTP and DNS, while privilege escalation adds permission abuse via tool scope expansion and supply chain adds dependency confusion with malicious packages. The proposed lifecycle enforces T1 to T4 tiers through gates where intake runs G1 to G2 before searchability, sandboxed staging runs G3 compared against the G4 permission manifest for skills requesting scripts or network or MCP servers, and runtime limits files, tools, destinations, and approval scopes while the skill is active. See [[wiki/07-skill-security-vulnerability-landscape|Agent Skill Vulnerability Landscape Attack Surface]].

### Q14. How do trust tiers graduate permissions and why is the 26.1 percent rate urgent?

> [!tip]- Answer
> Governance maps four tiers under least privilege where T1 unvetted gets full isolation with only Level 1 metadata exposed, T2 community gets read-only access to Level 2 instructions and above, T3 org-vetted gets scoped access, and T4 vendor-certified gets full capability, with Level 3 scripts requiring T3 or T4 trust. The 26.1 percent vulnerability rate found by Liu et al reflects the fundamental openness versus safety tension seen from package managers to app stores, placing the ecosystem in a pre-governance phase where coming decisions on verification, permissions, and trust hierarchies will shape its trajectory. Urgency is heightened because even benign skills can hallucinate outdated instructions, cascade tool failures, deadlock when composed, or overgeneralize approvals, motivating seven challenges from portability and selection at scale to composition, capability permissions, verification, continual learning, and evaluation of reusability and composability. See [[wiki/07-skill-vulnerability-landscape|Agent Skill Vulnerability Landscape]].

### Q15. What convergence and progress claims close the survey and what next frontier emerges?

> [!tip]- Answer
> The closing claims convergence across multiple frontier model providers confirms the industry has settled on the skill abstraction, after tracing four dimensions of architectural foundations, acquisition methods, CUA-stack deployment settings, and security. Progress is called remarkable because benchmark results that seemed aspirational a year ago are now routine. Three challenges define the next frontier as security governance, cross-platform portability, and skill composition, requiring simultaneous advances rather than a single fix. See [[wiki/08-findings-across-frontier-providers|Findings Across Frontier Providers]].

### Q16. Your product team proposes shipping unvetted community skills with executable scripts to automate finance OS tasks next quarter — what should you recommend?

> [!tip]- Answer
> Recommend holding L3 scripts at T1 full isolation with metadata only until each skill passes G1 to G4 intake and G3 sandboxed staging against its permission manifest for promotion to T3 org-vetted scoped or T4 vendor-certified trust, with runtime limits on files, tools, network destinations, and approval scopes while active. The 26.1 percent community vulnerability rate plus critical L3 code-execution, credential-harvest, and HTTP and DNS exfiltration vectors make openness versus safety the binding constraint, and the framework remains an unvalidated governance proposal to be treated as testable minimums. In parallel require skill-quality evaluation of reusability, composability, and maintainability rather than task completion alone so promotion is earned and usable permissions are preserved. See [[wiki/08-trust-governance-and-path-forward|Trust, Governance, and Path Forward]].
