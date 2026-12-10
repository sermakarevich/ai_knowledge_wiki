> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Reader scaling figure, related work, conclusion and limitations
**In one sentence:** This chunk reports Figure 3 reader-scaling setup on fixed LoCoMo and BEAM subsets, surveys memory representation and retrieval work positioning SOMEM, claims SOMEM shows LLM agents can organize their own persistent memory, and lists evaluation and overhead limitations.
## Key points
- Figure 3 uses fixed subsets of 100 LoCoMo questions and 200 BEAM-100K questions to study Reader scaling.
- The x-axis is mean cumulative Reader input and output tokens per question, including cached and repeated input.
- LoCoMo reports LJ accuracy while BEAM reports mean nugget score (×100), with colors for models and point labels for requested effort levels None, Low, Medium, High, xHigh and Max.
- The chunk states reasoning may improve answer quality and also reduce token consumption through more efficient memory access, potentially lowering usage costs.
- Related-work memory systems differ in stored content and links: compact records, agent add/update/delete/search tools, prediction-error retention, attributes and associative links, raw episodes with dialogue, separated stages, temporal levels, hierarchical graphs, knowledge graphs, tiered short/mid/long-term, OS-style management, buffered topic documents, and LLM-curated context trees.
- SOMEM is positioned as agent-organized documents with resolvable source references: the model edits semantic content, original interactions remain accessible, code validates edits and derives access views, and semantic organization stays with the model.
- The conclusion claims experiments on three memory benchmarks show effectiveness, LoCoMo component analyses clarify roles of original evidence and organized Topic documents, and the resulting memory can be reused by different Readers with further gains from added reasoning effort.
- Limitations state full-dataset comparisons and ablations mainly cover memory-based QA over conversation histories, use fixed subsets and single runs, rely on LLM judges without systematic human calibration, have ablations within sampling uncertainty, use non-equivalent reasoning-effort labels across providers, and incur construction/maintenance/reading overhead without guaranteed semantic correctness or completeness.
---
## Figure 3: Reader scaling
**Covers:** Figure 3 caption and axis description

Caption text present in chunk:

> "Figure 3: Reader scaling on fixed LoCoMo (100 questions) and BEAM-100K (200) subsets. The x-axis is mean cumulative Reader input and output tokens per question, including cached and repeated input. LoCoMo reports LJ accuracy; BEAM reports mean nugget score (×100). Colors denote models and point labels denote requested effort."

Models named in legend fragment:

| Model label |
|---|
| Qwen3.8 Flash |
| GLM-5.3 Flash |
| GPT-6 Luna |
| GPT-6.1 Sol |

Effort labels named in legend fragment:

| Effort code | Meaning |
|---|---|
| N | None |
| L | Low |
| M | Medium |
| H | High |
| XH | xHigh |
| Max | Max |

Axis fragments present:

| Axis | Values visible |
|---|---|
| Left x-axis: Total Reader tokens / question (thousands) | 0, 20, 40, 60, 80, 100 |
| Right x-axis: Total Reader tokens / question (thousands) | 0, 25, 50, 75, 100, 125, 150, 175, 200 |
| Y-axis fragments | 90, 50 |

Verbatim claim:

> "reasoning may not only improve answer quality but also reduce token consumption through more efficient memory access, potentially lowering usage costs."

## 4 Related Work — 4.1 Memory Representation and Organization
**Covers:** Section 4–4.1

Core framing quote:

> "Long-term memory systems differ in what they store from an interaction and how they connect it to earlier information."

Systems and mechanisms named in chunk:

| System | Mechanism stated |
|---|---|
| MemoryBank (Zhong et al., 2024) and Mem0 (Chhikara et al., 2025) | retain compact records |
| LangMem (LangChain Team, 2025) | tools with which an agent adds, updates, deletes, and searches memories, complemented by background extraction and consolidation |
| Nemori (Ma et al., 2026) | decides what to retain by how poorly an experience is predicted |
| A-Mem (Xu et al., 2025) | adds attributes and associative links to notes |
| MemMachine (Wang et al., 2026b) | stores raw conversational episodes with limited LLM-based extraction and retrieves them together with surrounding dialogue |
| LightMem (Fang et al., 2026) | separates memory-processing stages to reduce online cost |
| TiMem (Li et al., 2026) | consolidates information across temporal levels |
| Mnemis (Tang et al., 2026) | combines similarity retrieval with top-down selection over hierarchical graphs |
| Zep (Rasmussen et al., 2025) | maintains a temporal knowledge graph |
| MemoryOS / Memo­ryOS (Kang et al., 2025) | moves memory through short-, mid-, and long-term tiers |
| MemOS (Li et al., 2025) | manages memory as an operating-system resource |
| Infini Memory (Ji et al., 2026) | maintains topic documents through buffered writing and consolidation |
| ByteRover (Nguyen et al., 2026) | uses an LLM-curated context tree with explicit relations and provenance |

SOMEM contrast stated:

> "SOMEM focuses on the consistency of revision: the model edits semantic content, original interactions remain accessible, and the runtime reconstructs access views after accepting a semantic edit."

## 4.2 Retrieval and Agent-Controlled Access
**Covers:** Section 4.2

Framing quote:

> "Lexical and embedding retrieval select evidence according to its similarity to a query."

Iterative / agentic retrieval methods named:

| Method | Operation stated |
|---|---|
| IR-CoT (Trivedi et al., 2023) | retrieves with each reasoning step |
| ReAct (Yao et al., 2023) | alternates reasoning traces with tool actions |
| Self-RAG (Asai et al., 2024) | decides when to retrieve and critiques retrieved passages |
| GUI-Lens (Fu et al., 2026) | general-purpose VLM chooses region and scale of each successive view for GUI grounding |
| E-mem (Wang et al., 2026a) | reconstructs evidence within selected episodic contexts before answering |
| MIRIX (Wang and Chen, 2025) | assigns six memory types to dedicated manager agents coordinated by a meta manager |
| MemGPT (Packer et al., 2023) | exposes memory operations to the LLM |
| LSFS (Shi et al., 2025) | studies model-operated file access |
| DeltaMem (Zhang et al., 2026) | trains a single agent with reinforcement learning to manage persona memory end to end |
| LLM-as-Code (Qi et al., 2026) | deterministic control flow belongs in program code, with the LLM invoked only for reasoning or generation |

SOMEM positioning quotes:

> "These methods establish that memory use can include further operations after the first retrieval result."

> "SOMEM applies a similar division to memory, leaving semantic organization to the model while code validates edits and derives access views."

> "SOMEM combines continuing access with agent-organized documents and resolvable source references."

## 5 Conclusion
**Covers:** Section 5

Verbatim claims in chunk:

> "Through SOMEM, we demonstrate the feasibility of LLM agents organizing their own persistent memory."

> "The agent uses ordinary Markdown documents to decide how information is summarized, grouped, and revised, while the runtime preserves source evidence and maintains consistent access structures."

> "Experiments on three memory benchmarks demonstrate the effectiveness of this approach, and LoCoMo component analyses clarify the roles of original evidence and organized Topic documents."

> "The resulting memory can be reused by different Readers and supports further improvements through additional reasoning effort, with lower token consumption in some settings."

> "These findings show that LLM agents can both read external memory and shape how it is organized and evolves, providing a reusable knowledge base for subsequent tasks."

## 6 Limitations
**Covers:** Section 6

Verbatim scope limits:

> "Full-dataset comparisons on three benchmarks and component ablations on LoCoMo primarily evaluate memory-based question answering over conversation histories; they do not fully cover sustained personalization or task execution during long-term interaction."

> "Reasoning-effort analyses use fixed subsets, and their trends warrant validation on larger question sets and across repeated runs."

> "Evaluation relies on LLM judges without systematic human calibration and may be affected by judge biases."

Ablation and run limits:

> "Component ablations restrict access to frozen memories rather than testing how memory would be reconstructed or reorganized after removing a component; each condition is a single run, and the overall effects of Core and individual derived views on LoCoMo fall within sampling uncertainty."

> "Reasoning-effort settings also differ in implementation across models and providers, so their labels do not represent equivalent compute budgets; cross-model comparisons reflect performance under the respective configurations."

Overhead, correctness and deployment limits:

> "Memory construction, maintenance, and multi-round reading incur additional overhead, whose trade-off with answer quality depends on the model, task, and access strategy."

> "The runtime checks evidence references and structural consistency but cannot guarantee the semantic correctness or completeness of memory content."

> "Detecting and correcting omissions or errors during continued updates therefore remains an important direction for further study."

> "Practical deployment additionally requires access controls, retention policies, and isolated tool execution for the stored conversations."
