# **6 Discussion**

### **6 Discussion**


Reversa starts from a simple observation: coding agents can operate on real repositories, but
their utility depends on the quality of the context they receive. In legacy systems, this context
is rarely available as an explicit specification. The contribution of Reversa is to treat recovery
of this context as a proper engineering stage, not as an incidental instruction before asking an
agent to modify the system.

Traditional documentation and operational specification for agents have overlapping, but not
identical, objectives. Documentation aimed at humans can be narrative, selective, or pedagogical.
A coding agent needs more actionable contracts: behaviors to preserve, evidence that supports
claims, inferred rules, gaps that block safe implementation, and tasks derived from each analyzed
unit. Therefore, Reversa emphasizes traceability, confidence, and gaps. A fluent text may be
comfortable for human reading and still be dangerous as input to automation if it presents fragile
inferences as facts.

The multi-agent decomposition in Reversa does not claim that multiple agents are always
superior to a single agent. The reason for separating Scout, Archaeologist, Detective, Architect,
Writer, and Reviewer is to create checkpoints between different tasks: mapping the surface,

extracting rules, synthesizing architecture, writing specifications, and reviewing confidence. This
separation makes the process more auditable, because an incorrect claim can be traced to the
stage in which it was introduced.

The COBOL-to-Go ATM study illustrates this difference. The pipeline did not only produce
narrative documentation; it classified claims by confidence, registered gaps, organized human
decisions, and derived parity scenarios. Although exploratory and partial, the case shows that
the main output of Reversa is an operational basis for acting on the legacy system, not a static
report separated from migration.


12

The paper should be read as the presentation of a framework, an evaluation protocol, and
an exploratory case study, not as a conclusive demonstration of effectiveness. Artifact quality
depends on agents, prompts, the chosen engine, the analyzed project, and the availability of
evidence. Projects with highly dynamic code, rules hidden in databases, or production-dependent
behavior may require additional instruments. Reversa does not remove these difficulties; it offers
a way to make them visible, traceable, and treatable.





### **7 Threats to Validity**


This section summarizes threats to the validity of the study and delimits the scope of the
conclusions. Because the paper presents a framework with a first exploratory instantiation, these
threats are central to interpreting the results.

**Internal** **validity.** The ATM study was conducted without a controlled comparison against
a single agent, a conventional documentation tool, or an execution without prior specifications.
Therefore, it is not possible to isolate how much of the observed progress resulted from Reversa,
stakeholder knowledge, domain simplicity, or human decisions made during migration. The
internal confidence index was also computed from the classification produced by the pipeline
itself, not by an independent audit.

**Construct** **validity.** Metrics such as confidence distribution, gaps, and completed tasks
capture operational properties of the artifacts, but they do not directly measure factual accuracy,
utility for agents, or final migration success. In the ATM case, expert precision and utility
in downstream tasks were proposed as protocol metrics, but have not yet been measured in a
controlled way.

**External** **validity.** The analyzed case involves an educational system in a simplified banking
domain, with a single stakeholder, no production use, no preexisting tests, and a reduced scope
of COBOL modules. Therefore, the results should not be generalized automatically to industrial
legacy systems, regulated domains, larger teams, codebases with production-dependent behavior,
or projects with complex external integrations.

**Conclusion** **validity.** The Go reconstruction was partial at inventory time: 9 of 11
tasks were completed, parity with Docker was in progress, and cutover remained pending.
Consequently, the study supports only exploratory evidence of plausibility and process structuring,
not conclusive evidence of final parity, cost reduction, improved agent performance, or superiority
over alternatives.





### **8 Conclusion**


Legacy systems concentrate operational knowledge that frequently does not exist as explicit
specification. At the same time, coding agents depend on context, correctness criteria, and
behavioral contracts to perform maintenance, migration, or evolution with lower risk. This
combination creates a practical gap: before automating changes in legacy systems, it is necessary
to recover and organize operational knowledge in a traceable and reviewable way.

This paper presented Reversa, a reverse documentation engineering framework for transforming legacy software into traceable operational specifications for AI agents. The proposal combines
an installable CLI, support for multiple agent engines, specialized agentic teams, artifacts under
`_reversa_sdd/`, SHA-256 manifest-based preservation, and an explicit model of confidence,

inference, and gaps. We also reported an exploratory case study on migrating an ATM from
COBOL to Go, in which the pipeline produced specifications, gaps, a confidence report, parity
scenarios, and a reconstruction plan. Final parity and cutover were not completed in this version
of the study. The central contribution is not to generate more documentation, but to reposition
recovered documentation as an operational contract for agents that will act on the system.


13

The paper makes five contributions. First, we define reverse documentation engineering in
the context of legacy systems and AI agents. Second, we describe Reversa as a multi-agent
framework for converting existing code into operational specifications. Third, we present a
confidence and gaps model to prevent fragile inferences from being treated as facts. Fourth, we
detail an architecture that is portable across engines and preserves the legacy project. Fifth, we
propose an evaluation protocol and instantiate it in an exploratory COBOL–Go case study.

The main limitation of this version is the absence of broad empirical validation. Therefore,
Reversa should be interpreted as a framework with first exploratory evidence, not as conclusive
evidence of superiority over alternative approaches. Next steps are to execute additional case
studies in legacy projects, evaluate the artifacts with experts, compare the framework against
single-agent and conventional-documentation baselines, measure utility in downstream tasks, and
refine the metrics for coverage, traceability, confidence, and cost.

As future work, we plan to extend the initial study to legacy projects across different domains,
languages, and degrees of prior documentation. This extension should include auditable artifact
packages, independent artifact review, controlled comparison with baselines, downstream tasks
executed by coding agents, and analysis of the cost of maintaining specifications over new changes.
The goal is to transform the proposal presented here into systematic evidence about the role of
reverse documentation engineering in AI-agent-assisted maintenance, migration, and evolution.





### **Generative AI Use Statement**


The author conducted the research and wrote the manuscript. During the preparation of this study,
however, the author used Grammarly tools to improve textual agreement and OpenAI/Codex
to support text structuring and translation into English. After using these tools/services, the
author reviewed and edited the content as needed and takes full responsibility for the content of
the publication.
