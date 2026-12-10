# **2 Background and Related Work**

### **2 Background and Related Work**

This section positions Reversa across four research lines: reverse engineering and program
comprehension; repository documentation and summarization with LLMs; requirements and
specification generation; and LLM-based software agents. The synthesis of these lines shows
that the central problem is not the absence of techniques for understanding software, generating
documentation, or executing tasks with agents, but the lack of a systematic bridge between
legacy systems without explicit specifications and traceable operational specifications for coding
agents.


**2.1** **Reverse** **engineering** **and** **program** **comprehension**


Reversa builds on recent reverse-engineering, architecture-description, and modernization work
that treats existing systems as evidence sources for reconstructing structure, behavior, and
modernization options. Program metamodels and intermediate representations remain important
for classifying and extending reverse-engineering tools [35]. Model-driven reverse engineering
for legacy information systems and contemporary modernization studies reinforce the need
to preserve domain knowledge while changing technology platforms [27, 2, 25]. This framing
delimits the proposal of this paper: Reversa does not automatically recompile, restructure, or
modernize the system; it derives technical documentation and operational specifications from
existing evidence.

Recent empirical work on architecture practice shows that software architecture activities
remain difficult across requirements, design, construction, testing, and maintenance, with recurring
challenges around knowledge management, documentation, tooling, and process [31]. This view is
compatible with the Reversa hypothesis: before delegating maintenance, migration, or evolution
to AI agents, operational knowledge about the system must be reconstructed. Reversa aligns
with this modern reverse-engineering and modernization tradition, but changes the primary
consumer of the artifact: from humans and analysis tools to coding agents that need actionable,
traceable, and reviewable contracts.


**2.2** **Repository** **documentation** **and** **summarization** **with** **LLMs**


Recent work shows that LLMs can support documentation and comprehension at repository
level. RepoAgent proposes a framework to generate, maintain, and update repository-level code
documentation [22]. Hierarchical summarization approaches also explore summaries at multiple
levels, aggregating information from functions, files, and packages to support comprehension
of business applications [8]. Work on LLM-generated documentation for legacy modernization
explicitly studies legacy languages and highlights both the promise of generated comments and
the need for better evaluation metrics [9]. Knowledge-graph and benchmark-oriented work further
indicates that repository-level context is becoming a first-class object for code generation and
evaluation [3, 39]. These works are close to Reversa because they treat the repository as the unit
of analysis, not only isolated functions.

However, generated documentation is not automatically safe as a basis for agents. Macke
and Doyle empirically show that incorrect documentation can harm LLM code understanding,
while missing or incomplete documentation does not necessarily produce the same type of harm

[23]. This result supports a central Reversa decision: documentary claims should carry explicit
confidence levels and gaps, rather than presenting fragile inferences as facts. Thus, the goal of
Reversa is not only to produce explanatory text, but to organize reverse documentation as an
operational specification that is traceable to code and suitable for human validation.


3

**2.3** **Requirements** **and** **specification** **generation** **with** **LLMs**


Another line close to Reversa investigates requirements and specification generation with LLMs.
Xie et al. evaluate LLMs for generating software specifications from comments or documentation,
comparing multiple models with traditional approaches and analyzing failure cases [37]. Krishna
et al. evaluate GPT-4 and CodeLlama for generating, validating, and correcting software
requirements specification documents [18]. ReqInOne, in turn, proposes a modular agent for
converting natural language into structured SRS artifacts through stages such as summarization,
extraction, and requirements classification [42]. Adjacent requirements-engineering work explores
generative AI, retrieval-augmented generation, use-case model generation, and cause-effect graph
generation as mechanisms to improve requirements and test-related artifacts [1, 24, 11, 17].

These works demonstrate that LLMs can produce useful specification artifacts, but they differ
from Reversa in two aspects. First, many start from requirements, comments, or documentation
that are already available, while Reversa starts from existing systems in which operational
knowledge may be only implicit in code, data, and implementation conventions. Second, specification in Reversa is oriented toward use by coding agents, with traceability, confidence, and
explicit gaps as part of the contract. Formal-specification and assertion-generation works such
as AutoReSpec, KerSpecGen, and RAG-driven assertion generation reinforce the relevance of
verifiable specifications and validation feedback [5, 34, 21], but have a more localized or specialized
scope than reverse documentation engineering for whole legacy systems.


**2.4** **Software** **agents** **and** **multi-agent** **workflows**


LLM-based agents are already an active front in software engineering. Recent surveys map
hundreds of works on LLMs for SE and LLM-based agents, covering tasks such as code generation,
testing, debugging, maintenance, tool use, and interaction with external environments [41, 12,
13, 29, 20]. Work on code models, program synthesis, code-generation challenges, reasoning and
planning, agent training, and practical prompting further shows that the agentic SE landscape is
broadening beyond single-turn code completion [7, 4, 33, 10, 32, 36]. SWE-bench shows that real
maintenance problems extracted from issues and pull requests require repository comprehension,
coordination across files, and validation through tests [15]. SWE-agent, in turn, demonstrates
that agent-computer interfaces influence the performance of agents that navigate, edit, and test
repositories [38]. Recent evaluation work also stresses that agentic AI for software engineering
needs reproducible, explainable, and effective evaluation settings [19]; broader accounts of LLMs
in software engineering and acquisition reinforce the need to connect automation with governance,
evidence, and process constraints [40, 28, 16].

These works establish the downstream consumer of Reversa: agents that act on real code.
However, they usually assume that the task, context, and correctness criteria are already available.
Reversa proposes an earlier or complementary layer: transforming implicit legacy knowledge into
operational specifications that can guide those agents before maintenance, migration, or evolution
is executed. Multi-agent works such as ChatDev show that role decomposition and communication
between agents can structure development workflows [26]; in Reversa, this decomposition is
applied to another life-cycle phase, involving system mapping, technical analysis, rule extraction,
architectural synthesis, specification writing, and confidence review.


**2.5** **Positioning** **synthesis**


The literature covers important parts of the problem: reverse engineering provides the basis
for recovering knowledge from existing systems; documentation and summarization with LLMs
show how to produce repository-level explanations; requirements and specification generation
explores formal or semi-formal artifacts; and software agents demonstrate execution of real tasks
in repositories. Even so, the intersection of these fronts remains underconsolidated: converting


4

**Work** **line** **Main** **focus** **Typical** **consumer** **Reversa** **position**



Classical reverse engineering



Classical reverse en- Recover components, re- Engineers, architects, Uses the conceptual bagineering lationships, abstractions, and analysis tools. sis, but directs the out
and design. put to coding agents.

Repository documen- Generate and maintain Human developers and Requires traceability,
tation with LLMs explanations at code and technical documenta- confidence, and gaps



Recover components, relationships, abstractions,
and design.

Generate and maintain
explanations at code and
repository level.

Produce SRS, formal
contracts, or semiformal specifications.



Engineers, architects,
and analysis tools.



Repository documen- Generate and maintain Human developers and Requires traceability,
tation with LLMs explanations at code and technical documenta- confidence, and gaps

repository level. tion. for operational use.

Requirements and Produce SRS, formal Analysts, verifiers, and Uses the legacy system
specification genera- contracts, or semi- requirements pipelines. as the primary source,
tion formal specifications. not only requirements



Human developers and
technical documentation.

Analysts, verifiers, and
requirements pipelines.



Requirements and Produce SRS, formal Analysts, verifiers, and Uses the legacy system
specification genera- contracts, or semi- requirements pipelines. as the primary source,
tion formal specifications. not only requirements

or comments.
Software agents Execute maintenance, Repositories with de- Provides an earlier
testing, debugging, and fined tasks and correct- layer of operational
development tasks. ness criteria. contracts for these



Repositories with defined tasks and correctness criteria.



Provides an earlier
layer of operational
contracts for these
agents.



Table 1: Comparison between related-work lines and the positioning of Reversa.


legacy software without explicit specifications into traceable operational contracts, marked by
confidence and gaps, to guide coding agents.

Reversa occupies this intersection. Its contribution is not to replace classical reverse engineering, automatic documentation, SRS generation, or coding agents, but to connect them through
a reverse documentation engineering pipeline. This pipeline treats legacy code as a source of
evidence, produces operational specifications as an intermediate artifact, and preserves human
validation as an explicit part of the process.
