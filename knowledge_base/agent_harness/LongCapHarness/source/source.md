# LongCapHarness: Capability-Guided Auto-Harnessing for Long-Context Reasoning
Source: https://arxiv.org/abs/2611.10463
Kind: pdf
Fetched: 2026-11-29T15:33:36.412312+00:00
Tool: pdftotext
Research-Target: LongCapHarness: capability-guided auto-harnessing for long-context reasoning

                                                        LongCapHarness: Capability-Guided Auto-Harnessing
                                                                  for Long-Context Reasoning

                                                                 Tao Zhang                                                              Yuhang He*
                                                           Microsoft Research Asia                                                 Microsoft Research Asia
                                                           zhangt@microsoft.com                                                   yuhanghe@microsoft.com



                                                                Abstract                                                                              Llama: Llama-3-8B Qwen: Qwen2.5-3B
                                                                                                                         85
                                                                                                                                     Llama: LongCapHarness




                                                                                                    HELMET/RULER Score
                                             Existing methods enhancing an LLM’s long-                                               79.97 | $0.54K                           Llama: NExtLong




arXiv:2611.10463v1 [cs.CL] 7 Nov 2026
                                                                                                                                                                              70.15 | $3.7K
                                             context reasoning capability often rely on data                                         Qwen: LongCapHarness
                                                                                                                         75
                                             synthesis and follow-up LLM post-training.                                              77.91 | $0.54K

                                             However, the data synthesis strategy and the
                                                                                                                                                             Qwen: PolicyLong
                                             post-training recipes are empirically driven and                            65                                  64.10 | $1.9K
                                             computationally intensive. In this work, we pro-                                                                Qwen: NExtLong
                                                                                                                                                             62.56 | $1.9K
                                             pose a new framework, dubbed LongCapHar-                                                                        Qwen: EntropyLong
                                                                                                                         55
                                             ness, to instead harness the underlying capa-                                          Llama: RRSI              62.02 | $1.8K
                                                                                                                              ≈     39.67 | $0.33K
                                             bilities for long-context reasoning. The har-
                                                                                                                                    Qwen: RRSI
                                             nessing process recursively revises and updates                             35         38.46 | $0.33K
                                             capability primitive implementation, capability                                       1,000               2,000             3,000                4,000
                                             state and control logic through recursive self-                                                          Monetary Cost Estimate (USD)
                                             improvement on the development set. With
                                             neither data synthesis nor LLM post-training,          Figure 1: Performance superiority and cost effectiveness
                                             LongCapHarness is applied to Llama3-8B and             of LongCapHarness compared with the three recent
                                             transferred to Qwen2.5-3B. LongCapHarness              data-synthesis-based baselines and the RSI baseline.
                                             substantially outperforms recent data-synthesis-
                                             based baselines on HELMET and RULER
                                             benchmarks; its estimated development cost is          post-training recipes are empirically motivated and
                                             less than 50% of the estimated training costs of       computationally intensive. Therefore, the direction
                                             NExtLong and PolicyLong. We hope these re-             on data synthesis and LLM post-training is costly
                                             sults motivate further research into harnessing        and difficult to scale-up.
                                             the latent capabilities of LLMs to solve tasks            In this work, we propose an alternating frame-
                                             beyond their explicit training.
                                                                                                    work, dubbed LongCapHarness, that substantially
                                                                                                    outperforms data-synthesis-based methods while
                                        1    Introduction
                                                                                                    incurring much lower development cost (see Fig. 1).
                                        Existing methods for enhancing a pretrained LLMs’           LongCapHarness builds on the key observation:
                                        long-context reasoning capabilities follow the data
                                        synthesis pipeline: synthesizing a large long-                                    LLMs without prior explicit long-context
                                        context corpus, followed by post-training the LLM                                 pre-training can still show strong perfor-
                                        on the synthesized data (e.g., NExtLong (Gao et al.,                              mance on long-context benchmarks as long
                                        2025b), PolicyLong (Jia et al., 2026b), LongFil-                                  as they have been appropriately equipped
                                        ter (Deng et al., 2026), EntropyLong (Jia et al.,                                 with long-context reasoning capability.
                                        2025), LADM (Chen et al., 2025), Quest (Gao
                                        et al., 2025a), LiteLong (Jia et al., 2026a)). De-
                                                                                                       To build up such a framework, we leverage the
                                        spite the observed gains on long-context bench-
                                                                                                    latest harness engineering technologies (Chen et al.,
                                        marks such as HELMET (Yen et al., 2025) and
                                                                                                    2026; Lee et al., 2026; Lin et al., 2026; Lou et al.,
                                        LongBench-v2 (Bai et al., 2025), these methods
                                                                                                    2026; Nie et al., 2026) to design a long-context
                                        disentangle data synthesis from the follow-up LLM
                                                                                                    capability-guided auto-harnessing framework. We
                                        post-training, and the data synthesis strategies and
                                                                                                    argue that the central challenge in long-context rea-
                                            * Corresponding author.                                 soning is not merely fitting a long input within the

                                                                                                1
available context window. Solving such a task often                Our contributions are summarized as follows:
requires identifying its task structure, localizing rel-           1. We propose LongCapHarness, a novel frame-
evant evidence, selectively retaining intermediate                    work for long-context reasoning tasks with
results, and finally integrating them into a globally                 neither long-context data synthesis nor LLM
consistent answer. In a monolithic end-to-end call,                   post-training.
these operations and dependencies remain implicit,
making it hard for the model to coordinate them                    2. We demonstrate the superiority of Long-
while processing the full input at once. To address                   CapHarness in terms of performance on
this challenge, we propose a capability harness to                    benchmarks and cost effectiveness via exten-
support long-context tasks. Capability decomposi-                     sive experiments.
tion further makes this latent task structure explicit             3. We hope to motivate more research into har-
by breaking the long-context task into operations                     nessing the latent capabilities of LLMs to
with defined inputs and outputs. The harness can                      solve complex tasks that go beyond their ex-
then preserve shared state across operations and                      plicit training.
supply each model call only with the context it
needs, decoupling total input length from the con-             2     Related Work
text budget of any individual call.
                                                               Data-Synthesis-based Long-Context Reasoning.
   In LongCapHarness, we leverage a harnessing
                                                               Most recent methods on improving long-context
agent to construct reusable capability harnesses
                                                               reasoning first synthesize long-context data and
from the development set. The harness agent stud-
                                                               then use it to post-train LLMs (Jia et al., 2026b,
ies the task input to identify the required capability,
                                                               2025; Gao et al., 2025b; Chen et al., 2025; Gao
then decomposes it into capability primitives. The
                                                               et al., 2025a). These data strategies are often de-
harnessing process recursively revises and updates
                                                               veloped empirically and separately from the post-
the primitive implementation, capability state and
                                                               training recipes. This separation makes it difficult
control logic by comparing the answer generated
                                                               to determine which data properties are essential for
by running the capability harness against the refer-
                                                               long-context reasoning and how data preparation
ence answer. The final capability harness is frozen
                                                               should be aligned with post-training. For exam-
and saved to a library. At test time, an execution
                                                               ple, ProLong (Gao et al., 2025c) studies training
LLM selects and runs the appropriate capability
                                                               recipes and data mixtures, while NExtLong (Gao
harness on the held-out test set.
                                                               et al., 2025b) constructs long sequences with hard-
   We evaluate LongCapHarness on HEL-
                                                               negative distractors. EntropyLong (Jia et al., 2025)
MET (Yen et al., 2025), RULER (Hsieh et al.,
                                                               verifies useful context through predictive uncer-
2024), and LongBench-v2 (Bai et al., 2025),
                                                               tainty, and PolicyLong (Jia et al., 2026b) refreshes
using GPT-5.6-Sol (OpenAI, 2026) for harness
                                                               data using the evolving model. LongCapHarness
development and Llama3-8B (Meta, 2024) for
                                                               instead proposes an alternating direction with nei-
execution before transferring the harness to
                                                               ther data synthesis nor LLM post-training. Benefit-
Qwen2.5-3B (Qwen et al., 2024). On HELMET
                                                               ing from its carefully designed capability harness-
and RULER, it outperforms the corresponding
                                                               ing framewor, LongCapHarness exhibits both per-
model-training baselines (Gao et al., 2025b; Jia
                                                               formance superiority and cost effectiveness com-
et al., 2026b) and RRSI (Xia et al., 2026) with both
                                                               pared with these data-synthesis-based methods.
execution models. On LongBench-v2, Qwen2.5-
3B with the harness surpasses PolicyLong (Jia                  Model–program computation and semantic op-
et al., 2026b) on the Medium subset but trails it on           erators. Model–program systems combine struc-
the Long subset.                                               tured computation with learned semantic opera-
   Estimated development API costs are lower than              tions. SUQL (Liu et al., 2024) extends SQL with
the estimated training costs of NExtLong and Poli-             free-text question answering and summarization,
cyLong, but higher than RRSI development costs.                while LOTUS (Patel et al., 2025) provides opti-
At inference, LongCapHarness uses substantially                mized semantic operators for filtering, joining, ag-
fewer output tokens than RRSI; estimated costs                 gregation, and ranking. LongCapHarness uses task
are comparable with Llama but higher with Qwen,                capabilities to guide how computational inputs are
where increased input-token use offsets the output             recovered from long documents and composed into
savings.                                                       executable workflows.

                                                           2
Agent and harness design. Automated agent de-            Reranking Capability Harness                               Answer

sign improves model-based systems by searching                            Relevance Judgement
                                                             input: prompt                                           LLM
                                                             impl.: LLM     O
and refining external execution logic. ADAS (Hu              output: scores                    Ordering
                                                                                  input: scores
et al., 2024) searches over code-defined agents us-                  I
                                                                               I impl.: code/LLM
                                                                                  output: top-1   O
ing past designs and evaluations. AFlow (Zhang
et al., 2024) optimizes workflows through Monte                                        Harnessing with                 Cap. Harness
                                                                                                                  Save Cap.
                                                                                              RSI
Carlo Tree Search and execution feedback, andDevelopment Harnessing Agent                                              Library
                                                                                                                   Harness
                                                    Set
AutoHarness (Lou et al., 2026) synthesizes har-                              Primitive Impl.
                                                                                                      No
nesses and policies from game-environment feed-                          Development Set                      Test Set Question
                                                                                                 Harnessed
back. LongCapHarness adds explicit capability                                      RSI             Answer
                                                      Question
contracts to guide the construction and refinement    Figure Capability
                                                                3:StateCapability Illustration:                    Yes
                                                                                                Control we use the Rerank-
                                                      ing  Capability        as  an    example.  Logic It is divided into Rel-
of representations, operators, and model calls for
long-context reasoning.                               evance Judgement             andAnswer
                                                                            Reference     Ordering capability primitives
                                                                                 with sequential      control reference/harness
                                                                                       harnessing pipeline     logic. The auto-harnessing
                                                                                                                                answer compare on
                                                                                 development set with recursive self-improvement (RSI)
3    LongCapHarness Introduction                                                 implements the two capability primitives, and finally re-
                                                                                 turns the Reranking Capability Harness which is saved
                                                                                 in the capability library.
 Development         Test                    Task Output
     Set             Set
                                                  LLM                            3.1    Capability in LongCapHarness
                                                        No Data Synthesis        A capability C in LongCapHarness is defined as an
                                                        No LLM Post-train
                                                                                 essential abstract transformation from the an input
 Capability Auto-Harnessing
               •   cap. decomposition                   Capability Harness
                                                                                 I to an output O,
               •   cap. primitive impl.                      Library
               •   cap. state
               •   ……                                                                              O “ CpIq,         I‰O                     (1)
                                 LongCapHarness
                                                                                    The capability in Eqn. (1) abstracts the trans-
Figure 2: LongCapHarness uses recursive self-                                    formation and is independent of a particular Q&A
improvement (RSI) on the development set to construct                            pair. Two Q&A pairs can share the same capabil-
and refine reusable capability harnesses. The resulting                          ity if they require the same transformation. For
library is used at test time to assist an LLM execution on                       each capability, LongCapHarness constructs its
long-context tasks. LongCapHarness requires neither                              corresponding capability harness: the peripheral
data synthesis nor LLM post-training.
                                                                                 concrete, executable workflow that specifies how to
                                                                                 perform that transformation. We define the harness
   LongCapHarness starts with a development set                                  as follows,
of task inputs and corresponding reference answers.
The harnessing agent (in our case, we adopt GPT-                                                        A Ð HC pQq                           (2)
5.6-Sol (OpenAI)) studies the task, identifies the
required capability, and further decomposes it into                              where HC implements the harness for capability
capability primitives (Sec. 3.1). The harnessing                                 C. It usually includes the code, prompt templates,
agent recursively revises and updates the primitive                              and execution rules needed to produce the answer.
implementation, capability state and control logic                               To construct a capability harness, the harnessing
in recursive self-improvement (RSI) (Sec. 3.2). Af-                              agent decomposes the capability C into multiple
ter the harnessing procedure, we freeze all capabil-                             capability primitives. Each primitive CPi abstracts
ity harnesses and save them to the capability har-                               a sub-transform and specifies its input Ii and output
ness library. Each capability harness in the library                             Oi :
is associated with a brief text description showing
the capability summary, input and output informa-                                      C :“ tCP1 , ¨ ¨ ¨ , CPm u;     Oi Ð CPi pIi q         (3)
tion. During test-time task execution, the capability
harness library is selectively loaded and reused to                              where i P Z` and i ď m. The input to a capa-
complete the task in the test set (Sec. 3.3). The                                bility primitive may include the original question,
whole capability auto-harnessing pipeline is shown                               selected task records, or outputs from earlier prim-
in Fig. 2.                                                                       itives; its output may be an intermediate result or

                                                                             3
                                                                                                                                         Save Cap.
part of the final answer. The capability harness-                            Development     Harnessing Agent
                                                                                                                                          Harness
                                                                                 Set
ing in Eqn. (2) then becomes capability primitive                                                         Primitive Impl.
                                                                                                                                No
harnessing and the control logic F harnessing,
                                                                                                                             Harnessed
                                                                                                               RSI            Answer
                                                                                    Question Capability
                  A Ð F ptHCPi pIi qum
                                     i“1 q                         (4)                         State                        Control
                                                                                                                                          Yes
                                                                                                                             Logic
   We use the Reranking Capability, which has                                                            Reference Answer
been extracted by LongCapHarness, to illustrate                                            harnessing pipeline      reference/harness answer compare
        Reranking Capability Harness                           Answer
our capability       design in Fig. 3. Based on the                 de-
velopmentinput:
             set,    theRelevance
                  prompt
                                  Judgement
                           auto-harnessing                      LLM
                                                      process identi-         Figure 4: Harnessing Illustration: given the input ques-
           impl.: LLM     O
fies the output:
         Reranking scores Capability           and decomposes it
                                             Ordering                         tion, the harnessing agent recursively revise and update
                                input: scores
                             I impl.: code/LLM
into RelevanceI Judgement primitive                    and Ordering           the primitive implementation, control logic and capa-
                                output: top-1   O
                                                                              bility state until the answer by executing the capability
with sequential control logic. The auto-harnessing
                                     Harnessing with                          harness is close enough to the reference answer.
implements the two capability               RSI
                                                 primitives andCap.re- Harness
                                                                  Library
cursively improves their harness through recursive
self-improvement. The resulting Reranking Capa- ing and sorting operations; LLM implementation is
bility Harness isDevelopment
                         saved into  Set capability Test  library   for
                                                              Set Question    suitable when the capability primitive’s input and
potential use on the held-out test set.                                       output can be represented by text. The harnessing
                                                                              agent then just requires to specify the text to supply,
3.2 Harnessing Process in LongCapHarness                                      a prompt template and the response format.
The harnessing agent takes each Q&A pair in the                                  In Control Logic, the harnessing agent writes the
development set as input. By studying the task de- corresponding control logic to combine the capa-
scription from the input question, the harness agent                          bility primitive implementations into a capability
identifies the task’s input and output and decides to                         harness. The control logic orchestrates the capa-
propose a new capability (see Eqn. (1)) or leverage                           bility primitive operations execution, manage the
an existing capability to address the question. Once                          input/output in-between and further decides the
the required capability is decided, the harnessing                            execution stop condition. The capability primitive
agent tries to decompose it into capability prim- operations execution governed by control logic gen-
itives (see Eqn. (3)) and identify corresponding                              erates the capability harness guided answer for the
the control logic governing those primitives. The                             given input question. Comparing it with the refer-
harnessing agent then implements each capability                              ence answer provides important signal to improve
primitive so that each primitive becomes an exe- the capability harness.
cutable operation. Executing those capability prim-                              In Capability State, the reusable protocol within
itives with the governing control logic provides us                           a capability is treated as the capability state. It de-
with capability harness execution generated answer. fines how each new input question is converted into
We compare it with the reference answer to con- a format that is directly usable by capability primi-
tinue to revise and improve the capability harness.                           tives, what intermediate primitive output needs to
   In LongCapHarness, we adopt recursive self- be retained to derive the final answer. It is worth
improvement (RSI (Xia et al., 2026; Chen et al., noting that capability state is agnostic to the ac-
2026; Lee et al., 2026; Lin et al., 2026; Lou et al., tual input from the development set. The per-input
2026; Nie et al., 2026)) to continually improve the                           runtime state such as the actual question and inter-
capability harness. The RSI loop iteratively revises                          mediate results for one input is created fresh during
the primitive implementations, their control logic, each run and thus does not count as capability state.
and the capability state to improve the capability                               In summary, primitive implementations compute
harness.                                                                      results, while control logic schedules and combines
   In Primitive Implementation, the harnessing                                those results. The capability state provides the
agent implements a capability primitive via either                            shared workspace that allows these components to
code or an LLM call, depending on the exact prim- exchange outputs without losing the source iden-
itive as well as its input and output requirement. tity. As shown in Fig. 4, during the capability har-
Code implementation is usually adopted where the                              nessing with RSI, the harnessing agent recursively
primitive execution rules are explicit and without                            revises and updates primitive implementation, con-
ambiguity, such as assignment, occurrences count- trol logic and capability state until the difference

                                                                         4
between the answer generated by running the capa-               We construct the development set based on the
bility and the reference answer is small enough (the         principle of exposing harness development to each
stop condition is decided by the harnessing agent).          evaluated task type while testing reuse on unseen
The resulting capability harness, including primi-           inputs. The resulting split contains 2,242 develop-
tive implementation, control logic and capability            ment examples and 59,826 held-out test examples,
state, is frozen and saved to the capability library.        with no overlap between the two sets. Appendix C
Each capability harness is associated with a text            details the development set and test set for each
description summarizing the capability, input and            benchmarks.
output information, this text description is used
                                                             Models and baselines. We select Llama3-
during the test-time task execution to select the
                                                             8B (Meta, 2024) and Qwen2.5-3B (Qwen et al.,
appropriate capability harness to execute the task.
                                                             2024) as execution models for LongCapHarness
3.3    Test-Time Task Execution                              and RRSI (Xia et al., 2026). We compare Long-
                                                             CapHarness and RRSI results against the base mod-
With the capability harness library obtained in              els and their respective 128K context-extension
Sec. 3.2, we execute the task in the held-out test           variants from NExtLong (Gao et al., 2025b) and
set. Given the question from one Q&A pair in                 PolicyLong (Jia et al., 2026b). We also include
the test set, the task execution LLM (we adopt               EntropyLong, using the Llama results from En-
Llama3-8B (Meta, 2024) and Qwen2.5-3B (Qwen                  tropyLong paper (Jia et al., 2025) and the Qwen re-
et al., 2024)) first selects the capability harness          sults from the PolicyLong paper (Jia et al., 2026b),
entry by comparing the capability harness text de-           averaged across 8K–128K. During development,
scription with the question. After selection, the run-       both LongCapHarness and RRSI use GPT-5.6-Sol
time loads the selected harness’s code, prompt tem-          as the developer model and Llama3-8B for candi-
plates, and execution rules, and passes the question         date execution. In RRSI, GPT-5.6-Sol serves as the
together with its source text and task information as        proposer, selector, critic, and pruner.
input to the workflow. The harness is executed as
a program, where its control logic initializes fresh         Harnessed primitives. LongCapHarness for
per-input state and schedules the capability primi-          HELMET and RULER uses keyword matching,
tives. For each LLM-based primitive, the harness             lookup, relation following, state tracking, count-
constructs a bounded prompt from that primitive’s            ing, ordering, relevance judgement, rule inference,
template, the question or relevant question fields,          classification, evidence selection, and evidence in-
and the passages or intermediate results needed for          tegration. Appendix A details the capability de-
the operation. Code-based primitives operate di-             compositions, task mappings, and each primitive’s
rectly on the stored records and intermediate results.       specification, inputs, and outputs.
The harness retains these results outside the LLM
                                                             Metrics and aggregation. We report task scores
context and supplies them to subsequent primitives
                                                             on a 0–100 scale (the accuracy rate Ò). Metrics in-
until the workflow produces the final answer.
                                                             clude substring exact match for RAG, exact match
4     Experiments                                            for ICL and InfiniteBench Choice, NDCG@10 for
                                                             reranking, and the designated recall or QA metric
We aim to answer four main questions: Q1: How                for RULER. InfiniteBench QA and NarrativeQA
well does LongCapHarness perform, and what ex-               use ROUGE-L F1. Category scores average each
plains its strengths and limitations? Q2: Does               task across input lengths, then average the tasks
LongCapHarness generalize across different LLM               within the category.
execution models? Q3: How does capability primi-
tive RSI affect task performance? Q4: How cost-              4.2     Main Results
effective is LongCapHarness?                                 4.2.1    Comparison of the Three Approaches
                                                             Table 1 compares LongCapHarness with base mod-
4.1    Experimental Setup                                    els, model-training methods, and RRSI. Long-
Benchmarks. We use HELMET (Yen et al.,                       CapHarness achieves the highest aggregate score
2025), RULER (Hsieh et al., 2024) and LongBench-             among the evaluated methods for both execution
v2 (Bai et al., 2025) to evaluate LongCapHarness             models. With Llama3-8B, LongCapHarness out-
under different context lengths.                             performs the base model, NExtLong, and RRSI by

                                                         5
Table 1: Main results on HELMET and RULER. We compare LongCapHarness, RRSI, and model-training
methods with Llama3-8B and Qwen2.5-3B. Bold indicates the highest score among all methods. Dashes indicate
that no harness was used or that results were unavailable.

Model                           Harness        Context Avg H-Avg Recall RAG ICL Rank LongQA RULER
Zero-shot
Llama3-8B                       –                 8K 15.14 12.48 18.00 12.68 13.60 7.74   10.38 17.80
Qwen2.5-3B                      –                32K 61.91 49.01      –     –     –     –     – 74.81
Data Synthesis + LLM Post-training
Llama3-8B-NExtLong-128K         –               128K 70.15 58.80 82.56 60.91 81.76 31.47  37.30 81.50
Llama3-8B-EntropyLong-128K –                    128K     –     –      –     –     –     –     – 87.37
Qwen2.5-3B-NExtLong-128K        –               128K 62.56 50.26      –     –     –     –     – 74.87
Qwen2.5-3B-EntropyLong-128K –                   128K 62.02 49.11      –     –     –     –     – 74.93
Qwen2.5-3B-PolicyLong-128K –                    128K 64.10 51.53      –     –     –     –     – 76.67
RSI
Llama3-8B                                        8K 39.67 46.02 28.19 64.63 83.45 22.18   31.65 33.32
                                RRSI
Qwen2.5-3B                                       32K 38.46 44.83 39.11 56.88 79.47 21.15  27.55 32.09
Ours
Llama3-8B                                        8K 79.32 64.01 100.00 59.70 83.85 39.67  36.84 94.62
                                LongCapHarness
Qwen2.5-3B                                       32K 78.73 63.18 100.00 56.33 76.84 56.28 26.45 94.28


                                                                                           LongCapHarness        RRSI
64.18, 9.17, and 39.65 points. With Qwen2.5-3B, it
outperforms the base model, PolicyLong, and RRSI                                        Llama-3-8B          Qwen2.5-3B

by 16.82, 14.63, and 40.27 points. These results
demonstrate the effectiveness of LongCapHarness                                     Recall                                 RAG
                                                                   100
on the evaluated long-context benchmarks.
   RRSI, however, falls below NExtLong by 30.48            Score    50

points with Llama and below PolicyLong by 25.64
points with Qwen. Inspection of RRSI’s interme-                     0
                                                                         8K   16K    32K     64K   128K     8K     16K     32K       64K   128K
diate development code shows repeated attempts                                       ICL                                 Reranking
to address context overflow through token limits                   100

and character-based chunking. Within the available
development rounds, these revisions approach task          Score    50

solving primarily through the physical organiza-
                                                                    0
tion of the input and organize operators around it.                      8K   16K    32K     64K   128K     8K     16K     32K       64K   128K

In contrast, LongCapHarness starts from the log-                                    LongQA                               RULER
                                                                   100
ical organization of task-solving operations. Q1
Strength: The capability- decomposition require-
                                                           Score    50
ments make these operations and their dependen-
cies explicit, guiding RSI to optimize over the                     0
                                                                         8K   16K 32K 64K          128K     8K     16K 32K 64K             128K
task’s computational structure.                                                  Input length                         Input length

   We next examine the task categories to under-          Figure 5: Helmet and Ruler category scores across input
stand where this approach yields the gains and            lengths with Llama3-8B and Qwen2.5-3B.
where its benefits remain limited.
   The largest gain appears in Recall, where Long-        Strength: These gains stem from the fact that the
CapHarness achieves 100.00 with both execution            underlying primitives have explicit rules that code
models, outperforming RRSI by 71.81 points with           can execute across longer inputs, without requir-
Llama and 60.89 points with Qwen, and NExtLong            ing the model to maintain the complete task state
by 17.44 points. Figure 5 shows that this perfor-         in its context. For example, Recall uses keyword
mance persists across the evaluated 8K–128K input         matching and lookup, while most RULER tasks
lengths. The advantage extends to RULER, where            use relation following, state tracking, and counting.
LongCapHarness achieves 94.62 with Llama and                 The improvements are not limited to tasks that
94.28 with Qwen, outperforming RRSI by 61.30              code can solve directly. On reranking, Long-
and 62.19 points and the corresponding context-           CapHarness outperforms RRSI by 17.49 points
extension models by 13.12 and 17.61 points. Q1            with Llama and 35.13 points with Qwen; Llama

                                                      6
Table 2: LongBench-v2 score with Qwen2.5-3B.                Table 3: RSI trajectory of HELMET reranking capa-
Medium and Long denote input lengths of 32K–128K            bility primitives. Bold indicates the highest displayed
and 128K–2M tokens. Published baseline scores are           score in each column.
post-training results from (Jia et al., 2026b).
                                                            Version               8K 16K 32K 64K 128K Mean
Method                     Medium               Long        Initial code-based implementation (both models)
Base                          21.50            20.60        V0: BM25 + sort      53.26 45.44 39.52 34.66 28.85 40.35
NExtLong                      23.70            26.90         Llama3-8B
EntropyLong                   24.20            28.70        V1: LLM scoring + 65.51 51.88 36.50 22.95 17.89 38.95
PolicyLong                    27.10            31.50        sort
LongCapHarness                34.47            27.85        V2: Comparison + 57.79 47.48 36.70 30.85 25.51 39.67
                                                            merge
                                                             Qwen2.5-3B
also exceeds NExtLong by 8.20 points. Q1                    V1: LLM scoring + 68.14 55.13 37.06 25.12 17.08 40.50
Strength: The harness combines model-based rel-             sort
                                                            V2: Comparison + 71.76 64.48 55.50 45.85 43.83 56.28
evance judgement with code-controlled ordering,             merge
leaving semantic judgements as a limiting factor.
Section 4.2.3 examines the effects of different prim-
itive implementations.                                      the new model’s judgements, leading to task-level
   The performance gap is smaller and less consis-          differences: reranking improves by 16.61 points
tent on ICL, RAG, and LongQA. On ICL, Long-                 with Qwen, while LongQA decreases by 10.39
CapHarness exceeds RRSI by 0.40 points with                 points. Q2 Answer: Cross-model generalization is
Llama and falls below it by 2.63 points with Qwen.          strong for the code-based components of capability
On RAG, it trails RRSI by 4.93 and 0.55 points,             harnesses, while semantic components depend on
respectively. On LongQA, Llama improves over                the execution model’s capabilities.
RRSI by 5.19 points but remains 0.46 points be-
                                                            4.2.3 Capability Primitive Evolution
low NExtLong, while Qwen falls below RRSI by
1.10 points. These mixed gains are consistent with          We examine the RSI trajectory of capability primi-
continued reliance on model capabilities: infer-            tives by HELMET Reranking. The target capabil-
ring mappings from demonstrations in ICL, and               ity remains fixed, while its relevance-judgement
identifying and integrating evidence in RAG and             and ordering primitives evolve through three im-
LongQA. Q1 Limitation: Harnesses organize                   plementations: BM25 scoring with numeric sort-
these operations but do not replace their semantic          ing (V0), independent LLM scoring with numeric
judgements.                                                 sorting (V1), and relative LLM comparison with
                                                            group ordering and merging (V2). Table 3 reports
LongBench-v2. We report our Qwen2.5-3B                      their performance across execution models and in-
results on the Medium and Long subsets of                   put lengths.
LongBench-v2 (Bai et al., 2025) in Table 2, with               The four LLM-based runs are evaluated on the
input lengths of 32K–128K and 128K–2M tokens.               same 500 records, with 100 at each input length
LongCapHarness scores 34.47 on Medium and                   from 8K to 128K. Each implementation is fixed
27.85 on Long, exceeding PolicyLong by 7.37                 before evaluation and processes the complete can-
points on Medium but trailing it by 3.65 points             didate set within the execution model’s per-call
on Long. These results are consistent with the limi-        context budget.
tation discussed above.                                        The first evolution, from V0 to V1, changes the
                                                            relevance-judgement primitive from lexical match-
4.2.2    Cross-Model Transfer                               ing to semantic scoring. The LLM assigns each
Replacing Llama3-8B with Qwen2.5-3B decreases               query–passage pair a relevance grade, while the
LongCapHarness’s Avg by only 0.59 points, from              ordering primitive continues to sort the resulting
79.32 to 78.73. The developed harnesses are reused          scores in code. This change improves performance
with adaptations to the model, tokenizer, evidence          at 8K–16K for both models, while V0 retains
budget, and serving configuration.                          higher scores at 32K–128K. Across all lengths, V1
   Code-based primitives follow the same execu-             achieves 38.95 with Llama and 40.50 with Qwen,
tion rules across models, as illustrated by Recall          compared with V0’s 40.35. This step introduces
remaining at 100.00. Semantic primitives rely on            semantic interpretation into the relevance primitive,

                                                        7
with benefits concentrated at shorter input lengths.        Table 4: Development, training, and inference costs.
   The second evolution, from V1 to V2, changes             Input and output are in millions of tokens; costs are
                                                            estimated USD. Training rows show H100 GPU-hours
both the relevance output and its downstream com-
                                                            and rental costs; PolicyLong uses the FLOP-scaling es-
position. The LLM expresses relative preferences            timate. Bold indicates lower token usage or cost within
among passages, and the ordering primitive uses             each group; pink highlights LongCapHarness’s better
these preferences to order small groups and merge           values.
them into a complete ranking. With Qwen, this evo-
lution improves the mean by 15.78 points to 56.28                                                                   Cost
                                                            Method                           H100 GPU-hours          ($)
and achieves the highest score at every input length.
At 128K, the gain over V1 reaches 26.75 points.             Model Training
                                                            NExtLong (Gao et al., 2025b)          960            3,696.00
With Llama, the mean improves by 0.72 points to             PolicyLong (Jia et al., 2026b)       482.81          1,858.82
39.67, with gains at 32K–128K; V1 retains higher                                              Input   Output        Cost
scores at 8K–16K.                                           Method                             (M)     (M)           ($)
   Q3 Answer: These results show that capability            Development (GPT-5.6 Sol)
primitive RSI improves task performance by jointly          RRSI (Xia et al., 2026)           52.42       3.87    331.56
refining local judgements and their composition,            LongCapHarness                   814.11       3.35    541.47
with gains depending on the execution model and             Inference (Llama-3-8B)
                                                            RRSI (Xia et al., 2026)          236.05    89.55        8.30
input length.                                               LongCapHarness                   408.00     1.87        8.23
4.2.4 Cost Effectiveness                                    Inference (Qwen2.5-3B)
                                                            RRSI (Xia et al., 2026)          285.61       8.33     29.39
We report development and inference usage for               LongCapHarness                   535.08       2.34     53.74
LongCapHarness and RRSI, alongside model-
training rental estimates. Development costs are
estimated token charges for GPT-5.6 Sol, and train-            Q4 Answer: In conclusion, LongCapHarness
ing costs are estimated H100 rental charges. Llama          invests more development tokens in finding, test-
and Qwen inference usage is reported as input and           ing, and freezing reusable code implementations in
output tokens, and token charges estimated at ref-          the capability harness. During inference, these im-
erence API rates. Development uses GPT-5.6 Sol              plementations execute operations that would other-
API rates, inference uses reference API rates, and          wise require model reasoning, reducing generated
training uses H100 rental rates. These are estimated        output tokens.
charges; pricing sources and assumptions are given
in Appendix B.                                              5    Conclusion
Development costs. Table 4 shows that Long-                 LongCapHarness decomposes long-context tasks
CapHarness uses 814.11M input and 3.35M out-                into capability primitives and uses RSI to build
put tokens during development, compared with                reusable harnesses without data synthesis or model
52.42M and 3.87M for RRSI, yielding estimated               post-training. Transferred from Llama3-8B to
API charges of $541.47 and $331.56.                         Qwen2.5-3B, it improves average HELMET and
   NExtLong’s reported training configuration               RULER scores over model-training baselines; its
costs an estimated $3,696.00. PolicyLong’s FLOP-            estimated development cost is below the esti-
scaled estimate is $1,858.82, assuming equal effec-         mated training costs for NExtLong and PolicyLong.
tive throughput per GPU. Overall, LongCapHar-               These results support harnessing latent LLM capa-
ness has higher development API charges than                bilities beyond explicit training.
RRSI but lower estimated costs than either model-
training reference.                                         6    Limitation
Inference costs. We compare LongCapHarness                  LongCapHarness still relies on a powerful harness-
and RRSI on the same benchmark test set. Table 4            ing agent (GPT-5.6-Sol) to construct its capabil-
shows that LongCapHarness uses more input to-               ity harnesses. We observe a sharp performance
kens but fewer output tokens with both models. At           drop when weaker models such as Llama3-8B and
the reference API rates, its estimated charges are          Qwen2.5-3B serve as their own harnessing agents.
slightly lower with Llama ($8.23 vs. $8.30) but             Enabling weaker models to develop effective har-
higher with Qwen ($53.74 vs. $29.39).                       nesses independently remains an open challenge.

                                                        8
7   Ethical Considerations                                     Cheng-Ping Hsieh, Simeng Sun, Samuel Kriman, Shan-
                                                                 tanu Acharya, Dima Rekesh, Fei Jia, Yang Zhang,
Our method constructs and refines capability har-                and Boris Ginsburg. 2024. RULER: What’s The
nesses for long-context reasoning without addi-                  Real Context Size Of Your Long-Context Language
tional LLM training. All benchmark datasets used                 Models? In Annual Conference on Language Model-
                                                                 ing (CoLM).
in this study are publicly available and contain no
personal information. No human subjects are in-                Shengran Hu, Cong Lu, and Jeff Clune. 2024. Au-
volved, and all LLMs used are publicly available                 tomated design of agentic systems.    Preprint,
models or accessible through public APIs. We do                  arXiv:2408.08435.
not identify additional ethical concerns specific to           Junlong Jia, Ziyang Chen, Xing Wu, Chaochen
the proposed method within this experimental set-                Gao, Zijia Lin, Debing Zhang, Songlin Hu, and
ting.                                                            Binghui Guo. 2025. Entropylong: Effective long-
                                                                 context training via predictive uncertainty. Preprint,
                                                                 arXiv:2510.02330.
References                                                     Junlong Jia, Xing Wu, Chaochen Gao, Ziyang Chen,
Yushi Bai, Shangqing Tu, Jiajie Zhang, Hao Peng, Xi-             Zijia Lin, Zhongzhi Li, Weinong Wang, Haotian Xu,
  aozhi Wang, Xin Lv, Shulin Cao, Jiazheng Xu, Lei               Donghui Jin, Debing Zhang, et al. 2026a. Litelong:
  Hou, Yuxiao Dong, Jie Tang, and Juanzi Li. 2025.               Resource-efficient long-context data synthesis for
  LongBench v2: Towards deeper understanding and                 llms. In Proceedings of the AAAI Conference on
  reasoning on realistic long-context multitasks. In             Artificial Intelligence (AAAI).
  Proceedings of the 63rd Annual Meeting of the As-
                                                               Junlong Jia, Jiang Zhou, Ziyang Chen, Xing Wu,
  sociation for Computational Linguistics (Volume 1:
                                                                 Chaochen Gao, Tinghao Yu, Feng Zhang, and
  Long Papers), pages 3639–3664.
                                                                 Songlin Hu. 2026b. PolicyLong: Towards On-Policy
Jianghao Chen, Junhong Wu, Yangyifan Xu, and Jia-                Context Extension. In Annual Conference on Lan-
   jun Zhang. 2025. Ladm: Long-context training data             guage Modeling (CoLM).
   selection with attention-based dependency measure-
   ment for llms. In Proceedings of the 63rd Annual            Y. Lee, R. Nair, Q. Zhang, K. Lee, O. Khattab, and
   Meeting of the Association for Computational Lin-              C. Finn. 2026. Meta-Harness: End-to-end optimiza-
   guistics (Volume 1: Long Papers), pages 3076–3090.             tion of model harnesses. In The Third Conference on
                                                                  Language Modeling.
T. Chen, S. Lu, K. Zhao, W. Meng, H. Teng, T. Li, C. Li,
   X. Liu, J. Liang, Z. Zhang, et al. 2026. HarnessX: A        J. Lin, S. Liu, C. Pan, L. Lin, S. Dou, Z. Xi, X. Huang,
   composable, adaptive, and evolvable agent harness              H. Yan, Z. Han, T. Gui, et al. 2026. Agen-
   foundry. Preprint, arXiv:2606.14249.                           tic harness engineering: Observability-driven auto-
                                                                  matic evolution of coding-agent harnesses. Preprint,
Haoran Deng, Yingyu Lin, Zhenghao Lin, Xiao Liu,                  arXiv:2604.25850.
  Yizhou Sun, Yian Ma, and Yeyun Gong. 2026. Be-
  yond length: Quantifying long-range information for          Shicheng Liu, Jialiang Xu, Wesley Tjangnaka, Sina
  long-context LLM pretraining data. In The Four-                Semnani, Chen Yu, and Monica Lam. 2024. SUQL:
  teenth International Conference on Learning Repre-             Conversational search over structured and unstruc-
  sentations.                                                    tured data with large language models. In Findings
                                                                 of the Association for Computational Linguistics:
Chaochen Gao, Qi Fu, Songlin Hu, et al. 2025a.                   NAACL 2024, pages 4535–4555.
  Quest: Query-centric data synthesis approach for
  long-context scaling of large language model. In In-         Xinghua Lou, Miguel Lázaro-Gredilla, Antoine Dedieu,
  ternational Conference on Learning Representations,            Carter Wendelken, Wolfgang Lehrach, and Kevin P.
  volume 2025, pages 91812–91832.                                Murphy. 2026. AutoHarness: Improving LLM
                                                                 agents by automatically synthesizing a code harness.
Chaochen Gao, Xing Wu, Zijia Lin, Debing Zhang,                  Preprint, arXiv:2603.03329.
  and Songlin Hu. 2025b. NExtLong: Toward Ef-
  fective Long-Context Training Without Long Doc-              Meta. 2024. Meta Llama 3 model card. Original April
  uments. In International Conference on Machine                2024 release.
  Learning (ICML), volume 267 of Proceedings of
  Machine Learning Research, pages 18566–18584.                Nebius. 2026.    Compute Pricing in Nebius AI
  PMLR.                                                          Cloud.     https://docs.nebius.com/compute/
                                                                 resources/pricing/. NVIDIA H100 NVLink on-
Tianyu Gao, Alexander Wettig, Howard Yen, and Danqi              demand pricing in USD per GPU-hour, eu-north1.
   Chen. 2025c. How to train long-context language               Accessed September 17, 2026.
   models (effectively). In Proceedings of the 63rd
  Annual Meeting of the Association for Computational          J. Nie, Y. Zhang, J. Song, Q. Cai, D. Yu, Y. Guo, X. Tian,
   Linguistics (Volume 1: Long Papers), pages 7376–               and B. Han. 2026. TTHE: Test-time harness evolu-
   7399.                                                          tion. Preprint, arXiv:2607.08124.


                                                           9
OpenAI. GPT-5.6 Sol. https://developers.openai.                   • Matching and retrieval. Keyword matching
  com/api/docs/models/gpt-5.6-sol. Accessed                         and lookup of matching records or values sup-
  October 13, 2026.
                                                                    port HELMET Recall and RULER needle re-
OpenAI. 2026. API Pricing. https://developers.                      trieval.
  openai.com/api/docs/pricing.        GPT-5.6 Sol,
  Standard processing rates. Accessed September 17,               • Relation and state tracking. Relation follow-
  2026.                                                             ing across records and state tracking through
OpenRouter. 2026a.      Meta: Llama 3.1 8B In-                      updates support RULER variable tracking.
  struct.    https://openrouter.ai/meta-llama/
  llama-3.1-8b-instruct. DeepInfra input/output                   • Frequency-based selection. Counting oc-
  rates: USD 0.02/0.04 per million tokens. Price quota-             currences and ordering by frequency support
  tion provided October 4, 2026.                                    RULER common/frequent word extraction.
OpenRouter. 2026b. Qwen2.5 Coder 3B. Input/output
  rates: USD 0.10/0.10 per million tokens. Price quota-           • Passage reranking. Relevance judgement
  tion supplied by the manuscript author on October 4,              and ordering candidates support HELMET
  2026.                                                             Reranking.
Liana Patel, Siddharth Jha, Melissa Pan, Harshit Gupta,           • Example-based classification. Rule infer-
  Parth Asawa, Carlos Guestrin, and Matei Zaharia.
  2025. Semantic operators and their optimization:                  ence from examples and classification into
  Enabling LLM-based data processing with accuracy                  allowed labels support HELMET ICL.
  guarantees in LOTUS. Proceedings of the VLDB
  Endowment, 18(11):4171–4184.                                    • Evidence-based answering. Evidence selec-
                                                                    tion of relevant passages and evidence integra-
Qwen, An Yang, Baosong Yang, Beichen Zhang,
 Binyuan Hui, Bo Zheng, Bowen Yu, Chengyuan Li,                     tion into an answer support HELMET RAG
 Dayiheng Liu, Fei Huang, Haoran Wei, Huan Lin,                     and LongQA, and RULER QA.
 Jian Yang, Jianhong Tu, Jianwei Zhang, Jianxin Yang,
 Jiaxi Yang, Jingren Zhou, Junyang Lin, and 24 oth-            A.1   Primitive Specifications and Interfaces
 ers. 2024. Qwen2.5 technical report. arXiv preprint
 arXiv:2412.15115.                                             For each primitive, Spec states the intended trans-
                                                               formation, while Input and Output define its in-
Peng Xia, Rujun Han, Zifeng Wang, Yanfei Chen, Yu-             terface. These are abstract requirements, not
  fan Zhuang, Yoonho Lee, Chengsong Huang, Han
  Yu, Zhongying CuiZhu, Yifei Ming, Huaxiu Yao,                implementation-specific data formats or guarantees
  Burak Gokturk, Tomas Pfister, and Chen-Yu Lee.               of model accuracy.
  2026. Rrsi: Regularized recursive self-improvement
  of agent harnesses. Preprint, arXiv:2609.24972.                 • Keyword matching. Spec: Locate occur-
                                                                    rences satisfying the supplied lexical match-
Howard Yen, Tianyu Gao, Minmin Hou, Ke Ding,
  Daniel Fleischer, Peter Izsak, Moshe Wasserblat,                  ing rules. Input: Keywords, text records, and
  and Danqi Chen. 2025. HELMET: How To Evalu-                       matching rules. Output: Matching spans and
  ate Long-Context Language Models Effectively And                  their record identities.
  Thoroughly. In International Conference on Learn-
  ing Representations (ICLR).                                     • Lookup. Spec: Retrieve records or values sat-
Jiayi Zhang, Jinyu Xiang, Zhaoyang Yu, Fengwei Teng,                isfying a search condition. Input: Search con-
   Xionghui Chen, Jiaqi Chen, Mingchen Zhuge, Xin                   dition and records. Output: Matching records
   Cheng, Sirui Hong, Jinlin Wang, Bingnan Zheng,                   or values.
   Bang Liu, Yuyu Luo, and Chenglin Wu. 2024.
   AFlow: Automating agentic workflow generation.                 • Relation following. Spec: Follow the spec-
   Preprint, arXiv:2410.10762.
                                                                    ified relations from a starting entity across
A    Harnessed Capabilities and Primitives                          records to recover the requested entity or
                                                                    value. Input: Starting entity, relations to fol-
The following list summarizes the capability de-                    low, and records. Output: Related entity or
compositions described for our HELMET and                           value.
RULER harnesses. Capabilities are grouped by
the transformation required to solve a task. Primi-               • State tracking. Spec: Apply events according
tive names describe transformations, not particular                 to the supplied update rules and event order
code or prompt implementations. Multiple task                       to determine the state at a requested time. In-
families can share a decomposition.                                 put: Initial state, events, update rules, and

                                                          10
      requested time. Output: State at the requested         Table 5: Development and test/evaluation records by
      time.                                                  benchmark.

    • Counting. Spec: Aggregate occurrences ac-              Benchmark       Development    Test/evaluation    Total
      cording to the supplied counting rules. Input:         HELMET                2,080            27,035    29,115
                                                             RULER                   112            32,388    32,500
      Records and counting rules. Output: A count            LongBench-v2             50               403       453
      or per-item counts.
                                                             Total                 2,242            59,826    62,068
    • Ordering. Spec: Arrange candidates accord-
      ing to the supplied scores, preferences, or or-        Table 6: Full HELMET/RULER split by category, ag-
                                                             gregated over five input lengths.
      dering rules while preserving candidate iden-
      tities. Input: Candidates and ordering rules,          Category            Development         Test      Total
      including any required scores or comparison
                                                             Recall                         70     1,930       2,000
      outputs. Output: Ordered candidate IDs.                RAG                           945     9,555      10,500
                                                             ICL                            75    12,425      12,500
    • Relevance judgement. Spec: Assess how                  Re-rank                       210       405         615
                                                             LongQA                        450     1,050       1,500
      well a passage addresses the query, or com-            Citation                       30       970       1,000
      pare the relevance of candidate passages. In-          Summarization                 300       700       1,000
      put: Query and passage(s). Output: Rele-               HELMET subtotal           2,080      27,035      29,115
      vance score or passage preference.                     RULER                       112      32,388      32,500
                                                             Total                     2,192      59,423      61,615
    • Rule inference. Spec: Infer a mapping com-
      patible with the supplied input–output exam-
      ples and any candidate-rule constraints. Input:        price Llama3-8B at $0.02/$0.04 per million in-
      Input–output examples and candidate rules,             put/output tokens using DeepInfra’s Llama 3.1 8B
      when supplied. Output: Inferred mapping or             Instruct quotation on OpenRouter (OpenRouter,
      compatible rule(s).                                    2026a), and Qwen2.5-3B at $0.10/$0.10 using
                                                             the Qwen2.5 Coder 3B quotation on OpenRouter
    • Classification. Spec: Assign an input to an            (OpenRouter, 2026b).
      allowed label using the supplied examples or
      inferred mapping. Input: Input to classify, al-        Training rental estimates. At an H100 rental
      lowed labels, and examples or mapping. Out-            rate of $3.85 per GPU-hour (Nebius, 2026), NExt-
      put: Predicted label.                                  Long’s reported 64 GPUs for 15 hours (Gao et al.,
                                                             2025b) cost an estimated $3,696.00. Scaling by
    • Evidence selection. Spec: Identify passages            approximate training FLOPs F « 6T pP ` Lsdq,
      or spans relevant to answering the question            where T is the token budget, P the parameter count,
      while retaining their source identities. Input:        L the layer count, s the sequence length, and d
      Question, candidate passages, and source IDs.          the hidden width, and assuming equal effective
      Output: Selected evidence with source IDs.             throughput per GPU gives a PolicyLong estimate
                                                             of $1,858.82.
    • Evidence integration. Spec: Combine in-
      formation from the supplied evidence to an-            C       Development and Evaluation Data
      swer the question, preserving the relationships
                                                             Table 5 breaks down the 2,242 development and
      needed for the answer. Input: Question, se-
                                                             59,826 test/evaluation records reported in Sec-
      lected passages or evidence, and source IDs.
                                                             tion 4.1 by benchmark. The following tables pro-
      Output: Answer.
                                                             vide category, subtask, and input-length break-
B    Cost Estimation Details                                 downs.

API-price estimates. For development, we ap-                 C.1      HELMET and RULER
ply GPT-5.6 Sol Standard short-context rates of              Both partitions cover 34 subtasks at five benchmark
$4/$0.40/$20 per million ordinary-input/cache-               input lengths, or 170 task–length cells each. These
read/output tokens for requests with at most 272K            lengths describe benchmark inputs, not the context
input tokens (OpenAI, 2026). For inference, we               budget of an individual LLM call. Tables 7 and 8

                                                        11
Table 7: Full HELMET/RULER split by benchmark
input length.

Input length         Development              Test           Total
8K (8,192)                      458      11,865             12,323
16K (16,384)                    431      11,892             12,323
32K (32,768)                    438      11,885             12,323
64K (65,536)                    433      11,890             12,323
128K (131,072)                  432      11,891             12,323
Total                          2,192     59,423             61,615

Table 8: All 34 HELMET/RULER subtasks in the full
split.

Category         Subtask               Dev.          Test    Total
Recall        json_kv                54           446          500
Recall        niah_multikey_2         5           495          500
Recall        niah_multikey_3         5           495          500
Recall        niah_multivalue         6           494          500
RAG           rag_hotpotqa           45         1,455        1,500
RAG           rag_natural_questions 90          2,910        3,000
RAG           rag_popqa             720         2,280        3,000
RAG           rag_triviaqa           90         2,910        3,000
ICL           icl_banking77          15         2,485        2,500
ICL           icl_clinic150          15         2,485        2,500        Table 9: LongBench-v2 split by domain. Test records
ICL           icl_nlu                15         2,485        2,500
ICL           icl_trec_coarse        15         2,485        2,500        exclude the development subset.
ICL           icl_trec_fine          15         2,485        2,500
Re-rank       rerank_msmarco        210           405          615        Domain                     Development   Test   Total
LongQA        infbench_choice       155           345          500
LongQA        infbench_qa           145           355          500        Single-Document QA                 10    165     175
LongQA        narrativeqa           150           350          500        Multi-Document QA                  10    115     125
Citation      alce_asqa              15           485          500        Long In-context Learning           10     71      81
Citation      alce_qampari           15           485          500        Long-dialogue History              10     29      39
Summarization infbench_sum_eng      150           350          500        Understanding
Summarization multi_lexsum          150           350          500        Long Structured Data               10     23      33
RULER         ruler_cwe               5         2,495        2,500        Understanding
RULER         ruler_fwe               5         2,495        2,500        Total                              50    403     453
RULER         ruler_niah_multikey_1 8           2,492        2,500
RULER         ruler_niah_multikey_2 5           2,495        2,500
RULER         ruler_niah_multikey_3 5           2,495        2,500
RULER         ruler_niah_multiquery 7           2,493        2,500
RULER         ruler_niah_multivalue   7         2,493        2,500
RULER         ruler_niah_single_1    13         2,487        2,500
RULER         ruler_niah_single_2    14         2,486        2,500
RULER         ruler_niah_single_3     7         2,493        2,500
RULER         ruler_qa_1             15         2,485        2,500
RULER         ruler_qa_2             15         2,485        2,500
RULER         ruler_vt                6         2,494        2,500
Total            34 subtasks           2,192 59,423 61,615



report the length and subtask breakdowns; the latter
sums over all five lengths.

C.2     LongBench-v2
Table 9 breaks down the 50 development and 403
held-out evaluation records across five non-code
domains, with ten development records per domain.




                                                                     12

