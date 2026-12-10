# AgentModernize: Preserving Business Logic in Legacy Modernization with Multi-Agent LLMs and Behavioral Specification Graphs

# AgentModernize: Preserving Business Logic in Legacy Modernization with Multi-Agent LLMs and Behavioral Specification Graphs

Sheikh Nazib Ahmed
University of Texas at Arlington

Arlington, TX, USA
sxa5256@mavs.uta.edu

_**Abstract**_ **—Legacy** **modernization** **breaks** **business** **logic** **more**
**often** **than** **most** **teams** **expect.** **Most** **tools** **and** **LLM-based**
**approaches** **treat** **modernization** **as** **syntax** **translation:** **convert**
**COBOL** **to** **Java,** **swap** **PL/SQL** **for** **Python,** **ship** **it.** **Implicit**
**rules, edge-case handling, and cross-module constraints that keep**
**production** **systems** **running** **are** **lost,** **and** **nobody** **notices** **until**
**something** **fails** **in** **production.**

**We** **present** _**AgentModernize**_ **,** **a** **multi-agent** **framework** **that**
**treats** **modernization** **as** **a** **behavioral** **preservation** **problem.** **Four**
**agents** **handle** **extraction,** **specification,** **code** **generation,** **and** **val-**
**idation.** **The** **key** **intermediate** **artifact,** **a** _**Behavioral**_ _**Specification**_
_**Graph**_ _**(BSG)**_ **,** **forces** **extracted** **business** **logic** **to** **be** **explicit** **and**
**inspectable** **before** **any** **code** **is** **generated.**

**We evaluated on LegacyModernize-8, eight synthetic scenarios**
**spanning** **telecom** **and** **banking,** **under** **a** **fair** **protocol** **where** **each**
**method’s** **tests** **are** **generated** **from** **its** **own** **API** **surface** **(3** **trials,**
**temperature 0.0). With GPT-4o-mini, AgentModernize with feed-**
**back achieves 23.0% mean BER (non-zero on 5/8 scenarios, up to**
**53.3%),** **while** **AgentModernize** **without** **feedback** **reaches** **23.8%.**
**SP-LLM** **scores** **12.4%** **(non-zero** **on** **2/8)** **and** **CoT-LLM** **4.5%**
**(2/8).** **No** **single** **method** **dominates** **all** **scenarios.** **The** **feedback**
**loop** **is** **decisive** **for** **scenarios** **requiring** **iterative** **correction** **(S4,**
**S6,** **S7)** **but** **can** **regress** **code** **in** **others** **(S2,** **S8).** **The** **BSG**
**captures** **92.3%** **of** **gold-standard** **rules** **with** **90.2%** **precision;** **the**
**bottleneck is code generation, not extraction. A cross-model study**
**(GPT-4o, GPT-5.3-codex) reveals the pipeline’s benefit is inversely**
**correlated with model capability: stronger models achieve higher**
**BER** **with** **single-prompt** **methods** **than** **with** **the** **pipeline.** **For**
**regulated** **industries,** **the** **pipeline’s** **traceable** **artifacts** **(business**
**rule** **inventory,** **BSG,** **equivalence** **reports)** **provide** **an** **audit** **trail**
**that** **no** **single-prompt** **approach** **can** **match.**

_**Index Terms**_ **—legacy modernization, multi-agent systems, large**
**language** **models,** **business** **logic** **preservation,** **behavioral** **equiva-**
**lence,** **software** **engineering**

I. INTRODUCTION

Telecommunications carriers, financial institutions, and
healthcare providers run their core operations on systems built
twenty or thirty years ago. COBOL batch jobs process billing.
PL/SQL procedures enforce contract logic. Shell scripts orchestrate provisioning workflows. These systems work, and
the business rules encoded in them have been refined through
years of production experience, bug fixes, and regulatory
adaptation [1]. They are also expensive to maintain, difficult

Marnim Galib
University of Texas at Arlington

Arlington, TX, USA
marnim.galib@uta.edu

to integrate with modern platforms, and increasingly fragile as
the engineers who wrote them retire [2].

Modernization is the standard response, but most modernization efforts destroy the thing they should preserve: behavioral semantics. Business rules in legacy systems are rarely
documented; they live in control flow patterns, conditional
branches, exception handlers, and configuration files [3]. A
line-by-line COBOL-to-Java translation can compile and run
yet silently break edge-case handling, alter validation logic,
or drop constraints that were never written down [4]. We saw
this firsthand in a telecom provisioning workflow where a
syntactically correct translation passed compilation but silently
dropped a suspended-account exemption that had been in
production for fifteen years. The system looked modern and
behaved differently.

Large Language Models can parse legacy code, reason about
intent, and generate modern equivalents [5], [6], but prompting
one to “convert this legacy code to a modern API” is brittle.
Context windows cannot hold an entire legacy codebase; a
single generation pass provides no way to verify behavior was
preserved; and a monolithic prompt conflates understanding,
specification, transformation, and validation, tasks that benefit
from separation [7].

Our approach, _AgentModernize_, decomposes legacy modernization into four agent-handled phases:

1) A **Legacy** **Analyzer** that extracts both explicit and
implicit business rules, along with control flows and
operational constraints, from legacy artifacts.
2) A **Specification** **Generator** that encodes the extracted
logic into _Behavioral_ _Specification_ _Graphs_ _(BSGs)_, a
structured intermediate representation with preconditions, postconditions, and invariants.
3) A **Modernization** **Transformer** that generates modern
service implementations from the BSG, preserving behavioral contracts.
4) An **Equivalence** **Validator** that checks the generated
code against the BSG through automated test generation
and differential trace analysis, feeding failures back for
iterative correction.

The BSG acts as a “glass box” between legacy understanding and modern generation: extracted business logic is
explicit and inspectable before any code is written. When the
Validator detects a behavioral divergence, it triggers a targeted
correction loop rather than a full re-generation. As our ablation
shows (Table VI), the multi-agent decomposition consistently
outperforms single-prompt baselines, and the feedback loop
adds value on scenarios with localized, correctable errors.

We evaluate on LegacyModernize-8, a benchmark of eight
synthetic scenarios covering telecom and banking modernization, measuring behavioral equivalence rate and business
rule preservation against single-prompt and chain-of-thought
LLM baselines. With GPT-4o-mini, AgentModernize achieves
23.0% mean BER with feedback and 23.8% without, compared
to 12.4% for SP-LLM and 4.5% for CoT-LLM. No method
dominates all scenarios; the feedback loop helps on some and
regresses others, a nuance prior single-pass evaluations would
miss.

_A._ _Contributions_

Our contributions are:

_•_ A **multi-agent framework** that decomposes legacy modernization into extraction, specification, transformation,
and validation, with a feedback loop for iterative correction.

_•_ **Behavioral Specification Graphs**, an intermediate representation that captures business rules, pre/post-conditions,
data constraints, and control flow dependencies in an
inspectable, verifiable form.

_•_ An **automated** **equivalence** **checking** **approach** based
on test oracle generation from BSG specifications, combined with differential trace analysis.

_•_ An **empirical evaluation** on an eight-scenario benchmark
(including a held-out banking scenario) with ablation
and model comparison, showing that the multi-agent
pipeline with feedback achieves the highest BER on
scenarios requiring iterative correction, while revealing
that feedback can regress code in other scenarios.

II. RELATED WORK

_A._ _Legacy_ _System_ _Modernization_

Early frameworks catalogued modernization strategies ranging from wrapping to full re-engineering [1] and formalized
the process as iterative abstraction, transformation, and refinement (the horseshoe model [3]). Model-driven approaches
like MoDisco [8] formalize legacy knowledge using KDM and
ADM standards, but constructing the models requires manual
effort that often rivals the cost of the modernization itself.

Industry tools (IBM Rational Asset Analyzer, Micro Focus
Enterprise Analyzer, COBOL-to-Java transpilers) handle syntactic translation competently [9], but “compile-and-run” is
not behavioral equivalence. None of these tools verify that the
translated system _behaves_ the same as the original, and none
publish behavioral equivalence metrics we could compare
against. As Section V shows, even LLM-based approaches fail
to preserve behavior without an explicit feedback mechanism.

**Design/Workflow** **Recovery** **and** **Code** **Summarization.**
Adjacent literatures on program comprehension have long
addressed pieces of the modernization problem under different
names. Zou and Hung [26] extract workflow structure from ecommerce applications; the recent survey by Zhang et al. [25]
covers automatic source code summarization techniques that
produce natural-language descriptions of code behavior. Our
Legacy Analyzer is closest in spirit to workflow recovery, and
the BSG plays a role analogous to a structured code-level
summary. What separates AgentModernize from this line of
work is the closed loop with a code-generation and verification
stage: recovery/summarization systems traditionally stop at the
human-readable artifact, whereas the BSG must be executableenough for downstream synthesis and differential testing.

**Comparison** **to** **Established** **IRs.** The Knowledge Discovery Metamodel (KDM) [22] and Architecture-Driven Modernization (ADM) standards from OMG provide formal representations of legacy system semantics. Behavioral interface
specification languages such as JML [20] and Eiffel [21]
encode pre/post/invariants per method. BSG draws from both
but differs in three respects: it is designed for LLM-mediated
extraction with per-rule confidence scoring and source traceability; it distinguishes explicit from implicit rules (a categorization absent from KDM/JML); and it serves as an
inspectable trust boundary between LLM extraction and LLM
generation, which had no analog in pre-LLM workflows. BSG
adapts the graph-IR-with-contracts paradigm to LLM-driven
modernization rather than introducing a new representation.

_B._ _LLMs_ _for_ _Software_ _Engineering_

LLMs have shown strong results in code generation [5], bug
detection [10], code review [11], and program repair [12]. The
work most relevant to ours is Pan et al. [13], who found that
GPT-4 produces syntactically correct cross-language translations but introduces semantic bugs in complex control flows.
This is consistent with our own experiments (Section V):
single-prompt baselines compiled and ran but achieved low
BER (12.4% SP-LLM, 4.5% CoT-LLM mean) compared to
the multi-agent pipeline.

The common thread in all of these studies is that they treat
modernization as a single-pass task. One model, one prompt,
one output. No intermediate representation, no verification,
no feedback. For a self-contained utility function, that might
work. For a 280-line COBOL provisioning workflow with
thirteen interacting business rules and implicit logic buried in
exception handlers, it does not. Our results in Table III confirm
this empirically.

_C._ _Multi-Agent_ _LLM_ _Systems_

MetaGPT [14] partitions software development across architect, engineer, and tester agents. ChatDev [15] models
an entire software company through multi-agent dialogue.
AgentCoder [16] pairs a code generator with an adversarial test
generator. Self-Refine [23] and Reflexion [24] show that LLM
agents can improve their own outputs through self-generated
feedback, a principle our feedback loop shares.
