# Context Length Alone Hurts LLM Performance Despite Perfect Retrieval
Source: https://arxiv.org/abs/2510.05381
Kind: pdf
Fetched: 2026-10-06T13:50:40.645369+00:00
Tool: pdftotext
Research-Target: article 2026-10-06-ai-output-quality
Topic: ai_output_quality

                                        Context Length Alone Hurts LLM Performance Despite Perfect Retrieval
                                                   Yufeng Du 1 * , Minyang Tian 1 * , Srikanth Ronanki 2 , Subendhu Rongali 2 ,
                                                              Sravan Bodapati 2 , Aram Galstyan 2, 3 , Azton Wells4 ,
                                                                   Roy Schwartz5 , Eliu A Huerta4, 6 , Hao Peng1
                                                         1
                                                           University of Illinois at Urbana-Champaign, 2 Amazon.com Inc.,
                                                       3
                                                         USC Information Sciences Institute, 4 Argonne National Laboratory,
                                                           5
                                                             The Hebrew University of Jerusalem, 6 University of Chicago
                                                                      Correspondence: {yufengd4, mtian8, haopeng}@illinois.edu


                                                                    Abstract                        example, models like Llama-3 (Meta, 2024) and
                                             Large language models (LLMs) often fail to             Claude 3 (Anthropic, 2024) can process 100K+ to-
                                                                                                    kens, and Gemini can reportedly handle several




arXiv:2510.05381v1 [cs.CL] 6 Oct 2025
                                             scale their performance on long-context tasks
                                             performance in line with the context lengths           million tokens (Team et al., 2024). The push to
                                             they support. This gap is commonly attributed          extend context windows of LLMs has raised expec-
                                             to retrieval failures—the models’ inability to         tations for their ability to solve problems over long
                                             identify relevant information in the long inputs.      inputs, such as those that require integrating in-
                                             Accordingly, recent efforts often focus on eval-
                                                                                                    formation across, e.g., multiple books, entire code
                                             uating and improving LLMs’ retrieval perfor-
                                             mance: if retrieval is perfect, a model should,
                                                                                                    repositories, or modeling long-horizon conversa-
                                             in principle, perform just as well on a long in-       tion (Chang et al., 2023; Liu et al., 2024a; Stallone
                                             put as it does on a short one—or should it?            et al., 2024). However, the growing capacity of
                                             This paper presents findings that the answer to        LLMs to process long inputs has not consistently
                                             this question may be negative. Our system-             translated into a corresponding capability to effec-
                                             atic experiments across 5 open- and closed-            tively solve tasks over long contexts (Hengle et al.,
                                             source LLMs on math, question answering, and           2025; Lee et al., 2024; Kuratov et al., 2024, inter
                                             coding tasks reveal that, even when models
                                                                                                    alia). What, then, prevents models from turning
                                             can perfectly retrieve all relevant information,
                                             their performance still degrades substantially         access to information into effective use for problem-
                                             (13.9%–85%) as input length increases but re-          solving over long contexts?
                                             mains well within the models’ claimed lengths.            Recent studies suggest that LLMs approach long-
                                             This failure occurs even when the irrelevant           context tasks through two interleaved processes:
                                             tokens are replaced with minimally distract-           (1) identifying relevant information within the in-
                                             ing whitespace, and, more surprisingly, when           put (commonly referred to as retrieval1 ), and (2)
                                             they are all masked and the models are forced
                                                                                                    using it to solve the problem (Wu et al., 2024c;
                                             to attend only to the relevant tokens. A simi-
                                             lar performance drop is observed when all rel-
                                                                                                    Kuratov et al., 2024; Li et al., 2024a; Zhang et al.,
                                             evant evidence is placed immediately before            2025b, inter alia). This conceptual decomposition
                                             the question. Our findings reveal a previously-        naturally invites the following intuition: if retrieval
                                             unrealized limitation: the sheer length of the         is perfect, a model should, in principle, perform
                                             input alone can hurt LLM performance, inde-            just as well on a long input as it does on a short
                                             pendent of retrieval quality and without any           one. Accordingly, failures in long-context tasks
                                             distraction. They motivate our simple, model-          are often attributed to suboptimal or hallucinated
                                             agnostic mitigation strategy that transforms a
                                                                                                    retrieval. As a result, the ability to identify relevant
                                             long-context task into a short-context one by
                                             prompting the model to recite the retrieved evi-       evidence has been treated as a crucial capability for
                                             dence before attempting to solve the problem.          long-context LLMs and has shaped, at least in part,
                                             On RULER, we observe a consistent improve-             both the evaluation (Kamradt, 2023; Xiao et al.,
                                             ment of GPT-4o up to 4% on an already strong           2024; Mohtashami and Jaggi, 2023; Modarressi
                                             baseline.                                              et al., 2025a; Yu et al., 2025, inter alia) and model
                                        1    Introduction                                              1
                                                                                                         Our use of the term retrieval follows standard practice in
                                                                                                    the long-context LLM literature (Kamradt, 2023; Wu et al.,
                                        Recent large language models (LLMs) have sub-               2024c; Hsieh et al., 2024, inter alia). It refers to a model’s abil-
                                        stantially expanded their context windows. For              ity to attend to and recite specific texts from the context, and
                                                                                                    should not be confused with retrieval in retrieval-augmented
                                            * Equal contribution.                                   generation (RAG), which typically involves search engines.
Figure 1: Extending the input length alone substantially degrades LLM reasoning capability, even if the model is
still able to retrieve the relevant evidence. In this example, inserting 25000 white spaces (with minimal distraction)
does not prevent the model from extracting all conditions and question correctly, but nevertheless causes it to reach
the wrong answer.


designs in recent efforts to improve long-context            question—identical to those in the short-context
LLMs (Yu et al., 2023; Peng et al., 2023; Li et al.,         setting except for the longer distance between the
2023; Xiong et al., 2024; Jin et al., 2024; Fu et al.,       evidence and the question (§4.1).
2024; Ge et al., 2024; Chen et al., 2024; Xu et al.,            These findings reveal a previously-unrealized
2025; Han et al., 2024, inter alia).                         limitation: the sheer length of the input alone can
   This work provides evidence that calls this               hurt LLM performance, independent of retrieval
premise into question. Our systematic, controlled            quality and without any distraction. They motivate
experiments across 5 open- and closed-source mod-            the following hypothesis: even when retrieval is
els on math, question answering, and code gen-               perfect, the model’s performance can still be im-
eration tasks show that even when a model can                proved by limiting the number of tokens in the in-
perfectly retrieve all the evidence—in the strictest         put. Our controlled experiments provide evidence
possible sense, reciting all tokens with 100% ex-            supporting this hypothesis, and yield a simple and
act match—its performance still degrades substan-            effective retrieve-then-reason mitigation strategy
tially as input length increases (§3). For example,          (§5). Specifically, we prompt the model to recite
Llama-3.1-8B Instruct, with a claimed 128K con-              the evidence retrieved from the long context and
text length, is able to retrieve all evidence with           prepend it directly before the question to form a
exact matches for 970 of 1000 MMLU problems                  new, shorter prompt to get the final output; this
(Hendrycks et al., 2021b) extended to 30k tokens             effectively converts the long-context task into a
with irrelevant tokens — matching its retrieval per-         short-context one. Our experiments on GPT-4o
formance on the same problems presented in the               on RULER show that this simple approach consis-
original form with shorter contexts. However, de-            tently improves performance by up to 4% on top of
spite this robustness in retrieval, its accuracy drops       an already high baseline performance.
by 24.2% compared to the short-context case. More               Our findings reveal previously underappreciated
concerningly, this failure occurs even when the ir-          limitations in how current models approach long-
relevant tokens in the long context consist of min-          context tasks. They offer a potential explanation
imally distracting whitespace (Fig. 1; §4.1), and            for a recurring observation in retrieval-augmented
even when the evidence is placed immediately be-             generation (RAG) that performance often saturates
fore the question. Surprisingly, in a separate ex-           or even degrades as more documents are added
periment, we observe a similar performance drop              to the context (Cuconasu et al., 2024; Jin et al.,
even when all irrelevant tokens are masked and               2024; Yu et al., 2024, inter alia), and for recent
the model attends only to the evidence and the               findings that long CoTs can sometimes hurt the
performance (Zeng et al., 2025). These results           et al., 2022; Goldman et al., 2024), when retrieval
call for a rethinking of how long-context capabil-       and aggregation of multiple pieces of evidence
ities are evaluated. In particular, benchmarks that      is required (Wang, 2025; Karpinska et al., 2024;
isolate retrieval as a standalone capability might       Agrawal et al., 2024; Song et al., 2024), when rele-
overestimate progress, as improvements in retrieval      vant passages have low lexical overlap (Modarressi
alone do not necessarily translate into better long-     et al., 2025b), or when the evidence appears near
context performance; instead long-context capabil-       the middle of the context (Liu et al., 2024b). Some
ities should be evaluated holistically. Practically,     studies have also noted that irrelevant tokens can
our proposed mitigation strategy is model-agnostic,      distract the model and impair its reasoning (Shi
simple, and effective.                                   et al., 2023; Wu et al., 2024a).
                                                             A deeper understanding of these failures—
2   Background and Related Work                          and LLMs long-context capabilities in general—
                                                         requires carefully controlled experiments that dis-
Recent work on long-context LLMs has largely             entangle factors such as context length, token-level
followed a dichotomy of long context capabilities:       distraction, and task complexity. To the best of
(1) retrieving relevant information from long in-        our knowledge, such analysis remains scarce, yet
puts, and (2) solving the task using the retrieved       it is essential for uncovering the true limits of cur-
evidence (Qiu et al., 2025; Li et al., 2024a; Zhang      rent models and guiding future efforts. This work
et al., 2025b; Wu et al., 2024c, inter alia). This       takes steps toward that goal through a series of
intuition motivates evaluation methods based on re-      controlled experiments designed to address a cen-
trieval, such as needle-in-the-haystack tests (Kam-      tral question: what prevents a model from solving
radt, 2023) and passkey retrieval (Mohtashami and        a problem when it already has perfect access to
Jaggi, 2023). The core intuition suggests that if a      all the information it needs? While the retrieval
model can accurately retrieve the relevant forma-        performance and the distractions from irrelevant
tion, it should be able to use that information as       content are both important, our findings reveal a
effectively as it would in a short-context setting.      previously overlooked factor: the sheer length of
From this perspective, improvements in retrieval         the context itself. Our findings complement the pre-
are often taken as evidence of progress in long-         vailing conclusions that long-context performance
context capabilities (Peng et al., 2023; Xiong et al.,   is often bottlenecked by retrieval failures or distrac-
2024; Jin et al., 2024; Fu et al., 2024; Chen et al.,    tion.
2024; Xu et al., 2025; Lin et al., 2025, inter alia).
   To better reflect real-world use cases, later         3     Measuring Long-context Performance
benchmarks extend this setup to include reason-                under Perfect Retrieval
ing tasks that require aggregating multiple pieces
of evidence, such as multi-step inference, vari-         To better understand the factors limiting LLMs’
able binding, and multi-document question answer-        long-context performance, §3.1 presents a series
ing (Wang, 2025; Hsieh et al., 2024; Kuratov et al.,     of systematic, controlled experiments designed to
2024; Ling et al., 2024; Minzheng Wang et al.,           answer a simple but fundamental question: When a
2024; Li et al., 2024b; Song et al., 2024; Zhang         model can perfectly retrieve all the information it
et al., 2024a, inter alia). Findings from these eval-    needs, can it solve long-context tasks as effectively
uations show that strong performance on synthetic        as short-context ones? We observe a consistent
retrieval tests does not always translate to more        and substantial performance drop across 5 open
complex long-context tasks (Hengle et al., 2025;         and closed models even when all evidence can be
Lee et al., 2024; An et al., 2024, inter alia), sug-     retrieved with a 100% exact match (§3.2).
gesting a different conclusion that language mod-
                                                         3.1    A Long-Context Synthetic Benchmark
els struggle to use information in long-context in-
                                                                Covering Math, QA, and Coding
puts as effectively as when the information is con-
tained in a short-context (Zhang et al., 2024b; Ku-      This section introduces our experiment setting and
ratov et al., 2024; Zhang et al., 2025a, inter alia).    lays the ground work for onward discussion. Our
These failures are typically attributed to subopti-      synthetic benchmark is constructed by forming
mal retrieval. For example, retrieval performance        long-context tasks from short-context ones, in-
often drops when more distractors are present (Ivgi      spired by recent efforts (Bai et al., 2024; Wu et al.,
2024b; Hu et al., 2024; Zhu et al., 2025). We in-        Task Name       Type         Evidence        Question
clude math, question answering, and code genera-            Variable                 Values of 50    The sum of
                                                                        Variable
tion tasks to make our conclusions more relevant          Summation                    integer        3 random
                                                                        Tracking
                                                           (VarSum)                   variables       variables
to a broad range of application scenarios.
   Figure 2 provides an illustrative example. We                                      Problem
                                                                                     description      Specific
identify two components of each problem: the               GSM8K         Math
                                                                                    with chain-of-    question
evidence and the question. The evidence con-                                        thought steps
tains all the information that the model needs                          Multiple                      Question
                                                                                      Problem
to solve the task, and the question contains the           MMLU         Choice                        and four
                                                                                     description
                                                                         QA                           options
query and format requirements. Both are spe-
cific to the task and will be detailed later in this                                   Function
                                                         HumanEval      Coding       definition w/   Instruction
section. Given a pair of evidence and question,                                       docstring
we insert distraction tokens in between to reach
desired context lengths. This creates input of           Table 1: Summary of our tasks targeting different types
the form: [Evidence] [Distraction Tokens]                of model capacities, with the identification of evidence
[Question]. Intuitively, this setting simulates real-    and question. The test sets of GSM8K, MMLU and
                                                         HumanEval are used.
world scenarios where a user interacts with a chat-
bot over a long dialogue, and the model must re-
trieve evidence from an earlier part of the conver-      code generation (HumanEval; Chen et al., 2021).
sation to answer the current query.                      In addition, we include a synthetic Variable Sum-
   While previous benchmarks increase the diffi-         mation task in order to show whether this degrada-
culty of retrieval through different methods such        tion applies to very simple problems. This task is
as scattering the evidence across the context (Ku-       inspired by Variable Tracking (Hsieh et al., 2024),
ratov et al., 2024; Hsieh et al., 2024), and plac-       Distractor Variable Assignment (Li et al., 2025)
ing the evidence in different positions (Kuratov         and RV-Bench (Hong et al., 2025), and aims to test
et al., 2024; Hsieh et al., 2024; Zhang et al., 2024a;   the model’s ability to perform very basic arithmetic
Minzheng Wang et al., 2024), we aim to make re-          operationss: summing a subset of variables from
trieval as easy as possible to control for perfect       a given list. Table 1 summarizes the evidence and
retrieval in order to answer our RQ. This leads to       question of these tasks.
two of our major design choices: (1) We keep the
evidence in a single consecutive chunk to avoid re-      Measuring retrieval with exact match To quan-
quiring the model to aggregate scattered evidence.       tify retrieval performance, we prompt the model to
(2) We intentionally place the evidence at the begin-    recite both the evidence and the question exactly
ning of the input, which, as the Lost-in-a-Middle        as they appear in the input. Retrieval performance
effect (Liu et al., 2024b) suggest, is the easiest lo-   is measured using exact match, where the model
cation to retrieve; the question is put at the end to    receives a score of zero if there is a difference be-
better simulate real-world applications. In this ex-     tween its output and the original evidence or ques-
periment we follow Kamradt (2023) and use Paul           tion. Note that the retrieval is evaluated separately
Graham Essays (Graham) as the distraction tokens.        from the actual performance evaluation. In the lat-
Our setting generalizes to different evidence loca-      ter set-up, we do not ask the model to recite before
tions and distraction tokens, which we explore later     solving the problem.
in §4.                                                      In this work, we intentionally measure retrieval
                                                         in the strictest possible way to rule out the effect
Diverse tasks covering math, QA, and coding              of retrieval failures as a source of error in problem
To isolate the effect of context length on model         solving, in contrast to existing studies (Li et al.,
performance, we intentionally select tasks that          2024a; Kuratov et al., 2024; Li et al., 2024b; Qiu
are commonly used to evaluate LLMs and on                et al., 2025, inter alia). Although these works re-
which most models perform consistently well, at          port a similar gap between long-context retrieval
least under short-context settings. To cover dif-        and reasoning performance, some compare re-
ferent capabilities, we use the following datasets:      trieval and problem-solving on different tasks; in
math (GSM8K; Cobbe et al., 2021), question an-           such settings, a perfect score on a retrieval task
swering (MMLU; Hendrycks et al., 2021a), and             does not ensure that there are no retrieval failures
Figure 2: Left: In our synthetic benchmark, each long-context problem is created by separating a short-context
problem into evidence and question, and extending the length with distraction tokens. Right: We discuss three types
of distractions in this work, ordered by decreasing strength: Essay tokens (Section 3), Whitespace (Section 4.1), and
masking out all distraction tokens (Section 4.2).


on the actual problem-solving tasks. Others, which          models are able to accurately extract the problem
involve in their settings retrieval, aggregation and        description except for no more than 8.2% of the
relatively simple reasoning over multiple evidence          problems. Note again that the retrieval score is
pieces (needles), suggest multiple causes for the           calculated by exact match and a failure does not
gap, such as the model’s failure to extract or aggre-       necessarily mean the model cannot extract the evi-
gate all needles. In both types of studies, retrieval       dence.
cannot be conclusively excluded as a possible fail-            In contrast, accuracy drops drastically across all
ure mode.                                                   tasks, by a larger margin as opposed to the retrieval
   In contrast, by measuring retrieval on the evi-          score across almost all tasks and context lengths
dence for the exact problems they are tasked to             (except Llama3 on GSM8K with 7k tokens). A
solve, we are allowed to isolate the effect of re-          large portion of the drop in problem solving hap-
trieval failures and conduct a more direct investi-         pens within 7k tokens, well below the limit of ei-
gation of our research question: the effect of the          ther model where retrieval performance starts to
sheer context length on problem solving. To the             degrade. On Var Sum, for example, the number is
best of our knowledge, our work is among the first          59% off the baseline 96% for Llama, and 44% off
attempts to measure long-context performance un-            the 0-context 68% for Mistral, while the retrieval
der explicit control for perfect retrieval.                 scores only drop by 8% and 2% respectively; on
                                                            HumanEval, the retrieval scores for Mistral even
3.2   Performance Drops Despite Perfect                     increase on longer inputs while its accuracy scores
      Retrieval                                             keep decreasing.
Models We choose two open-source mod-
                                                            Discussion Our results confirm that even in the
els, Llama-v3.1-8B-Instruct and Mistral-v0.3-7B-
                                                            cases where a model accurately retrieves all the ev-
Instruct, because of their long-context capability
                                                            idence, it may still fail to solve a long-context task
(with 128K and 32K claimed context lengths re-
                                                            of which it is capable of solving the short-context
spectively) and good performance on short-context
                                                            version. This align with existing ones in reporting a
benchmarks (Meta, 2024; Jiang et al., 2023). Both
                                                            performance drop under long input (Li et al., 2024a;
models are widely used for post-training, while hav-
                                                            Kuratov et al., 2024) while providing fresh insights.
ing different architectures. This choice of the two
                                                            Existing conclusions often entangle retrieval accu-
representative but very different models can help
                                                            racy with task performance. Common settings like
make our conclusions more practically relevant in
                                                            locating relevant info from distracting text and rea-
broader applications.
                                                            soning through aggregated evidence may fail due
Results Fig. 3 shows the results of the retrieval           to retrieval, aggregation (not discussed here), rea-
and problem solving performance. Although there             soning, or the input length itself. This work, to the
exists a drop in retrieval scores, this drop is rela-       best of our knowledge, for the first time, presents
tively marginal until the length reaches 30K tokens.        systematic evidence suggesting that the model’s
In fact, for inputs shorter than 15K tokens, both           capabilities in reasoning, QA, and coding degrade
Figure 3: Evaluation results on Llama3-8B and Mistral-v0.3-7B, with performance accuracy in problem solving
(Accuracy) and retrieval scores measured by Exact Match (Retrieval). "Context length" refers to the total number
of input tokens for each problem, which is crafted by inserting PaulGrahamEssay tokens between evidence and
question (as illustrated in Fig. 2). See Appendix for detailed numbers.


with longer inputs and contribute to their failures,         4.1   Performance Degradation with Minimum
even when retrieval is perfect. Our findings never                 Distraction
seek to diminish the importance of the retrieval;            To reduce the distraction from irrelevant tokens, we
rather, by simulating an “upper bound” — perfect             modify the benchmark design in §3.1 , by replac-
retrieval — they raise a complementary question              ing the natural language tokens with whitespace;
that is often overlooked: in addition to improving           all other settings are kept the same. We intuitively
models’ ability to retrieve the right information, we        choose whitespace, since it generally carries mini-
must also ask can the model still use that informa-          mum information and is a natural separator, creat-
tion effectively in long-context settings?                   ing least distraction (Zhang et al., 2025c).
    Model        Task         0      7500    15000   30000
                                                             Llama and Mistral Fig. 4(a) shows our results
                 VarSum      100.0   0.0      0.0    0.0
                 GSM8K        87.8   -7.0    -8.5    -7.0
                                                             for Llama and Mistral. Although these results gen-
    GPT-4o
                 MMLU         82.4   -2.1    -0.3    -1.0    erally reflect an improvement compared to those
                 HumanEval    68.3   0.0      0.0    -3.1
                                                             under the essay distraction in the previous section
                 VarSum      90.2     -0.6    -5.4    -4.8
    Claude-3.5   GSM8K       95.3     -3.8    -5.2    -6.0   (Fig. 3), we can still see a substantial drop in per-
                 MMLU        82.2    -41.7   -38.8   -67.6
                 HumanEval   90.2     -0.6    -5.4    -4.8   formance for both models and all tasks: at least 7%
                 VarSum      100.0    0.0     0.0    0.0     at 30K space tokens (as in Llama-GSM8K), and
    Gemini
                 GSM8K        83.2   +7.7    +8.6    +6.2    more significant drops, notably including a 48%
                 MMLU         81.9    -3.0   -3.5    -3.9
                 HumanEval    86.0   -11.0   -2.5    -1.8    drop for Llama on VarSum and 30% for Mistral on
                                                             GSM8K.
Table 2: Performance drop across different lengths
on selected closed-source models, with corresponding         Closed-source Models We also test three closed-
numbers of whitespace tokens between evidence and            source models: GPT4o (OpenAI, 2024) , Claude-
question.                                                    3.7-Sonnet(Anthropic, 2024) and Gemini-2.0 (Has-
                                                             sabis and Kavukcuoglu, 2024) on our selected
                                                             tasks. Results are shown in Table 2. We observe
4     Models Struggle Even Without
                                                             a very different pattern with these models from
      Distraction
                                                             their smaller open-source counterparts. They ex-
This section aims to answer What prevents a model            perience a smaller drop across increased context
from effectively using information it has success-           lengths. For VarSum, both GPT-4o and Gemini-
fully retrieved? In addition to the distraction from         2.0 achieve perfect performance throughout. The
the irrelevant tokens, which aligns with existing            closed-source models generally exhibit more ro-
observations (Shi et al., 2023; Wu et al., 2024a),           bustness than the open-source ones in terms of the
we reveal a surprising finding: the sheer length of          negative impact of context lengths. However, sub-
the context alone can negatively impact the model’s          stantial and mostly consistent degradation is still
performance, even when there is little (§4.1) to no          observed in most models and tasks, despite varying
(§4.2) distraction.                                          trends among tasks - with the notable exception
Figure 4: Performance across different context lengths on Llama-3-8B Instruct and Mistral-v0.3-7B-Instruct, with
corresponding numbers of whitespace tokens inserted for minimum distraction. (a, Left) Whitespaces are inserted
between evidence and question. (b, Right) Whitespaces are inserted before evidence, and question adjacent to
evidence.


of Gemini on GSM8K, where performance at 30K              text size. Now, we take one step further and seek
actually improves by 8.6%, and HumanEval, where           no distraction, by masking all distraction tokens
the performance improves after a certain length in        when calculating attention for our targeted open-
some cases (15K vs 7K for Gemini, for example).           source models, Llama and Mistral. Effectively, the
   To determine if context length itself is the factor,   input to the model becomes [Evidence] [Masks]
we also need to control the relative distance be-         [Question], where the model attends only to the
tween evidence and question, as existing works (Li        evidence and the question, identical to the short-
et al., 2024a; An et al., 2024) suggest that it may       context setting except for the increased distance be-
affect performance drop. Therefore, we move the           tween them introduced by the masked tokens. The
evidence back to the end of the input, right before       results are in Table 3. Surprisingly, yet still in tune
the question, so that the distance does not change        with our expectations, we still observe a consis-
with input size. Our results are shown in Fig. 4(b),      tent performance drop, which reaches at least 7.9%
where a substantial drop is observed despite occa-        for both models at 30K masked distraction tokens.
sional fluctuations: up to 17% for Mistral and 20%        Some drops are even larger compared to when we
for Llama under 30K space tokens.                         fill the context with space: for HumanEval, Llama3
   Previous observations like Lost-in-the-middle          suffers a 50% drop with masking compared to that
(Liu et al., 2024b) acknowledge the affect of evi-        of only 19.4% with space.
dence position in long-context performance, espe-
                                                            Model     Task          0    3750    7500    15000   30000
cially when the evidence is in the middle of the
                                                                      VarSum      97.0   -11.0   -35.0   -24.0   -50.0
text; on the other hand, our results prove that the                   GSM8K       86.1    -1.7    -3.3    -4.3   -19.6
                                                            Llama3
performance degradation is directly related to the                    MMLU        62.8   -11.3   -15.9   -15.5   -21.1
                                                                      HumanEval   57.3    -5.5   -22.0   -16.5   -50.0
input length alone, regardless of the relative posi-
                                                                      VarSum      66.0    -5.0   -11.0   -19.0   -34.0
tion between evidence and question. In fact, the            Mistral
                                                                      GSM8K       64.5    -2.1    -4.8    -8.2   -15.1
                                                                      MMLU        53.8    -4.7    -7.5   -11.0   -11.8
degradation still happens when the evidence is put                    HumanEval   34.8    -7.3    -8.5   -10.4    -7.9
in the best positions possible, the beginning and
the end of the text, and that further strengthens that    Table 3: Llama-3 and Mistral still suffer a performance
the sheer length of input is a decisive factor to the     drop with increased length even when all distractions
degradation.                                              are masked. The numbers 0, 3750, etc. are lengths of
                                                          masked distraction in tokens.
4.2   Eliminating Distraction Completely with
      Masking                                             Discussion Through these settings, we feel more
The previous experiment with whitespace already           confident to conclude that long-context language
provides initial implication that with minimal dis-       models suffer a common performance degradation
traction, the models are still hurt by increased con-     when solving long-context tasks, even with perfect
retrieval, even with minimum or zero distraction.
Our conclusion suggests limitations for practical
applications. For example, in typical scenarios like
chatbot dialogues, even when the question immedi-
ately follows its evidence or evidence is pinpointed,
longer input may still lead to unexpected failures.
Our finding also provides insight for the actual
mitigation of the long-context degradation. One in-
centive that naturally emerges is to simply shorten        Figure 5: Our strategy retrieves evidence to shorten
the length of the input context. In the next section,      the context length before solving the task.
we shall present a proof-of-concept solution based
on this idea.                                              problem and a number of potentially related doc-
                                                           uments, and are required to retrieve the answer
5   Shortening Input Through Retrieval: A                  from one or more of the documents. We com-
    Simple Fix                                             pare our strategy against the baseline method where
Having learned the negative impact of the sheer            the model is directly asked to answer the question
length of the context (§4), we naturally arrive at the     based on the input.
following hypothesis: Even when retrieval is per-             On our synthetic benchmark, as shown in Ta-
fect, a model’s performance can still be improved          ble 4, with our method, Mistral-v0.3-7B Instruct
by limiting the number of tokens in the input.             achieves a substantial performance boost under
   This section introduces a simple, model-                longer contexts without excessive prompt engineer-
agnostic, and effective mitigation strategy for cases      ing, with a gap of less than 10% and a 30% boost
where accurate retrieval—though not necessarily            until the input size reaches 26K.
perfect—can be achieved. We then present experi-              On QA1 and QA2 tasks of RULER, we experi-
mental results that support the above hypothesis.          ment with GPT-4o, taking advantage of its retrieval
                                                           capabilities. As shown in Section 5, under varying
Retrieve then Solve Given a long-context input             context lengths ranging from 128K to 4K tokens,
problem, our strategy first prompts the model to           while the baseline already achieves strong perfor-
retrieve and recite all relevant information from          mance on QA1 (88.2–90.4%), our method yields
the input context. This recited evidence is then           consistent improvements, reaching 92.2% at 4K.
concatenated with the original problem statement           Our method achieves a larger improvement on QA2
to form a new, shorter prompt. The model solves            by maximum 4% at 32K.
the problem based solely on the recited evidence,
without having the long context as part of its input,          Length       0    3750   7500   15000   26250
similarly to starting a new chat session in ChatGPT            Baseline   70.6   49.3   43.4    41.6    35.5
(see Fig. 5 for an illustrative example). This effec-           Ours      76.2   71.4   66.7    69.1    66.7
tively turns a long-context task into a short-context
                                                           Table 4: On our synthetic benchmark with essay dis-
one using an additional prompt.
                                                           tractions, we improve performance of Mistral-v0.3-7B
   This approach is related to Li et al. (2024a),          Instruct by up to 31.2% on GSM8K.
which improves the model by training it to align
to both retrieval and reasoning objectives. Our               Our results suggests that this simple and model-
method, in contrast, does not address the retrieval        agnostic approach can enhance a model’s ability to
problem itself; rather, with an explicit retrieval step,   make use of the information they can accurately re-
it assumes accurate retrieval as a prerequisite.           trieve from long contexts. In doing so, it helps close
Experiments We evaluate our strategy on two                the gap between improvements in retrieval perfor-
benchmarks: (1) our synthetic benchmark under              mance and actual gains on long-context tasks.
the initial setting, where we insert Essay tokens
                                                           6   Discussion
between evidence and question of GSM8K prob-
lems. (2) Two QA tasks, QA1 and QA2, of RULER              Our observations on the performance drop, even
(Hsieh et al., 2024), an established long-context          with masking, along with the relatively steady per-
benchmark, in which models are provided with a             formance of closed-source models, are related to
    Method     Task   128K   64K    32K    16K    8K     4K     retrieval and problem solving, and encourage more
    Baseline
               QA1    88.2   87.8   87.8   88.8   87.2   90.4   consideration on future model designs and evalua-
               QA2    63.2   67.0   68.4   69.4   71.4   71.2
                                                                tions. Our simple yet effective strategy shows that
               QA1    88.2   88.4   88.6   89.8   89.8   92.2
    Ours                                                        the degradation can be mitigated through reducing
               QA2    65.4   70.6   72.4   72.8   74.0   73.2
                                                                the context length, serving as an initial attempt in
Table 5: Our method consistently improves the perfor-           bridging the gap between retrieval and long-context
mance of GPT-4o on tasks QA1 and QA2 of the RULER               performance.
benchmark.
                                                                Limitations
findings from (Li et al., 2024a; An et al., 2024)               The conclusions of this work are only based on two
which attribute the drop to a distribution bias with            open-source models, three closed-source models
position introduced during training. While An et al.            and 4 tasks, despite consciously selecting those
(2024) targets the drop in retrieval and Li et al.              that are more representative. We did not run ex-
(2024a) addresses the long-context performance as               periments for some combinations of settings, such
a whole, our work further shows that this cause                 as retrieval on closed-source models (due to these
also applies to the degradation caused by the length            models occasionally refusing to recite evidence un-
itself, regardless of retrieval or distraction strength.        der a long input).
   Our results further imply that the previous two-                The method proposed in Section 5 has limited
part decomposition of long-context problem solv-                use case. It requires perfect retrieval, which is
ing into retrieval and problem solving (Qiu et al.,             already hard in many real-world tasks that feature
2025; Li et al., 2024a; Zhang et al., 2025b) is in-             retrieval settings harder than in our synthetic data.
conclusive, urging researchers to further explore               We did not report results for open-source models on
the underlying mechanisms. The current effort to                RULER, due to the fact that the failure of retrieval
independently focus on improving models’ long-                  directly causes a performance drop (compared to
context retrieval and short-context capacities at               baseline), and it is not our focus in this paper to
training (Meta, 2024; Chen Wu and Yin Song and                  address this type of failure.
Eden Duthie, 2024; Yang et al., 2025; AI et al.,
2024) may not fully translate to an overall improve-            Declaration of generative AI and
ment in long-context ability: failure is possible               AI-assisted technologies
despite the model excelling in both. Our conclu-                While preparing this work, we used OpenAI’s
sion encourages a more comprehensive evaluation                 Codex, GPT-4o, o3 and ChatGPT 5 to assist with
beyond focusing on retrieval, with a more fine-                 coding, as well as perform spell/grammar check,
grained analysis to precisely separate each failure             word selection, and rephrasing in paper writing.
mode.                                                           We inspected the generated contents and edited
   Our conclusion supplements existing observa-                 them as needed. We take full responsibility for the
tions for practical applications. It supports previ-            content of this work.
ous findings (e.g., Li et al. 2024c; Yu et al. 2024)
that RAG suffers from retrieving too many docu-                 Acknowledgments
ments. It also aligns with Dai et al. 2025; Zeng et al.
2025, which argue that generating excessively long              This research was supported by the Amazon-
CoTs can hurt reasoning models, despite being a                 Illinois Center on AI for Interactive Conversational
common strategy.                                                Experiences (AICE Center). E.A.H. acknowledges
                                                                support from NSF grants OAC-2514142 and OAC-
7     Conclusion                                                2209892. This work was supported by Labora-
                                                                tory Directed Research and Development (LDRD)
In this work, we expose a previously noticed but un-            funding from Argonne National Laboratory, pro-
explored limitation: the performance degradation                vided by the Director, Office of Science, of the U.S.
of language models may be attributed to the length              Department of Energy under Contract No. DE-
of the input itself, even when the model is able to re-         AC02-06CH11357. An award for computer time
trieve all relevant information, and all distractions           was provided by the U.S. Department of Energy’s
are removed. Our findings challenge the popular                 Innovative and Novel Computational Impact on
view of decomposing long-context task solving into              Theory and Experiment (INCITE) Program. This
research used supporting resources at the Argonne          2021. Evaluating large language models trained on
and the Oak Ridge Leadership Computing Facil-              code. Licensed under the MIT License.
ities. The Argonne Leadership Computing Facil-           Yukang Chen, Shengju Qian, Haotian Tang, Xin Lai,
ity at Argonne National Laboratory is supported            Zhijian Liu, Song Han, and Jiaya Jia. 2024. Longlora:
by the Office of Science of the U.S. DOE under             Efficient fine-tuning of long-context large language
Contract No. DE-AC02-06CH11357. The Oak                    models. Preprint, arXiv:2309.12307.
Ridge Leadership Computing Facility at the Oak           Chen Wu and Yin Song and Eden Duthie. 2024. aws-
Ridge National Laboratory is supported by the Of-          prototyping/MegaBeam-Mistral-7B-512k.
fice of Science of the U.S. DOE under Contract           Karl Cobbe, Vineet Kosaraju, Mohammad Bavarian,
No. DE-AC05-00OR22725. This research used                  Mark Chen, Heewoo Jun, Lukasz Kaiser, Matthias
both the DeltaAI advanced computing and data re-           Plappert, Jerry Tworek, Jacob Hilton, Reiichiro
source, which is supported by the National Science         Nakano, Christopher Hesse, and John Schulman.
                                                           2021. Training verifiers to solve math word prob-
Foundation (award OAC 2320345) and the State               lems. Preprint, arXiv:2110.14168. The GSM8K
of Illinois, and the Delta advanced computing and          dataset is licensed under the MIT License.
data resource which is supported by the National
                                                         Florin Cuconasu, Giovanni Trappolini, F. Siciliano, Si-
Science Foundation (award OAC 2005572) and the              mone Filice, Cesare Campagnano, Yoelle Maarek,
State of Illinois. Delta and DeltaAI are joint efforts      Nicola Tonellotto, and Fabrizio Silvestri. 2024. The
of the University of Illinois Urbana-Champaign              power of noise: Redefining retrieval for rag systems.
and its National Center for Supercomputing Appli-          Proceedings of the 47th International ACM SIGIR
                                                           Conference on Research and Development in Infor-
cations.
                                                            mation Retrieval.
                                                         Muzhi Dai, Chenxu Yang, and Qingyi Si. 2025. S-grpo:
References                                                Early exit via reinforcement learning in reasoning
                                                          models. Preprint, arXiv:2505.07686.
Ameeta Agrawal, Andy Dang, Sina Bagheri Nezhad,
 Rhitabrat Pokharel, and Russell Scheinberg. 2024.       Yao Fu, Rameswar Panda, Xinyao Niu, Xiang Yue, Han-
 Evaluating multilingual long-context models for re-       naneh Hajishirzi, Yoon Kim, and Hao Peng. 2024.
 trieval and reasoning. Preprint, arXiv:2409.18006.        Data engineering for scaling language models to 128k
                                                           context. Preprint, arXiv:2402.10171.
01. AI, :, Alex Young, Bei Chen, Chao Li, Chen-
  gen Huang, Ge Zhang, Guanwei Zhang, Heng Li,           Suyu Ge, Xihui Lin, Yunan Zhang, Jiawei Han, and Hao
  Jiangcheng Zhu, Jianqun Chen, Jing Chang, Kaidong        Peng. 2024. A little goes a long way: Efficient long
  Yu, Peng Liu, Qiang Liu, Shawn Yue, Senbin               context training and inference with partial contexts.
  Yang, Shiming Yang, Tao Yu, and 13 others. 2024.         Preprint, arXiv:2410.01485.
  Yi: Open foundation models by 01.ai. Preprint,
  arXiv:2403.04652.                                      Omer Goldman, Alon Jacovi, Aviv Slobodkin, Aviya
                                                          Maimon, Ido Dagan, and Reut Tsarfaty. 2024. Is it re-
Chenxin An, Jun Zhang, Ming Zhong, Lei Li, Shansan        ally long context if all you need is retrieval? towards
  Gong, Yao Luo, Jingjing Xu, and Lingpeng Kong.          genuinely difficult long context NLP. In Proceed-
  2024. Why does the effective context length of llms     ings of the 2024 Conference on Empirical Methods in
  fall short? Preprint, arXiv:2410.18745.                 Natural Language Processing, pages 16576–16586,
                                                          Miami, Florida, USA. Association for Computational
Anthropic. 2024. Introducing the next generation of       Linguistics.
  claude. Accessed: 2025-05-18.
                                                         Paul Graham. Paul graham. https://github.com/
Yushi Bai, Xin Lv, Jiajie Zhang, Yuze He, Ji Qi, Lei       ofou/graham-essays.
  Hou, Jie Tang, Yuxiao Dong, and Juanzi Li. 2024.
  Longalign: A recipe for long context alignment of      Chi Han, Qifan Wang, Hao Peng, Wenhan Xiong,
  large language models. ArXiv, abs/2401.18058.            Yu Chen, Heng Ji, and Sinong Wang. 2024. Lm-
                                                           infinite: Zero-shot extreme length generalization for
Yapei Chang, Kyle Lo, Tanya Goyal, and Mohit Iyyer.        large language models. Preprint, arXiv:2308.16137.
  2023. Booookscore: A systematic exploration of
  book-length summarization in the era of llms. ArXiv,   Demis Hassabis and Koray Kavukcuoglu. 2024. Intro-
  abs/2310.00785.                                          ducing gemini 2.0: our new ai model for the agentic
                                                           era. Accessed: 2025-05-18.
Mark Chen, Jerry Tworek, Heewoo Jun, Qiming Yuan,
 Henrique Ponde de Oliveira Pinto, Jared Kaplan,         Dan Hendrycks, Collin Burns, Steven Basart, Andy Zou,
 Harri Edwards, Yuri Burda, Nicholas Joseph, Greg          Mantas Mazeika, Dawn Song, and Jacob Steinhardt.
 Brockman, Alex Ray, Raul Puri, Gretchen Krueger,          2021a. Measuring massive multitask language under-
 Michael Petrov, Heidy Khlaaf, Girish Sastry, Pamela       standing. Preprint, arXiv:2009.03300. The MMLU
 Mishkin, Brooke Chan, Scott Gray, and 39 others.          dataset is licensed under the MIT License.
Dan Hendrycks, Collin Burns, Saurav Kadavath, Akul        Jinhyuk Lee, Anthony Chen, Zhuyun Dai, Dheeru Dua,
  Arora, Steven Basart, Eric Tang, Dawn Song, and            Devendra Singh Sachan, Michael Boratko, Yi Luan,
  Jacob Steinhardt. 2021b. Measuring mathemati-              Sébastien M. R. Arnold, Vincent Perot, Siddharth
  cal problem solving with the math dataset. arXiv           Dalmia, Hexiang Hu, Xudong Lin, Panupong Pasu-
  preprint arXiv:2103.03874.                                 pat, Aida Amini, Jeremy R. Cole, Sebastian Riedel,
                                                             Iftekhar Naim, Ming-Wei Chang, and Kelvin Guu.
Amey Hengle, Prasoon Bajpai, Soham Dan, and Tan-             2024. Can long-context language models subsume
 moy Chakraborty. 2025. Can llms reason over ex-             retrieval, rag, sql, and more? ArXiv, abs/2406.13121.
 tended multilingual contexts? towards long-context
 evaluation beyond retrieval and haystacks. Preprint,     Belinda Z. Li, Been Kim, and Zi Wang. 2025. Quest-
 arXiv:2504.12845.                                          bench: Can llms ask the right question to ac-
                                                            quire information in reasoning tasks? Preprint,
Zijin Hong, Hao Wu, Su Dong, Junnan Dong, Yilin             arXiv:2503.22674.
   Xiao, Yujing Zhang, Zhu Wang, Feiran Huang, Linyi
   Li, Hongxia Yang, and Xiao Huang. 2025. Bench-         Dacheng Li, Rulin Shao, Anze Xie, Ying Sheng, Lian-
   marking large language models via random variables.      min Zheng, Joseph Gonzalez, Ion Stoica, Xuezhe Ma,
   Preprint, arXiv:2501.11790.                              and Hao Zhang. 2023. How long can context length
                                                            of open-source LLMs truly promise? In NeurIPS
Cheng-Ping Hsieh, Simeng Sun, Samuel Kriman, Shan-          2023 Workshop on Instruction Tuning and Instruction
  tanu Acharya, Dima Rekesh, Fei Jia, Yang Zhang,           Following.
  and Boris Ginsburg. 2024. Ruler: What’s the real
  context size of your long-context language models?      Huayang Li, Pat Verga, Priyanka Sen, Bowen Yang,
  arXiv preprint arXiv:2404.06654. This work is li-         Vijay Viswanathan, Patrick Lewis, Taro Watanabe,
  censed under the Apache License 2.0.                      and Yixuan Su. 2024a. Alr2 : A retrieve-then-
                                                            reason framework for long-context question answer-
Zhiyuan Hu, Yuliang Liu, Jinman Zhao, Suyuchen              ing. Preprint, arXiv:2410.03227.
  Wang, Yan Wang, Wei Shen, Qing Gu, Anh Tuan
  Luu, See-Kiong Ng, Zhiwei Jiang, and Bryan Hooi.        Mo Li, Songyang Zhang, Yunxin Liu, and Kai Chen.
  2024. Longrecipe: Recipe for efficient long con-         2024b. Needlebench: Can llms do retrieval and
  text generalization in large language models. ArXiv,     reasoning in 1 million context window? Preprint,
  abs/2409.00509.                                          arXiv:2407.11963.
Maor Ivgi, Uri Shaham, and Jonathan Berant. 2022. Ef-     Xinze Li, Yixin Cao, Yubo Ma, and Aixin Sun. 2024c.
  ficient long-text understanding with short-text mod-      Long context vs. rag for llms: An evaluation and
  els. Preprint, arXiv:2208.00748.                          revisits. Preprint, arXiv:2501.01880.
Albert Q. Jiang, Alexandre Sablayrolles, Arthur Men-      Xihui Lin, Yunan Zhang, Suyu Ge, Liliang Ren,
  sch, Chris Bamford, Devendra Singh Chaplot, Diego         Barun Patra, Vishrav Chaudhary, Hao Peng, and
  de las Casas, Florian Bressand, Gianna Lengyel, Guil-     Xia Song. 2025. S2-attention: Hardware-aware
  laume Lample, Lucile Saulnier, Lélio Renard Lavaud,       context sharding among attention heads. Preprint,
  Marie-Anne Lachaux, Pierre Stock, Teven Le Scao,          arXiv:2407.17678.
  Thibaut Lavril, Thomas Wang, Timothée Lacroix,
  and William El Sayed. 2023. Mistral 7b. Preprint,       Zhan Ling, Kang Liu, Kai Yan, Yifan Yang, Weijian Lin,
  arXiv:2310.06825.                                         Ting-Han Fan, Lingfeng Shen, Zhengyin Du, and
                                                            Jiecao Chen. 2024. Longreason: A synthetic long-
Bowen Jin, Jinsung Yoon, Jiawei Han, and Sercan Ö.          context reasoning benchmark via context expansion.
  Arik. 2024. Long-context llms meet rag: Over-             arXiv preprint arXiv:2501.15089.
  coming challenges for long inputs in rag. ArXiv,
  abs/2410.05983.                                         Jiawei Liu, Jia Le Tian, Vijay Daita, Yuxiang Wei,
                                                             Yifeng Ding, Yuhan Katherine Wang, Jun Yang, and
Gregory Kamradt. 2023. Needle in a haystack -                Lingming Zhang. 2024a. Repoqa: Evaluating long
  pressure testing llms. https://github.com/                 context code understanding. ArXiv, abs/2406.06025.
  gkamradt/LLMTest_NeedleInAHaystack/tree/
  7b90d285651b68d39a94f3d3bd3672f84192c989.               Nelson F. Liu, Kevin Lin, John Hewitt, Ashwin Paran-
                                                            jape, Michele Bevilacqua, Fabio Petroni, and Percy
Marzena Karpinska, Katherine Thai, Kyle Lo,                 Liang. 2024b. Lost in the middle: How language
 Tanya Goyal, and Mohit Iyyer. 2024.         One            models use long contexts. Transactions of the Asso-
 thousand and one pairs: A "novel" challenge                ciation for Computational Linguistics, 12:157–173.
 for long-context language models.       Preprint,
 arXiv:https://arxiv.org/abs/2406.16264.                  Meta. 2024. The llama 3 herd of models. Preprint,
                                                           arXiv:2407.21783.
Yuri Kuratov, Aydar Bulatov, Petr Anokhin, Ivan Rod-
  kin, Dmitry Sorokin, Artyom Sorokin, and Mikhail        Longze Chen Minzheng Wang, Cheng Fu, Shengyi Liao,
  Burtsev. 2024. Babilong: Testing the limits of llms       Xinghua Zhang, Bingli Wu, Haiyang Yu, Nan Xu,
  with long context reasoning-in-a-haystack. Preprint,      Lei Zhang, Run Luo, Yunshui Li, Min Yang, Fei
  arXiv:2406.10149.                                         Huang, and Yongbin Li. 2024. Leave no document
  behind: Benchmarking long-context llms with ex-           Siye Wu, Jian Xie, Jiangjie Chen, Tinghui Zhu, Kai
  tended multi-doc qa. In Proceedings of EMNLP,               Zhang, and Yanghua Xiao. 2024a. How easily do
  pages 5627–5646.                                            irrelevant inputs skew the responses of large language
                                                              models? Preprint, arXiv:2404.03302.
Ali Modarressi, Hanieh Deilamsalehy, Franck Der-
  noncourt, Trung Bui, Ryan A. Rossi, Seunghyun             Wenhao Wu, Yizhong Wang, Yao Fu, Xiang Yue, Dawei
  Yoon, and Hinrich Schütze. 2025a. Nolima: Long-             Zhu, and Sujian Li. 2024b. Long context align-
  context evaluation beyond literal matching. Preprint,       ment with short instructions and synthesized posi-
  arXiv:2502.05167.                                           tions. ArXiv, abs/2405.03939.
Ali Modarressi, Hanieh Deilamsalehy, Franck Dernon-         Wenhao Wu, Yizhong Wang, Guangxuan Xiao, Hao
  court, Trung Bui, Ryan A. Rossi, Seunghyun Yoon,           Peng, and Yao Fu. 2024c. Retrieval head mecha-
  and Hinrich Schütze. 2025b. Nolima: Long-context           nistically explains long-context factuality. Preprint,
  evaluation beyond literal matching. In Forty-second        arXiv:2404.15574.
  International Conference on Machine Learning.
                                                            Chenghao Xiao, G Thomas, Hudson Noura, and
Amirkeivan Mohtashami and Martin Jaggi. 2023. Land-           Al Moubayed. 2024. Rar-b: Reasoning as retrieval
  mark attention: Random-access infinite context              benchmark. ArXiv, abs/2404.06347.
  length for transformers. Preprint, arXiv:2305.16300.
                                                            Zheyang Xiong, Vasileios Papageorgiou, Kangwook
OpenAI. 2024. Gpt-4 technical report.          Preprint,      Lee, and Dimitris Papailiopoulos. 2024. From arti-
  arXiv:2303.08774.                                           ficial needles to real haystacks: Improving retrieval
                                                              capabilities in llms by finetuning on synthetic data.
Bowen Peng, Jeffrey Quesnelle, Honglu Fan, and En-            ArXiv, abs/2406.19292.
  rico Shippole. 2023. Yarn: Efficient context win-
  dow extension of large language models. Preprint,         Chejian Xu, Wei Ping, Peng Xu, Zihan Liu, Boxin
  arXiv:2309.00071.                                           Wang, Mohammad Shoeybi, Bo Li, and Bryan Catan-
                                                              zaro. 2025. From 128k to 4m: Efficient training of
Yifu Qiu, Varun Embar, Yizhe Zhang, Navdeep Jaitly,           ultra-long context large language models. Preprint,
  Shay B. Cohen, and Benjamin Han. 2025. Eliciting            arXiv:2504.06214.
  in-context retrieval and reasoning for long-context
  large language models. Preprint, arXiv:2501.08248.        An Yang, Anfeng Li, Baosong Yang, Beichen Zhang,
                                                              Binyuan Hui, Bo Zheng, Bowen Yu, Chang Gao,
Freda Shi, Xinyun Chen, Kanishka Misra, Nathan                Chengen Huang, Chenxu Lv, Chujie Zheng, Day-
  Scales, David Dohan, Ed H. Chi, Nathanael Schärli,          iheng Liu, Fan Zhou, Fei Huang, Feng Hu, Hao
  and Denny Zhou. 2023. Large language models can             Ge, Haoran Wei, Huan Lin, Jialong Tang, and 41
  be easily distracted by irrelevant context. In Proceed-     others. 2025. Qwen3 technical report. Preprint,
  ings of the 40th International Conference on Machine        arXiv:2505.09388.
  Learning, volume 202 of Proceedings of Machine
  Learning Research, pages 31210–31227. PMLR.               Tan Yu, Anbang Xu, and Rama Akkiraju. 2024. In
                                                              defense of rag in the era of long-context language
Mingyang Song, Mao Zheng, and Xuan Luo. 2024.                 models. Preprint, arXiv:2409.01666.
  Counting-stars: A multi-evidence, position-aware,
  and scalable benchmark for evaluating long-context        Yifei Yu, Qian-Wen Zhang, Lingfeng Qiao, Di Yin,
  large language models. Preprint, arXiv:2403.11802.          Fang Li, Jie Wang, Zengxi Chen, Suncong Zheng,
                                                              Xiaolong Liang, and Xing Sun. 2025. Sequential-
Matt Stallone, Vaibhav Saxena, Leonid Karlinsky, Brid-        niah: A needle-in-a-haystack benchmark for extract-
 get McGinn, Tim Bula, Mayank Mishra, Adri-                   ing sequential needles from long contexts. Preprint,
 ana Meza Soria, Gaoyuan Zhang, Aditya Prasad,                arXiv:2504.04713.
 Yikang Shen, Saptha Surendran, Shanmukha C. Gut-
 tula, Hima Patel, Parameswaran Selvam, Xuan-Hong           Yijiong Yu, Yongfeng Huang, Zhixiao Qi, and Zhe Zhou.
 Dang, Yan Koyfman, Atin Sood, Rogério Feris, Nir-             2023. Training with "paraphrasing the original text"
 mit Desai, and 3 others. 2024. Scaling granite code           teaches llm to better retrieve in long-context tasks. In
 models to 128k context. ArXiv, abs/2407.13739.               AAAI Conference on Artificial Intelligence.
Gemini Team, Petko Georgiev, Ving Ian Lei, Ryan             Zhiyuan Zeng, Qinyuan Cheng, Zhangyue Yin, Yun-
  Burnell, Libin Bai, Anmol Gulati, Garrett Tanzer,           hua Zhou, and Xipeng Qiu. 2025. Revisiting the
  Damien Vincent, Zhufeng Pan, Shibo Wang, Soroosh            test-time scaling of o1-like models: Do they truly
  Mariooryad, Yifan Ding, Xinyang Geng, Fred Al-              possess test-time scaling capabilities? Preprint,
  cober, Roy Frostig, Mark Omernick, Lexi Walker,             arXiv:2502.12215.
  Cosmin Paduraru, Christina Sorokin, and 1118 oth-
  ers. 2024. Gemini 1.5: Unlocking multimodal un-           Gongbo Zhang, Zihan Xu, Qiao Jin, Fangyi Chen, Yilu
  derstanding across millions of tokens of context.           Fang, Yi Liu, Justin F Rousseau, Ziyang Xu, Zhiy-
  Preprint, arXiv:2403.05530.                                 ong Lu, Chunhua Weng, and 1 others. 2025a. Lever-
                                                              aging long context in retrieval augmented language
Yidong Wang. 2025. Reasoning on multiple needles in           models for medical question answering. npj Digital
  a haystack. Preprint, arXiv:2504.04150.                     Medicine, 8(1):239.
Xinrong Zhang, Yingfa Chen, Shengding Hu, Zihang
  Xu, Junhao Chen, Moo Hao, Xu Han, Zhen Thai,           # Problem Description
  Shuo Wang, Zhiyuan Liu, and Maosong Sun. 2024a.
  ∞Bench: Extending long context evaluation beyond       {problem description}
  100K tokens. In Proceedings of the 62nd Annual         # Analysis
  Meeting of the Association for Computational Lin-      {cot}
  guistics (Volume 1: Long Papers), pages 15262–         # Others
  15277, Bangkok, Thailand. Association for Compu-
  tational Linguistics.                                  {distraction}
                                                         # Question
Yuwei Zhang, Jayanth Srinivasa, Gaowen Liu, and          {question}
  Jingbo Shang. 2025b. Attention reveals more
  than tokens: Training-free long-context reason-        # Answer
  ing with attention-guided retrieval.   Preprint,       Let’s first recite “# Problem Description”, “# Anal-
  arXiv:2503.09819.                                      ysis” and “# Question” word by word, and then
Ze Yu Zhang, Arun Verma, Finale Doshi-Velez, and         think and answer in the “## Answer” subsection.
  Bryan Kian Hsiang Low. 2025c. Understand-              Your response will be compared to the original
  ing the relationship between prompts and response      question using exact match. When reciting, do not
  uncertainty in large language models. Preprint,        alter the original text.
  arXiv:2407.14845.
                                                         ## Problem Description
Zhenyu Zhang, Runjin Chen, Shiwei Liu, Zhewei
  Yao, Olatunji Ruwase, Beidi Chen, Xiaoxia Wu,          Figure 7: Prompt for GSM8K Problems, Retrieval Task.
  and Zhangyang Wang. 2024b. Found in the mid-
  dle: How language models use long contexts bet-
  ter via plug-and-play positional encoding. Preprint,
  arXiv:2403.04797.
                                                         # Problem Description
Wenhao Zhu, Pinzhen Chen, Hanxu Hu, Shujian Huang,
  Fei Yuan, Jiajun Chen, and Alexandra Birch. 2025.      {evidence}
  Generalizing from short to long: Effective data syn-   # Others
  thesis for long-context instruction tuning. ArXiv,     {distraction}
  abs/2502.15592.                                        # Question
A     Appendix                                           {question}
                                                         # Answer
A.1    System Prompt                                     Let’s think step by step.
See Figures 6, 7, 8, 9, 10, 11, 12, 13.
                                                                Figure 8: Prompt for VarSum Problems.
# Problem Description
{problem description}
# Analysis
{cot}                                                    # Problem Description
# Others                                                 {evidence}
{distraction}                                            # Others
# Question                                               {distraction}
{question}                                               # Question
# Answer                                                 {question}
                                                         # Answer
                                                         Let’s first recite “# Problem Description” and “#
       Figure 6: Prompt for GSM8K Problems.
                                                         Question” word by word, and then think and an-
                                                         swer in the “## Answer” subsection. Your response
A.2    Detailed Results                                  will be compared to the original question using ex-
See Tables 6, 7, 8, and 9.                               act match. When reciting, do not alter the original
                                                         text.
A.3    Scientific Artifacts Used in this Work            ## Problem Description
The datasets used in the work are presented in Ta-
                                                         Figure 9: Prompt for VarSum Problems, Retrieval Task.
ble 10. This work only uses the artifacts for re-
search purposes and does not redistribute them.
 # Problem Description
 {evidence}
 # Others
 {distraction}
 # Question
 Choose the option that best satisfies the problem description.
 {options}
 Give only the number for the correct option.
 # Answer
 The correct option is

                                  Figure 10: Prompt for MMLU Problems.




 # Problem Description
 {evidence}
 # Others
 {distraction}
 # Question
 Choose the option that best satisfies the problem description.
 {options}
 # Answer
 Let’s first recite “# Problem Description” and “# Question” word by word, and then think and answer in
 the “## Answer” subsection.
 ## Problem Description

                           Figure 11: Prompt for MMLU Problems, Retrieval Task.




 Read the question based on the given documents. Choose the documents most relevant to the question and
 copy them fully WORD BY WORD.

 The following are given documents.

 {context}
 Read the question. Choose the documents most relevant to the question and copy them fully WORD
 BY WORD. Only give me the relevant documents and do not output any other words. Do not make up
 documents. Do not repeat documents. Use “# Document <number>” at the start of each document, then
 copy its full content.

 Question:
 {question}

Figure 12: Prompt for the first step of the Retrieval before Reasoning Strategy on RULER’s QA1 and QA2 tasks.
The second step uses the original prompt from RULER.
<INPUT>
(Berlin) Film Festival; and Best International Documentary at the Harlem (New York) International Film
Festival".
Read the question. Choose the documents most relevant to the question and copy them fully WORD
BY WORD. Only give me the relevant documents and do not output any other words. Do not make up
documents. Do not repeat documents. Use “# Document <number>” at the start of each document, then
copy its full content.
Question: What type of film are both “500 Years Later” and “Manson”?

<FIRST RESPONSE>
# Document 2
Manson (film)
Manson is a documentary film made in 1973 about Charles Manson and his followers. It was directed by
Robert Hendrickson and Laurence Merrick.

# Document 20
500 Years Later
500 Years Later ( “500 amätat bähwala ”) is an independent documentary film directed by Owen ’Alik
Shahadah, written by M. K. Asante, Jr. and released in 2005. It has won five international film festival
awards in the category of Best Documentary (including) UNESCO “Breaking the Chains Award”).
Other awards it has won include “Best Documentary at the Pan African (Los Angeles) and Bridgetown
(Barbados) Film Festivals; Best Film at the International Black Cinema (Berlin) Film Festival; and Best
International Documentary at the Harlem (New York) International Film Festival”.

<SECOND INPUT>
Answer the question based on the given documents. Only give me the answer and do not output any other
words.

The following are given documents.
# Document 2
Manson (film)
Manson is a documentary film made in 1973 about Charles Manson and his followers. It was directed by
Robert Hendrickson and Laurence Merrick.

# Document 20
500 Years Later
500 Years Later (“500 amätat bähwala ”) is an independent documentary film directed by Owen ’Alik
Shahadah, written by M. K. Asante, Jr. and released in 2005. It has won five international film festival
awards in the category of Best Documentary (including) UNESCO “Breaking the Chains Award”).
Other awards it has won include “Best Documentary at the Pan African (Los Angeles) and Bridgetown
(Barbados) Film Festivals; Best Film at the International Black Cinema (Berlin) Film Festival; and Best
International Documentary at the Harlem (New York) International Film Festival”.

Answer the question based on the given documents. Only give me the answer and do not output any other
words.
Question: What type of film are both “500 Years Later” and “Manson”?

<SECOND RESPONSE>
Documentary film

              Figure 13: An Example of the Retrieval before Reasoning Strategy on RULER.
                                                                    Context Length (tokens)
                  Model             Task          Metric
                                                                     0      7500      15000     30000
                                  Var Sum          Acc.            96.0     -59.0     -60.0     -85.0
                                                   Ret.           100.0      -8.0      -8.0     -17.0
                 Llama3           GSM8K            Acc.            87.8      -5.4      -9.0     -12.3
                                                   Ret.            99.1      -6.9      -8.2     -10.1
                                  MMLU             Acc.            63.2     -21.4     -20.0     -24.2
                                                   Ret.            97.0      -1.5      +1.4       0.0
                                HumanEval           Acc            57.3     -20.1     -40.9     -47.6
                                                    Ret.          100.0      -1.0      -5.4     -10.8
                                  Var Sum          Acc.            68.0     -44.0     -47.0     -66.0
                                                   Ret.           100.0      -2.0      -4.0      -1.0
                  Mistral         GSM8K             Acc            70.6     -27.2     -28.9     -34.2
                                                    Ret.           95.3      +1.3      -1.9     -10.7
                                  MMLU              Acc            54.1     -13.9     -16.9     -20.3
                                                    Ret.           97.4      +0.3      +1.2     -28.9
                                HumanEval           Acc            34.8     -17.7     -23.8     -34.8
                                                    Ret.           81.5     +14.8     +16.7      +9.5

Table 6: Evaluation results on Llama3-8B and Mistral-v0.3-7B, with performance accuracy in problem solving
(Acc.) and retrieval scores measured by Exact Match (Ret.). The results at 0-token show the absolute value of
the baseline performance under the original datasets. The later columns present the differences (deltas) between
performances under different input lengths, where each problem is extended with the corresponding numbers of
PaulGrahamEssay tokens between evidence and question(illustrated as Fig. 2), and those under 0-token. Scores
in percentage.




                      Model     Task                0      3750     7500     15000     30000
                                VarSum          96.0     -5.0        -8.0     -12.0     -48.0
                                GSM8K           87.5     -0.4        -4.7      -3.2      -7.0
                      Llama
                                MMLU            63.2    -11.5       -15.9     -15.3     -20.2
                                HumanEval       57.3    -10.4       -12.2     -12.8     -31.7
                                VarSum          68.0     -3.0        -4.0     -17.0     -28.0
                                GSM8K           70.0    -20.0       -12.0     -24.0     -30.0
                      Mistral
                                MMLU            54.1     -5.7        -9.2     -12.7     -14.0
                                HumanEval       34.8     -4.9        -4.9      -6.7     -11.0

Table 7: Performance drop across different context lengths on Llama-3-8B Instruct and Mistral-v0.3-7B-Instruct,
with corresponding numbers of whitespace tokens inserted between evidence and question. Values at context
length > 0 are differences with 0-context.
        Model      Task              0      7500      11250      15000     18750     22500     26250     30000
                   Var Sum         66.0      -4.0       -7.0      -7.0      +3.0      -3.0     -15.0     -17.0
                   GSM8K           64.2      -7.9       -7.3      -9.3      -8.7     -11.0     -12.2      -7.9
        Mistral
                   HumanEval       34.8      -6.7       -6.1      -6.7      -5.5      -6.1      -8.0      -9.8
                   MMLU            54.0      -5.5       -7.2      -7.2      -7.4      -9.2      -9.5     -10.1
                   Var Sum         97.0      -8.0       -6.0      -6.0     -10.0     -15.0     -16.0     -20.0
                   GSM8K           85.5      -5.6       -6.6      -8.1     -10.7      -5.6      -8.4      -7.1
        Llama3
                   HumanEval       57.3      -7.9       -7.9     -12.2      -7.9     -12.8     -14.6     -18.3
                   MMLU            62.9     -12.1      -12.9     -15.6     -16.6     -18.2     -18.7     -19.4

Table 8: Performance across different context lengths on Llama-3-8B Instruct and Mistral-v0.3-7B-Instruct, with
whitespace tokens of corresponding lengths inserted before evidence, and question adjacent to evidence. Values
at context length > 0 are deltas from the 0-context baseline.

                                                          Context Length (tokens)
      Model       Task
                               0    3750      7500      11250     15000     18750     22500     26250     30000
                  VarSum   97.0     -11.0     -35.0      -27.0     -24.0     -36.0     -48.0     -70.0     -50.0
      Llama3      GSM8K    86.1      -1.7      -3.3       -6.9      -4.3      -9.4     -11.7     -18.0     -19.6
                  MMLU     62.8     -11.3     -15.9      -16.6     -15.5     -19.0     -18.1     -18.7     -21.1
                  VarSum   66.0      -5.0     -11.0      -14.0     -19.0     -26.0     -15.0     -23.0     -34.0
      Mistral     GSM8K    64.5      -2.1      -4.8       -6.5      -8.2     -11.6     -11.6     -14.4     -15.1
                  MMLU     53.8      -4.7      -7.5       -8.8     -11.0     -10.9     -11.5      -9.9     -11.8

                                                    Table 9: Masking


The datasets do not contain sensitive or offensive
content.

A.4     Computational Resources and
        Experiment Statistics of this Work
This work uses GH200 GPUs for computations.
Around 20000 GPU hours are consumed. All the
experiments are run once, the results of which are
reported.

A.5     Potential Risks
This work explores the phenomenon of per-
formance degradation in long-context scenarios,
which is in itself unlikely to cause potential risks.
This work also presents a strategy to mitigate the
issue, which is mainly for demonstration purposes,
and its reliability is not guaranteed.
    Dataset          Domain                Size          Language       License
 GSM8K (Cobbe
                      Math          8.79K Samples         English     MIT License
  et al., 2021)
MMLU (Hendrycks
                       QA            116K Samples         English     MIT License
  et al., 2021a)
HumanEval (Chen                                           English;
                      Coding          164 Samples                     MIT License
  et al., 2021)                                           Python
 RULER (Hsieh      Long-context;                                     Apache License
                                        13 Tasks          English
  et al., 2024)    Multitasking                                           2.0

                        Table 10: Artifacts used in this work

