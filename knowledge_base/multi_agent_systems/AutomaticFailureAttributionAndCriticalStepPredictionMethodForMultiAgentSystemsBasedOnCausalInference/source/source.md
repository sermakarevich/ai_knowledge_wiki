# Automatic Failure Attribution and Critical Step Prediction Method for Multi-Agent Systems Based on Causal Inference
Source: https://arxiv.org/abs/2509.08682
Kind: pdf
Fetched: 2026-10-10T05:47:04.291650+00:00
Tool: pdftotext
Research-Target: ~/ai/knowledge/research_topics/multi_agent_systems/research/2026-10-10
Topic: multi_agent_systems

                                                     Automatic Failure Attribution and Critical Step Prediction Method for
                                                               Multi-Agent Systems Based on Causal Inference
                                              Guoqing Ma1 , Jia Zhu2 , Hanghui Guo1 , Weijie Shi3 , Jiawei Shen1 , Jingjiang Liu1 , Yidan Liang1
                                                               1
                                                             School of Computer Science and Technology, Zhejiang Normal University, Zhejiang, China
                                         2
                                             Zhejiang Key Laboratory of Intelligent Education Technology and Application, Zhejiang Normal University, Zhejiang, China
                                             3
                                               Department of Computer Science and Engineering, Hong Kong University of Science and Technology, Hong Kong, China


                                                                         Abstract




arXiv:2509.08682v1 [cs.AI] 10 Sep 2025
                                                                                                                              LLM Multi-                                      Failure Rate:
                                                                                                                              Agent System            Planning Agent           40%---60%
                                              Multi-agent systems (MAS) are critical for automating com-                                              Testing Agent
                                              plex tasks, yet their practical deployment is severely ham-
                                                                                                                                                      WebSurfer Agent
                                              pered by the challenge of failure attribution. Current di-
                                              agnostic tools, which rely on statistical correlations, are                                                                    Failure Success
                                              fundamentally inadequate; on challenging benchmarks like
                                              Who&When, state-of-the-art methods achieve less than 15%                                         Failure Attribution
                                              accuracy in locating the root-cause step of a failure. To ad-
                                              dress this critical gap, we introduce the first failure attribution          Manual Failure Attribution                Automated Failure Attribution
                                              framework for MAS grounded in multi-granularity causal in-
                                                                                                                                                                               Multi-granularity
                                              ference. Our approach makes two key technical contributions:                                                                     Causal Graph
                                              (1) a performance causal inversion principle, which correctly                    Analysis        Diagnosis                       What-if? Isolation
                                              models performance dependencies by reversing the data flow                  √ High-cost, Expertized Analysis     Or              agent&step
                                              in execution logs, combined with Shapley values to accu-                    √ Only Surface Correlations                          Calculate Shaply
                                              rately assign agent-level blame; (2) a novel causal discovery                 Captured                                           Value
                                              algorithm, CDC-MAS, that robustly identifies critical failure                                                                 Interpretability
                                              steps by tackling the non-stationary nature of MAS interac-                         LLM As Juage                              Accuracy
                                              tion data. The framework’s attribution results directly fuel                                                                  Speed Fast
                                              an automated optimization loop, generating targeted sugges-                                                                   Actionable Refine-
                                                                                                                          √ High-cost, processing time long                 Ment Recommend
                                              tions whose efficacy is validated via counterfactual simula-
                                              tions. Evaluations on the Who&When and TRAIL bench-
                                              marks demonstrate a significant leap in performance. Our                      Mistake Agent: WebSurfer                        Mistake Step: Step 3
                                              method achieves up to 36.2% step-level accuracy. Crucially,                        Attribution               Optimization          Validation
                                              the generated optimizations boost overall task success rates
                                              by an average of 22.4%. This work provides a principled and
                                              effective solution for debugging complex agent interactions,          Figure 1: Challenges in Fault Attribution for Multi-Agent
                                              paving the way for more reliable and interpretable multi-             Systems (MAS) and Our Causal Framework. This figure
                                              agent systems.                                                        contrasts the current diagnostic methods (left) with our pro-
                                                                                                                    posed automated causal attribution process (right), which
                                                                                                                    significantly enhances the accuracy, speed, and operability
                                                                     Introduction                                   of attribution.
                                         Large Language Model (LLM)-powered Multi-Agent Sys-
                                         tems (MAS) (Wang et al. 2024b; Xi et al. 2025; Park et al.
                                         2023) have demonstrated tremendous potential in automat-                   performance fails to surpass single-agent baselines (Pan
                                         ing complex workflows—from collaborative coding to sci-                    et al. 2025; Gao et al. 2025), highlighting fundamental gaps
                                         entific discovery—through task decomposition, inter-agent                  in reliability and scalability. These failures are not merely
                                         negotiation, and dynamic tool utilization (Wang et al. 2023;               simple programming errors, but rather systemic, emergent
                                         Liu et al. 2023a; Hong et al. 2023; Qian et al. 2023). How-                issues arising from complex inter-agent interactions, coor-
                                         ever, real-world deployments reveal a stark reality: MAS not               dination breakdowns, and error propagation (Kalech and
                                         only exhibit failure rates as high as 40–60%, but their debug-             Natan 2022; Herrera et al. 2020).
                                         ging and optimization costs account for up to 70% of total
                                         maintenance efforts (Zhang et al. 2025b; Deshpande et al.                     Currently, the core bottleneck hindering MAS reliability
                                         2025). More critically, in many standard benchmarks, MAS                   lies in the absence of automated failure attribution (Zhuge
                                                                                                                    et al. 2024): when a MAS execution fails, how can we sys-
                                         Copyright © 2026, Association for the Advancement of Artificial            tematically identify which agent and which decision step
                                         Intelligence (www.aaai.org). All rights reserved.                          led to the failure? Existing methods suffer from severe lim-
itations. For example, in a failed web search task, existing      constructing a multi-dimensional feature space encompass-
methods often attribute the failure to the final agent that re-   ing technical complexity, interaction dynamics, and seman-
ports “no results found,” when the actual root cause may          tic consistency, and utilizing our proposed CDC-MAS algo-
be an upstream agent that formulated an overly restrictive        rithm to discover temporal causal structures and handle con-
search query. Manual analysis by domain experts is not only       founding factors in non-stationary environments. The entire
labor-intensive and costly, but also difficult to scale. Sta-     framework is centered on counterfactual reasoning, quan-
tistical correlation-based diagnostic methods fail to effec-      tifying the true impact of agents/steps on task failure by sim-
tively detect true root causes, often misidentifying down-        ulating scenarios of “what would happen if a certain agen-
stream ”symptoms” (such as agents producing final erro-           t/step performed normally?”
neous outputs) as upstream ”root causes,” thereby generat-           The main contributions of this paper are as follows:
ing misleading attribution results (Jiang et al. 2023; Epper-
son et al. 2025; Jiang et al. 2025). Although recent “LLM-         • Causal Attribution Framework: First systematic appli-
as-Judge”(where large language models are employed to an-            cation of causal inference and counterfactual reasoning
alyze execution traces and directly judge which agents or            to MAS failure attribution, overcoming the limitations of
steps are responsible for failures) approaches achieve au-           traditional correlation-based methods.
tomation, their accuracy remains concerning. For instance,         • Multi-Granularity Causal Modeling: Design of a hi-
on the specialized Who&When benchmark (Zhang et al.                  erarchical causal discovery pipeline that simultaneously
2025b), existing best methods achieve only 17.1% accuracy            captures agent-level bottlenecks and step-level critical
in locating critical error steps, while on the more complex          decisions, enabling fine-grained diagnosis across tempo-
TRAIL benchmark (Deshpande et al. 2025), top-performing              ral, spatial, and functional scales.
models achieve a joint accuracy as low as 18.3%. This sub-         • Performance Causal Inversion and Shapley Value In-
stantial “attribution gap” indicates that we need a fundamen-        tegration: Proposal of a novel attribution mechanism
tally new, more principled approach to address this problem.         that combines the performance causal inversion princi-
   As shown in figure 1 To bridge this gap, we advocate for          ple with Shapley value analysis to accurately distinguish
a paradigm shift from “correlation” analysis to “causal” rea-        root causes from surface symptoms and quantify agents’
soning.Many typical failure modes in MAS involve com-                true influence in collaboration.
plex causal chains—for instance, when an upstream data-            • Validation of Actionable Diagnostics: Experimental
collection agent provides incomplete information, causing            demonstration that optimization suggestions guided by
a downstream analysis agent to make incorrect decisions,             our causal attribution can significantly improve task
which then propagates to subsequent agents and ultimately            success rates, showcasing the tremendous potential of
leads to task failure. These cascading dependencies form in-         this framework in practical debugging and optimization
tricate causal networks that cannot be resolved by analyzing         workflows.
surface-level data flows or activity patterns in logs. Unlike
traditional methods that merely capture surface associations,
causal inference provides a rigorous theoretical toolkit ca-                              Methodology
pable of handling confounding variables, modeling dynamic
dependencies, and identifying true root causes from com-          Problem Formalization
plex interaction networks (Pearl 2009; Witmer 2020). Many         The execution process of a multi-agent system (MAS) is
typical failure modes in MAS, such as downstream agent de-        inherently a complex temporal causal system, where inter-
cision failures caused by upstream agents information with-       actions and decisions among agents form an intricate de-
holding or provision of erroneous data (Park et al. 2023),        pendency network. Given a failed execution trajectory T =
are essentially causal propagation problems. These issues         ⟨(ai , si , ti , ci )⟩ni=1 , where ai ∈ A represents the agent at
cannot be resolved by analyzing data flows or surface ac-         the i-th step, si ∈ S represents the specific decision action,
tivities in logs. Therefore, a causal framework that correctly    ti ∈ R+ represents the execution time, and ci ∈ C represents
models performance impacts rather than data movements is          the system context state at that time, the core challenge we
crucial for accurately diagnosing these cascading and syner-      face is to accurately identify the key agent responsible for
gistic failures. (Chen et al. 2025)                               the task failure (Who problem) and the decisive error step
   This paper presents the first multi-granularity causal in-     (When problem).
ference framework for automated failure attribution in MAS,          However, the confounding phenomena prevalent in MAS
aimed at providing precise, interpretable, and actionable di-     environments make this task extremely challenging. These
agnostics. Our approach encompasses innovations at two            confounding factors can be divided into two categories: one
levels. At the agent level, we design the SBSLocator mod-         is observable confounding factors, such as task complex-
ule, which introduces the “Performance Causal Inversion”          ity τ ∈ R+ , which simultaneously affects the decision
principle, constructing correct performance causal graphs         difficulty of multiple agents and the final success proba-
by inverting observed data dependencies to trace back to          bility, as well as the agent configuration parameter vector
failure origins. Additionally, it incorporates Shapley val-       θ = {θreasoning , θtemperature , θtimeout , . . . }, which has a sys-
ues to quantify the systematic importance of each agent in        temic impact on the entire execution process; the other is
complex collaborations. At the step level, the CPIdentifier       latent confounding factors U, such as performance fluctua-
module achieves precise prediction of critical error steps by     tions of external APIs or changes in emergent collaboration
                                                      Failure Attribution & Optimization Report
            Bottleneck Localization                                                     Root Cause Analysis
            Mistake Agent: WebSurfer Agent                                              Critical Parameters: API Timeouts
            Critical Step : Step 3                                                      Optimization Suggestion: Reconstructing prompt words


                                 SBSLocator                                                              CPIdentifier
    Step 1: Causal Graph construction                                                 Step 1: Multi-Dimensional Feature Extraction
      𝑬 = {(𝒗𝒊 , 𝒗𝒋 ) |𝒐𝒖𝒕𝒑𝒖𝒕(𝒗𝒊 ) ⊆ 𝒊𝒏𝒑𝒖𝒕(𝒗𝒋 )}
                                                                                                          Agent config feature
      𝑽 = {𝒗𝒊 (𝒂𝒊 , 𝒔𝒊 , 𝒄𝒊 )}   𝑮 = (𝑽, 𝑬)                                                               Sequential feature
                                                                                                          Semantic consistency feature
    Step 2: Shapley Value-Enhanced                                                                        Interaction complexity feature
      \𝒉𝒂𝒕{\𝒑𝒉𝒊}_𝒋^{(𝒎)} = \𝒇𝒓𝒂𝒄{𝟏}{𝒎} \𝒔𝒖𝒎_{𝒌
    Bottleneck Localization
      = 𝟏}^{𝒎} \𝒍𝒆𝒇𝒕[ 𝒗(\𝒑𝒊_{\𝒍𝒆𝒒 𝒋}^{(𝒌)}) − 𝒗(\𝒑𝒊_{
       < A𝒋}^{(𝒌)}) \𝒓𝒊𝒈𝒉𝒕]                   shaply 0.28
                                                                                      Step 2: CDC-MAS Algorithm
                                                                   0.35
      C         B
                                                            0.12   0.72
                                                                                                                                         Critical
                                                                                                                                      Step&report
    Step 3: counterfactual simulation                                                             CDC-MAS                 ACE of
                                                 Agent Shaply                                    Confounding
                           analysis                                                                                     Causal Path
                                                  Causal Path                                    factors
                                        Counterfactual analysis results


           Multi-Agent                                                    Task_info                         AgentConfig
           Dialogue History
   Agent_config                                                           Task_description                  Reasoning_depth;Temperature;
                                                                          Task_level                        Max_response_lenth;
                          𝑇 = 𝐴𝑖 , 𝑆𝑖 , 𝑇𝑖 𝑛𝑖=1                           …………                              Retry_attemptes
                                                                                                            …………

Figure 2: Failure attribution process based on performance causality inversion and hierarchical causal discovery. This figure
illustrates how our method transforms the original execution trace into an actionable diagnostic report through a two-stage
pipeline. Key innovations include the SBSLocator module for agent attribution and the CPIdentifier module for identifying
critical steps, with the latter integrating our CDC-MAS algorithm to handle confounding factors in non-stationary data.


patterns among agents. Although these factors are not di-                           MAS: the direction of information flow is opposite to the
rectly observed or recorded, they leave hidden causal traces                        direction of performance causality. Its root lies in the de-
in the execution trajectory. It is precisely these confound-                        pendency propagation mechanism among agents. Consider
ing factors that cause traditional statistical correlation-based                    a typical scenario: upstream agent A (e.g., data collection
analysis methods to produce a large number of false associa-                        agent) transmits information to downstream agent B (e.g.,
tions, thereby misleading the accuracy of failure attribution.                      data analysis agent). From the data flow perspective, infor-
As shown in Figure 2, our framework addresses these chal-                           mation flows from A to B; however, from the performance
lenges through a two-stage causal inference pipeline.                               causality perspective, if A provides erroneous or incomplete
                                                                                    data, leading to B’s subsequent analysis failure, then B’s per-
SBSLocator: Agent-Level Attribution Based on                                        formance manifestation is actually causally determined by
Performance Causal Inversion                                                        A’s performance deficiency. In other words, A’s performance
                                                                                    state is the root cause of B’s performance manifestation.
To address the ”Who” problem, we designed the SBSLo-
                                                                                       Based on this insight, we propose the Performance
cator module, which identifies the bottleneck agent causing
                                                                                    Causal Inversion (PCI) principle: to construct an accurate
system failure through a novel causal principle, combined
                                                                                    performance causal graph, the data dependencies observed
with game-theoretic quantification methods and counterfac-
                                                                                    from the execution logs must be reversed in direction.
tual reasoning.
                                                                                    Definition 1 (Data Dependency Graph and Performance
Theoretical Foundation of Performance Causal Inver-                                 Causal Graph): Given the execution trajectory T , we first
sion Before delving into the technical details, we must                             construct a data dependency graph Gdata = (V, Edata ):
first elucidate a counterintuitive but crucial phenomenon in                        the node set V = {vi = (ai , si , ci )} represents agent-
step-context triples. The edge set Edata = {(vi , vj ) |             threshold. I[·] is the indicator function. The design philoso-
output(vi ) ⊆ input(vj )} represents information transmis-           phy of this score is: only agents that have both high system
sion relations. Then, through causal inversion transforma-           importance and can significantly improve the task outcome
tion, we obtain the performance causal graph: Gcausal =              through self-correction are identified as true bottlenecks.
(V, Ecausal ); where Ecausal = {(vj , vi ) | (vi , vj ) ∈ Edata }.
This transformation ensures that each edge in the causal             CPIdentifier: Critical Step Prediction Based on
graph points from the performance cause to the performance           Causal Deconfounding
effect, establishing a correct structural foundation for subse-      After identifying the bottleneck agent, the CPIdentifier mod-
quent causal inference.                                              ule focuses on precisely locating the key error step in
   Although the PCI principle is intuitive and powerful, its         that agents execution trajectory . This process is achieved
application relies on key assumptions such as the acyclicity         through a multi-stage causal discovery algorithm CDC-
of the performance graph, and has limitations in scenarios           MAS, specifically designed to handle the non-stationarity
with complex feedback loops or collaborative failures. For           and confounding biases prevalent in MAS interaction data.
detailed discussion of the theoretical boundaries and poten-
tial failure modes of this principle, refer to Appendix A.           Multi-Dimensional Feature Space Construction To
                                                                     comprehensively capture the contextual information of each
System Importance Quantification Combined with                       step, CPIdentifier first extracts multi-dimensional features
Shapley Values Merely identifying causal relationships is            from the failed trajectory T . We model the importance of
insufficient; we also need to quantify each agent’s marginal         steps as a function of four dimensions:
contribution to the entire system. To this end, we introduce
Shapley values from game theory, treating each agent as a                     F = Ftech ⊕ Finteract ⊕ Ftemporal ⊕ Fsemantic     (3)
participant in a ”cooperative game” and evaluating its true
system importance by calculating its marginal contributions             Technical Complexity (Ftech ): Quantifies the intrinsic
in different coalition combinations.                                 computational difficulty of the step. Interaction Complex-
   Definition 2 (Shapley-Enhanced Functional Causal                  ity (Finteract ): Captures agent collaboration effects. Tempo-
Model): For each node j in the performance causal graph,             ral Dynamics (Ftemporal ): Reflects execution rhythm. Seman-
its state is generated by the following enhanced structural          tic Consistency (Fsemantic ): Evaluates the semantic quality of
equation:                                                            output content. These features provide rich, context-aware
                                                                     inputs for subsequent causal discovery.
              Xj := fj (PAj , Nj ) · exp(α · ϕ̂j )            (1)    CDC-MAS Algorithm: A Phased Causal Discovery Pro-
   The design logic of this model is that the final per-             cess The CDC-MAS algorithm is the core of our technical
formance Xj of agent j is determined by three factors:               contribution, robustly discovering causal structures and pre-
fj (PAj , Nj ): base performance, depending on the input             dicting key steps from high-dimensional features through a
quality from parent nodes (PAj ) and the agent’s own pro-            clear four-stage process. For its pseudocode, please refer to
                                                                     Appendix B.
cessing capability (Nj ). exp(α · ϕ̂j ): system importance am-
                                                                        High-Level Overview and Process: The algorithm’s pro-
plification factor, where the higher the Shapley value ϕ̂j of        cess can be summarized as: (I) Feature Engineering → (II)
the agent, the more significant its performance fluctuations         Temporal Skeleton Discovery → (III) Confounding-Aware
on the system.                                                       Edge Orientation → (IV) Causal Effect Ranking. Each stage
   Due to the exponential complexity of exact Shapley value          builds on the output of the previous one, progressively refin-
computation, we employ Monte Carlo sampling for approx-              ing to the final key step ranking.
imation, reducing the complexity to polynomial level.                   Stage I: Context-Aware Feature Preparation. Objective:
Bottleneck Identification Based on Counterfactual Rea-               Prepare clean, information-rich feature data and explicitly
soning With the causal graph structure and system impor-             encode confounding factors affecting the entire trajectory.
tance quantification, we employ counterfactual reasoning to          Method: This stage extracts multi-dimensional features and
determine which agent is the true “culprit” of the task fail-        constructs a learnable context vector CMAS to capture global
ure. We pose a key question for each suspect agent: “If this         confounding information. This vector is generated by a
agent performs normally, would the entire task succeed?”             Transformer encoder:
   Definition 3 (Integrated Bottleneck Score): We calcu-                    CMAS = Transformer([Ftask ; Fconfig ; Fdynamic ])   (4)
late the bottleneck score BSj for each agent j by integrating
system importance and counterfactual improvement poten-                 Stage II: Temporal Causal Structure Discovery. Objec-
tial through the following formula:                                  tive: Build an initial graph skeleton containing all poten-
                                                                     tial temporal dependencies, while handling non-stationarity
              BSj = ϕ̂j × (Yjcf − Y original ) × I            (2)    by conditioning on CMAS . Method: This stage constructs an
                                                                     initial graph skeleton containing potential temporal depen-
   where: ϕ̂j is the Shapley value of agent j. Y original is the     dencies through a series of conditional independence tests
actual task outcome observed in the failed trajectory. Yjcf is       conditioned on CMAS .
the counterfactual outcome, simulating the task result when             Stage III: Confounding-Aware Edge Orientation. Objec-
agent j performs normally. θsuccess is a predefined success          tive: Orient the undirected edges left from the previous stage
using CMAS as a proxy for confounding information, thereby        • Who&When (Zhang et al. 2025b): This dataset contains
distinguishing causal relations from spurious associations.         184 failure instances from 127 LLM-based multi-agent
Method: Utilize the context vector CMAS as a proxy for              systems. It is divided into two subsets: Algo-Generated
confounding information to orient undirected edges, distin-         systems (5-10 steps), which focus on short-chain fail-
guishing causal relations from spurious associations.               ures, and Hand-Crafted systems (5-130 steps), which
   Stage IV: Causal Path Analysis and Key Step Ranking.             feature long-range dependencies and complex interac-
Objective: On the final determined causal graph, quantify           tions. The tasks include open-world question answer-
the average causal effect (ACE) of each step on the task fail-      ing and code debugging. The dataset provides human-
ure and rank accordingly. Method: For each step i, calculate        annotated ground truth for the responsible agent and
its ACE score. This score measures the comprehensive im-            the critical error step, making it ideal for validating our
pact of all causal paths starting from this step on the final       framework’s ability to attribute “Who” (agent-level) and
outcome:                                                            “When” (step-level) in cascading failures. We pay spe-
                                                                    cial attention to the challenging Hand-Crafted subset to
              P                     Q
                       from Gcausal
                 path∈Pi             e∈path LocalEffect(e)
    ACEi =                                                 (5)      test the framework’s performance in realistic scenarios.
                      Context Weight(e, CMAS )
                                                                  • TRAIL (Deshpande et al. 2025): A benchmark contain-
To ensure reproducibility, we clearly define: LocalEffect(e)        ing 118 traces from GAIA-based open-world information
is estimated by the coefficient in a local linear regression        retrieval tasks. With an average trajectory length of 8.28
model; Context Weight(e, CMAS ) is a context modulation             spans, this dataset emphasizes error localization in dy-
function based on cosine similarity.                                namic, multi-modal, and interactive workflows. It further
   Theorem 1 (Theoretical Guarantee): Under the as-                 validates the framework’s step-level precision in environ-
sumptions of causal Markov property, faithfulness, and con-         ments with unstructured data and real-time decisions.
textual sufficiency, CDC-MAS can asymptotically consis-
tently recover the true causal structure (Proof and related      This selection of datasets ensures a progressive evaluation
analysis can be found in Appendix B).                            from simple to complex scenarios and allows us to analyze
                                                                 the framework’s sensitivity to trajectory length and interac-
Counterfactual Validation and Robustness Guarantees              tion depth. For Who&When, we adopt an 80/10/10 split for
To verify the reliability of the initial ranking, CPIdentifier   training, validation, and testing.
introduces counterfactual interventions to further optimize
the predictions. Counterfactual Step Intervention: For each      Baseline Methods We compare our framework against
candidate step sk , we simulate an “optimal” intervention and    several baselines, including a random baseline and state-
calculate its expected improvement on the final outcome ∆k :     of-the-art “LLM-as-Judge” methods, all implemented using
                                                                 GPT-4o to highlight the advantages of our causal paradigm:
  ∆k = E[Y |do(Xk = xoptimal
                          k    )] − E[Y |Xk = xobserved
                                                k       ] (6)
                                                                  • Random: Randomly selects an agent or step as the
   Final Ranking: The final score integrates causal effect,         source of failure, serving as a lower-bound baseline to
improvement potential, and uncertainty:                             quantify the effectiveness of non-causal approaches.
 FinalScorek = ω1 ·ACEk +ω2 ·∆k +ω3 ·Confidencek          (7)     • All-at-Once: Analyzes the entire trajectory at once to
   where Confidencek is the prediction confidence estimated         make an attribution, representing a global correlation-
via bootstrap resampling. This final ranking is not only            based method.
causally consistent but also has practical improvement po-        • Step-by-Step: Sequentially examines each step, simulat-
tential, providing reliable guidance with confidence levels         ing a gradual diagnostic process.
for subsequent MAS optimization.
                                                                  • Binary Search: Uses binary search to efficiently locate
                      Experiments                                   the error, optimizing search efficiency but still relying on
                                                                    surface-level correlations.
This section evaluates the proposed framework’s fault at-
tribution performance on multi-agent system (MAS) failure        These baselines highlight the limitations of traditional
trajectories through quantitative and qualitative analysis. We   correlation-based analysis, such as ignoring confounding
particularly emphasize the contributions of our core method-     factors and causal chains. All methods were run on identical
ological innovations, such as performance causal inversion,      hardware and with the same parameter settings to ensure a
Shapley value quantification, and counterfactual reasoning,      fair comparison.
in handling cascading failures and confounding factors. We       Evaluation Metrics We adopt the standard metrics from
validate the framework’s accuracy, actionability, and com-       the Who&When benchmark and extend our evaluation to in-
ponent contributions via benchmark comparisons, optimiza-        clude statistical significance testing (t-test, p < 0.05):
tion experiments, and ablation studies.
                                                                  • Agent-Level Accuracy: The proportion of instances
Experimental Setup                                                  where the failure-responsible agent is correctly identi-
Datasets To ensure a comprehensive and diverse evalua-              fied. This evaluates the precision of ”Who” attribution.
tion, we selected two complementary benchmark datasets            • Step-Level Accuracy: The proportion of instances
that cover varying task complexities, trajectory lengths, and       where the decisive error step is correctly located. This
interaction types:                                                  evaluates the precision of ”When” attribution.
All reported results are the mean ± standard deviation of 5                                         Model Performance Comparison
independent runs to enhance reliability.                                       0.9
                                                                                        GAIA Average (0.284)
                                                                               0.8      SWE Bench Average (0.105)
                                                                                        TRAIL (GAIA)
Main Results: Attribution Accuracy                                             0.7      TRAIL (SWE Bench)
                                                                               0.6


                                                               Loc_acc Score
We evaluated the performance of our full framework                                                                  0.534            0.546
against the baselines on both datasets. The results for the                    0.5                                                                           0.446
Who&When benchmark, with a clear distinction between                           0.4                                                                0.372
the Algo-Generated and Hand-Crafted subsets, are presented                     0.3                                                        0.238
                                                                                                                            0.204
in Table 1.                                                                    0.2                                                                              0.143
                                                                               0.1       0.083 0.107                                                 0.060
                                                                                      0.023              0.040
Table 1: Performance comparison on the Who&When                                0.0
benchmark (Algo/Hand subsets). Best performance is in                                 K        1        O1        O3        t
                                                                                                                            ne       O            H       S
                                                                                     RIC    T-4                                     -PR       AS          MA
bold.                                                                 MA                   GP   .
                                                                                                    EN
                                                                                                       AI
                                                                                                             EN
                                                                                                                 AI    7-son     2.5         -FL    al_
                                                                        -4- MA                  OP          OP        -3.   MI
                                                                                                                               NI-     NI-
                                                                                                                                          2.5     us
                                                                              VE                                 AUDE       GE       MI       Ca
  Method             Agent Acc. (%)       Step Acc. (%)        LLA                                               CL                 GE
                      (Algo/Hand)          (Algo/Hand)                                                                Methonds
  Random              29.10 / 12.00         19.06 / 4.16
  All-at-Once         54.33 / 55.17         12.50 / 5.26       Figure 3: Step-level attribution accuracy on the TRAIL
  Step-by-Step        35.20 / 34.48         25.51 / 7.02       benchmark.
  Binary Search       44.13 / 51.72         23.98 / 6.90
  Ours                 48.5 / 56.8          36.2 / 18.2          • Diagnosis: We selected 50 failed trajectories from the
                                                                   Who&When dataset. For each failure, our framework
   As shown in Table 1, our framework consistently out-            generated a precise root cause report, such as: “The Web-
performs all baselines across all metrics and subsets. The         Surfer agent failed at step 3 because its API call instruc-
improvement is particularly pronounced on the more chal-           tion was ambiguous.”
lenging Hand-Crafted subset (long trajectories), where our       • Repair: An optimization agent, powered by GPT-4o,
Step-Level Accuracy reaches 18.2%, achieving a relative            then used this targeted diagnosis to automatically gen-
improvement of over 159% compared to the best base-                erate a revised solution. For instance, following the diag-
line (7.02% from Step-by-Step). This demonstrates the su-          nosis above, it would refine the vague instruction “search
periority of causal reasoning in distinguishing root causes        for Oscar-winning films” into the specific “search for
from superficial correlations, especially when dealing with        2023 Oscar-winning films,” directly addressing the iden-
complex, long-range dependencies. Qualitative analysis re-         tified problem.
veals that baselines often misattribute the failure to down-     • Validation: Finally, the multi-agent task was re-executed
stream “symptoms” (e.g., the final agent that produced an          from the newly repaired step, and the new overall task
error), whereas our method, through performance causal in-         success rate was measured to quantify the repair’s effec-
version, successfully traces the issue back to its upstream        tiveness.
“pathogen.” All key improvements are statistically signifi-
                                                                  To rigorously evaluate the impact of our Causal Repair,
cant at the p < 0.05 level.
                                                               we compared its performance against two control condi-
   On the TRAIL benchmark, our framework achieves a            tions: the original, uncorrected success rate (Base SR) and a
step-level accuracy of 44.6% on GAIA and 14.3% on SWE          Random Repair (Rand. SR), where a random, non-targeted
Bench, substantially outperforming the average baseline        modification is applied to simulate a blind, trial-and-error
performances of 24.8% and 10.5% respectively. As illus-        debugging attempt.
trated in Figure 3, the Causal-MAS bars clearly exceed those
of all competing models across both subsets, highlighting      Table 2: Success rates (SR) after closed-loop optimization.
the effectiveness of our causal reasoning framework in iden-   All values are percentages (%).
tifying failure-critical steps in complex multi-agent work-
flows.
                                                                 Task Type                             Base SR              Rand. SR                 Causal SR
Operability: Closed-Loop Optimization                            Prompt Fails                            12.5                    15.2                        35.4
To move beyond accuracy metrics and assess the practical         Tool Fails                              18.2                    21.3                        40.2
utility of our framework, we designed and executed a closed-
loop optimization experiment. This test verifies whether our     Overall                                 15.4                    18.3                        37.8
causal diagnoses can effectively guide automated repairs to
improve final task success rates, demonstrating a shift from     The results in Table 2 confirm our method’s signifi-
passive analysis to active problem-solving.                    cant practical value. Repairs guided by our causal anal-
   The experimental process for our Causal Repair method       ysis boosted the overall task success rate from 15.4% to
unfolds in three stages:                                       37.8%—an absolute improvement of 22.4 percentage points.
   This result far surpasses the Random Repair control,          Zhang et al. 2025a, 2024b). While single-agent systems ex-
which only reached an 18.3% success rate. The stark con-         cel in specific tasks (Yao et al. 2023; Zhang et al. 2023,
trast proves that the performance gain stems from our frame-     2024a), they falter in scenarios requiring collaboration. To
work’s accurate, targeted guidance, not merely the act of        overcome this, LLM-powered multi-agent systems (MAS)
intervention. This experiment successfully closes the “di-       enable concurrent interactions among specialized agents ,
agnose–validate–optimize” loop and validates our method’s        simulating real-world cooperation for complex problem-
tangible benefits for automated debugging.                       solving. Frameworks like CAMEL (Li et al. 2023a), Chat-
                                                                 Dev (Qian et al. 2023), and MetaGPT (Hong et al. 2023)
Ablation Study                                                   assign roles and incorporate Standard Operating Procedures
We conducted an ablation study to isolate and verify the         (SOPs) for structured coordination in areas like software de-
contributions of each key component in our framework. We         velopment, while Generative Agents model emergent dy-
systematically removed one module at a time and evaluated        namics via memory and reflection. However, MAS exhibit
the performance degradation on the Algo-Generated subset         high failure rates (40-60%), with taxonomies like MAST
of the Who&When dataset. The results are presented in Ta-        classifying issues into specification/design failures, inter-
ble 3.                                                           agent misalignments, and verification errors. Benchmarks
                                                                 such as AgentBench (Liu et al. 2023a) assess performance
Table 3: Ablation study results on the Who&When (Algo-           but lack causal diagnostic tools, emphasizing the need for
Generated) dataset. Performance drops confirm the necessity      automated failure attribution in interaction-heavy systems.
of each component.
                                                                 LLM-as-Judge for Failure Attribution
  Variant                         Agent Acc.      Step Acc.      LLMs have been widely adopted as evaluators for tasks
                                    (Drop)         (Drop)        based on predefined standards (Fu et al. 2023; Gu et al. 2024;
  Full Model                         48.5            36.2        Hu et al. 2024; Li et al. 2023b; Liu et al. 2023b; Thakur
  w/o Causal Inversion            40.7 (-7.8)     28.1 (-8.1)    et al. 2024), reducing human labor in areas like chat evalua-
  w/o Shapley Value               42.1 (-6.4)    24.5 (-11.7)    tion (Chan et al. 2023; Zheng et al. 2023) and text summa-
  w/o Context Conditioning        40.7 (-7.8)    22.3 (-13.9)    rization (Miao, Teh, and Rainforth 2023; Van Schaik and
  w/o Counterfactual Reasoning    45.6 (-2.9)     30.4 (-5.8)
                                                                 Pugh 2024). In agentic systems, LLMs-as-judges analyze
                                                                 feedback for corrections (Shinn et al. 2023) and evaluate
   As Table 3 shows, every component is critical to the          workflows in datasets like DevAI (Zhuge et al. 2024). For
framework’s overall performance:                                 failure attribution in MAS, approaches on benchmarks like
 • Removing Causal Inversion causes a significant drop           Who&When and TRAIL use strategies such as All-at-Once,
   in Agent-Level Accuracy (-7.8 pts), confirming its core       Step-by-Step, and Binary Search, but achieve low accura-
   role in reversing data flow dependencies to correctly trace   cies due to correlation-based limitations, often confusing
   performance causality and avoid misjudging downstream         symptoms with causes. Our work advances this by integrat-
   symptoms as root causes.                                      ing Shapley values from game theory for fair responsibil-
                                                                 ity allocation and causal inference with performance causal
 • Removing Shapley Values leads to the second-largest           inversion, enabling robust root-cause identification in non-
   drop in Step-Level Accuracy (-11.7 pts), highlighting the     stationary MAS interactions.
   necessity of quantifying marginal contributions to assess
   each agent’s true influence in complex collaborations.                               Conclusion
 • Removing Context Conditioning results in the most se-         Existing MAS failure attribution methods suffer from
   vere drop in Step-Level Accuracy (-13.9 pts), validating      critical limitations: manual analysis is unscalable, while
   its critical contribution to handling non-stationary data     correlation-based approaches achieve less than 20% accu-
   and confounding factors in complex systems.                   racy by confusing symptoms with root causes. LLM-as-
 • Removing Counterfactual Reasoning also leads to a             Judge methods remain inadequate due to their inability
   notable performance decline, demonstrating the practical      to model causal dependencies. We present the first multi-
   utility of “what-if” simulations for validating and refin-    granularity causal inference framework for MAS failure at-
   ing attribution rankings.                                     tribution. Key innovations include performance causal inver-
These results clearly demonstrate that the framework’s com-      sion for accurate causal graphs, Shapley values for agent
ponents work synergistically, and their integration is essen-    contribution quantification, and the CDC-MAS algorithm
tial for achieving accurate and robust fault attribution.        for non-stationary data. Evaluations show up to 36.2% step-
                                                                 level accuracy, significantly outperforming baselines. Our
                     Related Work                                closed-loop experiments demonstrate actionability, with tar-
                                                                 geted optimizations boosting task success rates by 22.4%.
Multi-Agent Systems                                              This work establishes causal reasoning as a principled path-
Large Language Models (LLMs) have been increasingly              way to reliable multi-agent systems. Future directions in-
used as central controllers for developing agents that in-       clude extending to multi-modal interactions, developing on-
teract with the external world beyond text (Achiam et al.        line causal discovery for real-time attribution, and integrat-
2023; Wang et al. 2024a; Deng et al. 2023; Xie et al. 2024;      ing with automated self-healing mechanisms.
                       References                                Kalech, M.; and Natan, A. 2022. Model-based diagnosis of
Achiam, J.; Adler, S.; Agarwal, S.; Ahmad, L.; Akkaya, I.;       multi-agent systems: A survey. In Proceedings of the AAAI
Aleman, F. L.; Almeida, D.; Altenschmidt, J.; Altman, S.;        Conference on Artificial Intelligence, volume 36, 12334–
Anadkat, S.; et al. 2023. Gpt-4 technical report. arXiv          12341.
preprint arXiv:2303.08774.                                       Li, G.; Hammoud, H.; Itani, H.; Khizbullin, D.; and
                                                                 Ghanem, B. 2023a. Camel: Communicative agents for mind
Chan, C.-M.; Chen, W.; Su, Y.; Yu, J.; Xue, W.; Zhang, S.;       exploration of large language model society. Advances in
Fu, J.; and Liu, Z. 2023. Chateval: Towards better llm-          Neural Information Processing Systems, 36: 51991–52008.
based evaluators through multi-agent debate. arXiv preprint
arXiv:2308.07201.                                                Li, X.; Zhang, T.; Dubois, Y.; Taori, R.; Gulrajani, I.;
                                                                 Guestrin, C.; Liang, P.; and Hashimoto, T. B. 2023b. Al-
Chen, J.; Wang, Y.; Wang, J.; Xie, X.; Hu, J.; Wang, Q.; and     pacaeval: An automatic evaluator of instruction-following
Xu, F. 2025. Understanding Individual Agent Importance in        models.
Multi-Agent System via Counterfactual Reasoning. In Pro-
                                                                 Liu, X.; Yu, H.; Zhang, H.; et al. 2023a. AgentBench: Eval-
ceedings of the AAAI Conference on Artificial Intelligence,
                                                                 uating LLMs as Agents. arXiv preprint arXiv:2308.03688.
15785–15794.
                                                                 Liu, Y.; Iter, D.; Xu, Y.; Wang, S.; Xu, R.; and Zhu, C.
Deng, X.; Gu, Y.; Zheng, B.; Chen, S.; Stevens, S.; Wang,        2023b. G-eval: NLG evaluation using gpt-4 with better hu-
B.; Sun, H.; and Su, Y. 2023. Mind2web: Towards a gen-           man alignment. arXiv preprint arXiv:2303.16634.
eralist agent for the web. Advances in Neural Information
Processing Systems, 36: 28091–28114.                             Miao, N.; Teh, Y. W.; and Rainforth, T. 2023. Selfcheck: Us-
                                                                 ing llms to zero-shot check their own step-by-step reasoning.
Deshpande, D.; Gangal, V.; Mehta, H.; Krishnan, J.; Kan-         arXiv preprint arXiv:2308.00436.
nappan, A.; and Qian, R. 2025. TRAIL: Trace Rea-
                                                                 Pan, M. Z.; Cemri, M.; Agrawal, L. A.; Yang, S.; Chopra,
soning and Agentic Issue Localization. arXiv preprint
                                                                 B.; Tiwari, R.; Keutzer, K.; Parameswaran, A.; Ramchan-
arXiv:2505.08638.
                                                                 dran, K.; Klein, D.; et al. 2025. Why do multiagent systems
Epperson, W.; Bansal, G.; Dibia, V. C.; Fourney, A.; Gerrits,    fail? In ICLR 2025 Workshop on Building Trust in Language
J.; Zhu, E.; and Amershi, S. 2025. Interactive debugging         Models and Applications.
and steering of multi-agent ai systems. In Proceedings of        Park, J. S.; O’Brien, J.; Cai, C. J.; Morris, M. R.; Liang, P.;
the 2025 CHI Conference on Human Factors in Computing            and Bernstein, M. S. 2023. Generative agents: Interactive
Systems, 1–15.                                                   simulacra of human behavior. In Proceedings of the 36th
Fu, J.; Ng, S.-K.; Jiang, Z.; and Liu, P. 2023. Gptscore:        annual acm symposium on user interface software and tech-
Evaluate as you desire. arXiv preprint arXiv:2302.04166.         nology, 1–22.
Gao, M.; Li, Y.; Liu, B.; Yu, Y.; Wang, P.; Lin, C.-Y.; and      Pearl, J. 2009. Causality. Cambridge university press.
Lai, F. 2025. Single-agent or Multi-agent Systems? Why           Qian, C.; Liu, W.; Liu, H.; Chen, N.; Dang, Y.; Li, J.; Yang,
Not Both? arXiv preprint arXiv:2505.18286.                       C.; Chen, W.; Su, Y.; Cong, X.; et al. 2023. Chatdev: Com-
Gu, J.; Jiang, X.; Shi, Z.; Tan, H.; Zhai, X.; Xu, C.; Li, W.;   municative agents for software development. arXiv preprint
Shen, Y.; Ma, S.; Liu, H.; et al. 2024. A survey on llm-as-a-    arXiv:2307.07924.
judge. arXiv preprint arXiv:2411.15594.                          Shinn, N.; Cassano, F.; Gopinath, A.; Narasimhan, K.; and
Herrera, M.; Pérez-Hernández, M.; Kumar Parlikad, A.; and      Yao, S. 2023. Reflexion: Language agents with verbal re-
Izquierdo, J. 2020. Multi-agent systems and complex net-         inforcement learning. Advances in Neural Information Pro-
works: Review and applications in systems engineering.           cessing Systems, 36: 8634–8652.
Processes, 8(3): 312.                                            Thakur, A. S.; Choudhary, K.; Ramayapally, V. S.;
                                                                 Vaidyanathan, S.; and Hupkes, D. 2024. Judging the judges:
Hong, S.; Zhuge, M.; Chen, J.; Zheng, X.; Cheng, Y.; Wang,       Evaluating alignment and vulnerabilities in llms-as-judges.
J.; Zhang, C.; Wang, Z.; Yau, S. K. S.; Lin, Z.; et al. 2023.    arXiv preprint arXiv:2406.12624.
MetaGPT: Meta programming for a multi-agent collabora-
tive framework. In The Twelfth International Conference on       Van Schaik, T. A.; and Pugh, B. 2024. A field guide to auto-
Learning Representations.                                        matic evaluation of llm-generated summaries. In Proceed-
                                                                 ings of the 47th International ACM SIGIR Conference on
Hu, Z.; Zhang, J.; Xiong, Z.; Ratner, A.; Xiong, H.; and Kr-     Research and Development in Information Retrieval, 2832–
ishna, R. 2024. Language model preference evaluation with        2836.
multiple weak evaluators. arXiv preprint arXiv:2410.12869.
                                                                 Wang, F.; Zhang, Z.; Zhang, X.; Wu, Z.; Mo, T.; Lu, Q.;
Jiang, H.; Chen, Y.; Cao, Y.; Lee, H.-y.; and Tan, R. T. 2025.   Wang, W.; Li, R.; Xu, J.; Tang, X.; et al. 2024a. A compre-
CodeJudgeBench: Benchmarking LLM-as-a-Judge for Cod-             hensive survey of small language models in the era of large
ing Tasks. arXiv preprint arXiv:2507.10535.                      language models: Techniques, enhancements, applications,
Jiang, S.; Huang, Z.; Luo, X.; and Sun, Y. 2023. CF-GODE:        collaboration with llms, and trustworthiness. arXiv preprint
Continuous-time causal inference for multi-agent dynamical       arXiv:2411.03350.
systems. In Proceedings of the 29th ACM SIGKDD Confer-           Wang, L.; Ma, C.; Feng, X.; Zhang, Z.; Yang, H.; Zhang,
ence on Knowledge Discovery and Data Mining, 997–1009.           J.; Chen, Z.; Tang, J.; Chen, X.; Lin, Y.; et al. 2024b. A
survey on large language model based autonomous agents.
Frontiers of Computer Science, 18(6): 186345.
Wang, L.; Ma, C.; Feng, X.; et al. 2023. A Survey on Large
Language Model based Autonomous Agents. arXiv preprint
arXiv:2308.11432.
Witmer, J. 2020. The Book of Why: The New Science of
Cause and Effect.
Xi, Z.; Chen, W.; Guo, X.; He, W.; Ding, Y.; Hong, B.;
Zhang, M.; Wang, J.; Jin, S.; Zhou, E.; et al. 2025. The
rise and potential of large language model based agents: A
survey. Science China Information Sciences, 68(2): 121101.
Xie, T.; Zhang, D.; Chen, J.; Li, X.; Zhao, S.; Cao, R.; Hua,
T. J.; Cheng, Z.; Shin, D.; Lei, F.; et al. 2024. Osworld:
Benchmarking multimodal agents for open-ended tasks in
real computer environments. Advances in Neural Informa-
tion Processing Systems, 37: 52040–52094.
Yao, S.; Zhao, J.; Yu, D.; Du, N.; Shafran, I.; Narasimhan,
K.; and Cao, Y. 2023. React: Synergizing reasoning and
acting in language models. In International Conference on
Learning Representations (ICLR).
Zhang, J.; Krishna, R.; Awadallah, A. H.; and Wang, C.
2023. Ecoassistant: Using llm assistant more affordably and
accurately. arXiv preprint arXiv:2310.03046.
Zhang, S.; Dong, Y.; Zhang, J.; Kautz, J.; Catanzaro, B.; Tao,
A.; Wu, Q.; Yu, Z.; and Liu, G. 2025a. Nemotron-Research-
Tool-N1: Exploring Tool-Using Language Models with Re-
inforced Reasoning. arXiv preprint arXiv:2505.00024.
Zhang, S.; Yin, M.; Zhang, J.; Liu, J.; Han, Z.; Zhang, J.;
Li, B.; Wang, C.; Wang, H.; Chen, Y.; et al. 2025b. Which
agent causes task failures and when? on automated fail-
ure attribution of llm multi-agent systems. arXiv preprint
arXiv:2505.00212.
Zhang, S.; Zhang, J.; Ding, D.; Garcia, M. H.; Mallick, A.;
Madrigal, D.; Xia, M.; Rühle, V.; Wu, Q.; and Wang, C.
2024a. Ecoact: Economic agent determines when to register
what action. arXiv preprint arXiv:2411.01643.
Zhang, S.; Zhang, J.; Liu, J.; Song, L.; Wang, C.; Krishna,
R.; and Wu, Q. 2024b. Offline training of language model
agents with functions as learnable weights. In Forty-first
International Conference on Machine Learning.
Zheng, L.; Chiang, W.-L.; Sheng, Y.; Zhuang, S.; Wu, Z.;
Zhuang, Y.; Lin, Z.; Li, Z.; Li, D.; Xing, E.; et al. 2023.
Judging llm-as-a-judge with mt-bench and chatbot arena.
Advances in neural information processing systems, 36:
46595–46623.
Zhuge, M.; Zhao, C.; Ashley, D.; Wang, W.; Khizbullin, D.;
Xiong, Y.; Liu, Z.; Chang, E.; Krishnamoorthi, R.; Tian, Y.;
et al. 2024. Agent-as-a-judge: Evaluate agents with agents.
arXiv preprint arXiv:2410.10934.

