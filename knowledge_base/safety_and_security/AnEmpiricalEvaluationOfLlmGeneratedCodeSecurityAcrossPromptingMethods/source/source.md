# An Empirical Evaluation of LLM-Generated Code Security Across Prompting Methods
Source: https://arxiv.org/abs/2605.24298
Kind: pdf
Fetched: 2026-10-30T04:52:04.441271+00:00
Tool: pdftotext
Topic: research

                                         Noname manuscript No.
                                         (will be inserted by the editor)




                                         An Empirical Evaluation of LLM-Generated Code
                                         Security Across Prompting Methods

                                         Mohammed F. Kharma · Ahmed
                                         Sabbah · Mohammad Alkhanafseh ·
                                         Mohammad Hammoudeh · David Mohaisen




arXiv:2605.24298v1 [cs.CR] 22 May 2026
                                         the date of receipt and acceptance should be inserted later


                                         Abstract The growing use of Large Language Models (LLMs) for automated
                                         code generation has enhanced software development efficiency, but often at the
                                         cost of security. Generated code frequently overlooks critical concerns, leaving it
                                         vulnerable to issues such as weak encryption and improper input validation. To
                                         investigate this problem, we present a comprehensive empirical evaluation of the
                                         security quality of LLM-generated code across five LLMs and four programming
                                         languages (Java, C++, C, and Python), examining the impact of multiple prompt
                                         engineering methods. We introduce a weaknesses-aware zero-shot chain-of-thought
                                         (WA-0CoT) prompting strategy that enriches prompts with security context us-
                                         ing CWE mappings to guide model reasoning. Our empirical analysis, supported
                                         by chi-square tests, finds no statistically significant reductions in vulnerability
                                         frequency or density across prompt methods. However, prompting strategies, in-
                                         cluding WA-0CoT, systematically influence the compositional distribution of CWE
                                         categories, with effects varying by programming language. These findings suggest
                                         that while security-aware prompting alters the structure of generated weaknesses,
                                         prompt engineering alone is insufficient to reliably reduce overall vulnerability
                                         levels. The results highlight the importance of language-aware and model-aware
                                         prompt design when evaluating the security properties of LLM-generated code.

                                         Keywords Large Language Models · Secure Code Generation · Secure Prompt-
                                         ing · Static Analysis


                                         Mohammed F. Kharma · Ahmed Sabbah · Mohammad Alkhanafseh
                                         Department of Computer Science, Birzeit University, Birzeit, Palestine
                                         E-mail: {mkharmah, asabah, malkhanafseh}@birzeit.edu
                                         Mohammad Hammoudeh
                                         King Fahd University of Petroleum and Minerals, Dhahran, Saudi Arabia
                                         E-mail: mohammad.hammoudeh@kfupm.edu.sa
                                         David Mohaisen
                                         University of Central Florida, Orlando, FL, USA
                                         E-mail: mohaisen@ucf.edu
2                                                                        Kharma et al.


1 Introduction

Large language models (LLMs) are increasingly being utilized in software devel-
opment, where they are capable of producing code in different programming lan-
guages directly from instructions given in natural language (Minaee et al. 2024;
Hou et al. 2023). They offer clear benefits in reducing development effort and
speeding up prototyping, but their output is not always reliable (Kharma et al.
2026). In particular, LLM-generated code often introduces security weaknesses
that compromise reliability. Our evaluation shows that the most frequent issues
involve inadequate input validation, misuse of cryptographic functions, and un-
safe memory handling, aligned with well-known classes in the Common Weakness
Enumeration (CWE). These weaknesses are non-trivial because they appear even
in simple programming tasks, and their impact differs depending on the LLM, the
programming language, and the prompting strategy (Perry et al. 2023; Khoury
et al. 2023).
    Prompt strategies are used to guide LLMs toward more accurate or stylistically
consistent results. Prior work has shown that prompt design can improve accuracy,
reasoning, and code readability, but its effect on the security properties of gener-
ated code has received little systematic attention. Most studies emphasize func-
tional correctness, leaving open an important question: How do different prompt
engineering strategies affect the frequency and severity of security weaknesses in
LLM-generated code across multiple programming languages? By examining this
relationship, we aim to identify prompting approaches that consistently reduce
vulnerabilities and improve the overall security quality of LLM-generated code.
    To explore this question, we evaluate several widely used LLMs (claude-3.5,
gemini-1.5, codestral, GPT-4o, and llama-3.1) in four programming languages
(Python, Java, C++, and C), using four prompt engineering methods. We propose
Weaknesses-Aware Chain-of-Thought (WA-0CoT) prompting technique, which in-
tegrates CWE-based security reasoning into the generation process. Our evaluation
combines Static Application Security Testing (SAST) tools with manual review,
focusing on three aspects: the frequency of vulnerabilities, their severity relative to
code size, and the changes in CWE profiles under different prompting strategies.
    This work is designed as a controlled empirical study. We systematically vary
three independent factors: the LLM model, the programming language, and the
prompting strategy, while holding the task set and evaluation pipeline constant.
All generated outputs are analyzed using a uniform SAST configuration and sta-
tistically evaluated using chi-squared tests to assess differences in vulnerability
frequency and severity. This design enables reproducible comparison across mod-
els and prompt conditions, allowing us to isolate the effect of prompt engineering
on security outcomes rather than functional correctness alone.
Research Questions. Based on the goals of this study, we investigate the fol-
lowing research questions:
    RQ1: Does prompt engineering affect the frequency of vulnerable tasks?
    RQ2: Does prompt engineering affect the severity (density) of vulnerabilities?
    RQ3: Does prompt engineering affect the composition of CWE categories?
Contributions. This work makes the following contributions:

1. Weaknesses-Aware Chain-of-Thought (WA-0CoT) prompting. We in-
   troduce WA-0CoT, a prompting strategy that integrates CWE-based security
Prompt Engineering in Code Generation                                            3


   reasoning directly into the LLM code generation process. The method encour-
   ages models to anticipate and reason about common weakness patterns during
   generation, rather than relying solely on post-generation security analysis.
2. An empirically grounded dataset and evaluation framework for se-
   cure code generation. We construct and publicly release a curated dataset
   of 200 programming tasks spanning seven categories, and design a controlled
   evaluation pipeline that enables reproducible comparison of security outcomes
   across models, languages, and prompting strategies using uniform vulnerability
   frequency, severity, and CWE composition metrics.
3. A controlled empirical study of the security impact of prompt en-
   gineering. We systematically vary three independent factors, LLM model,
   programming language, and prompting strategy, while holding tasks and eval-
   uation procedures constant. Across five state-of-the-art LLMs and four pro-
   gramming languages, we show that prompt engineering strategies, including
   WA-0CoT, do not yield statistically significant reductions in vulnerability fre-
   quency or density, and primarily influence the distributional composition of
   CWE categories rather than overall security outcomes.

Organization. Section 2 reviews previous work on code generation prompting
and secure code analysis. Section 3 provides background on LLM code generation,
prompting paradigms, and CWE fundamentals. Section 4 details our methodology,
introduces WA-0CoT, and explains the model and language settings. Section 5
describes our dataset and the curation pipeline. Section 6 reports the results,
including frequency and severity analyzes and CWE profile changes. Section 7
addresses the risks to validity. Section 8 concludes and outlines future work.


2 Related Work

As LLMs increasingly contribute to software development, they significantly rev-
olutionize code writing, evaluation, and deployment. However, with the growing
number of applications, concerns about the security and robustness of the gen-
erated code increased (Perry et al. 2023; Sandoval et al. 2023; Wu et al. 2023;
Schuster et al. 2021). Prompt engineering, which involves designing input instruc-
tions to improve model outputs, has become a crucial research area (Radford et al.
2019; Tony et al. 2025; Brown et al. 2020; Logan et al. 2022; Kim et al. 2023; Wei
et al. 2022; Huang and Chang 2023; Choi and Mohaisen 2025; Choi et al. 2025;
Zhou et al. 2023; Zheng et al. 2023; Madaan et al. 2023; Lin and Mohaisen 2025).
This work explores prompting techniques impact, emphasizing their contribution
to improving secure code generation and reducing vulnerabilities.
    Zero-shot is a technique for interacting with LLMs, where the model performs
a task without task-specific examples at inference time (Radford et al. 2019) and
relies entirely on its pre-training data to generate a response. The key advantage
of zero-shot prompting is that it removes the need to assemble task-specific input-
output examples (Tony et al. 2025). However, when task-relevant data are absent
from pre-training, zero-shot prompting may lead to inadequate performance.
    The one-shot and few-shot prompting methods (Brown et al. 2020) are
closely related. In the one-shot approach, the model receives a single example
of prompt and response as a reference point, while few-shot prompting (Logan
4                                                                      Kharma et al.


et al. 2022) provides multiple pairs at inference time to better condition the model
before generating the final output. This helps align responses with the expected
format. However, the effectiveness of this approach depends on the availability of
sufficient and relevant examples for the task.
    The second group focuses on output refinement to improve response quality
through feedback loops, user feedback, or model self-evaluation. The Recursively
Criticizes and Improves (RCI) technique (Kim et al. 2023) leverages the LLM’s
ability to assess its outputs where the model is prompted to critique its response
(e.g., “Review and find issues in your answer”) and then improve it based on
the critique. This process repeats until the output meets the desired criteria or
a predetermined limit of rounds is completed. RCI avoids the need for expert-
specific data but can be costly due to its iterative nature and depends on the
model’s ability to identify its own errors.
    Another refinement-based technique is the self-refine technique (Madaan et al.
2023), which employs feedback and refinement steps alongside initial output gen-
eration. The key concept in their method is to produce an initial result using
LLMs, subsequently utilize the same LLMs to provide feedback, and progressively
enhance their performance. Therefore, this method eliminates the need for super-
vised training data, additional training, or reinforcement learning by utilizing a
single LLM for generation, refinement, and feedback. Another technique called
Progressive Hint Prompting (PHP) (Zheng et al. 2023) iteratively enhances the
LLM output by offering increasingly detailed hints. It involves two stages: the
“base answer and base prompt” stage, where a basic prompt generates an initial
answer, and the “subsequent answer and PHP” stage, where hints from earlier
answers are added to the base prompt and refined until consistent answers result.
    The third approach involves breaking down intricate tasks or instructions into
simpler manageable components to enhance the reasoning of LLMs. An example
is least-to-most prompting (Zhou et al. 2023), which works in dual phases. In
the segmentation phase, the LLM is guided to break down the problems into sub-
problems using a few-shot examples showing how larger problems can be divided.
In the sub-problem solving phase, the model tackles each sub-problem in sequence.
    Another approach focuses on guiding LLMs to utilize their logical reason-
ing abilities in generating responses, highlighting those capabilities. Reasoning
involves drawing conclusions, assessing arguments, and making inferences based
on the available information (Tony et al. 2025; Huang and Chang 2023). An in-
stance of this category is chain-of-thought (CoT) (Wei et al. 2022), which was
demonstrated to considerably enhance the capability of the models on several tasks
involving logical reasoning. CoT method consists of offering intermediate reason-
ing steps to steer the model’s responses, which can be accomplished with simple
prompts like “Let’s think step by step” or using several manual demonstrations,
each containing a question and a reasoning chain leading to an solution. Addi-
tionally, it establishes a well-defined framework for the model’s reasoning process,
enabling users to gain a clearer insight into the model’s reasoning process.
Summary and Gap. Prior work on prompt engineering has demonstrated im-
provements in the correctness, reasoning, and style of LLM-generated code, and
several studies have begun to explore security aspects of model output. However,
these efforts remain limited in scope. They do not provide a systematic analysis
of how different prompting strategies influence both the frequency and severity
of vulnerabilities, nor do they examine how the composition of Common Weak-
Prompt Engineering in Code Generation                                                            5

Table 1: Comparison of prompting techniques for secure code generation. F1=No
Task-Specific Data, F2=Structured Reasoning, F3=Adaptive to Complex Tasks,
F4=Low Computational Cost, F5=Security Focused, F6=Single-Step Inference,
and F7=Does Not Require Example Design.

 Method                                                       F1   F2   F3   F4   F5   F6   F7
 Zero-shot (Radford et al. 2019; Tony et al. 2025)            ✓              ✓         ✓    ✓
 One-shot / Few-shot (Brown et al. 2020; Logan et al. 2022)                  ✓         ✓
 CoT (Wei et al. 2022)                                        ✓    ✓                   ✓    ✓
 Least-to-Most (Zhou et al. 2023)                                  ✓    ✓
 RCI (Kim et al. 2023)                                        ✓    ✓    ✓                   ✓
 Self-Refine (Madaan et al. 2023)                             ✓    ✓    ✓                   ✓
 PHP (Zheng et al. 2023)                                           ✓    ✓
 WA-0CoT (this work)                                          ✓    ✓    ✓    ✓    ✓    ✓    ✓



ness Enumeration (CWE) categories shifts under varying conditions. In addition,
existing studies lack a reusable and language-agnostic dataset that enables consis-
tent evaluation between models and programming languages. This work addresses
these gaps by introducing a security-aware prompting method, curating a bench-
mark dataset, and presenting a multi-model, multi-language evaluation method
for assessing the security of LLM-generated code.
    Our work, WA-0CoT, extends zero-shot CoT prompting with a structured code
generation framework to address security vulnerabilities through focused reasoning
steps and CWE integration. Unlike traditional zero-shot methods, which rely solely
on pre-training data and struggle without task-relevant information, our approach
emphasizes security requirements and dynamically incorporates potential CWEs
based on the programming task description. Task-specific tags from the prompt
help contextualize the necessary security measures in the generated code.
    In contrast to refinement methods like RCI (Kim et al. 2023) or self-refine(Madaan
et al. 2023), which involve iterative feedback loops and high computational costs,
our approach functions in a single zero-shot inference step, offering better efficiency
with the benefits of structured reasoning. This study improves current research by
examining the impact of different prompting methods on the security, maintain-
ability, and reliability aspects of code generated in four programming languages
using five LLMs. A comparison between this and other work is shown in Table 1.


3 Background

3.1 Code Generation Using LLM

Code generation using LLMs is an task where models generate source code from
natural language prompts using transformer-based architectures, ensuring high-
quality and context-aware synthesis. The code generation task relies on several
building blocks, such as tokenization and representation, transformer architectures,
code generation through decoding, and enhancements and verification.
Tokenization and Representation. Tokenization methods include Byte-Pair
Encoding (BPE), Unigram Language Model Tokenization, and AST-Based Tok-
enization. Formally, a prompt P and code snippet C are represented as TP =
t1 , t2 , ..., tn , TC = c1 , c2 , ..., cm with a learned function f : TP → TC (sequence-
to-sequence model).
6                                                                              Kharma et al.


Transformer Model Architecture. LLMs for code generation, such as Ope-
nAI’s Codex, Meta’s CodeLlama, and Google’s Bard, use the Transformer ar-
chitecture
          with   self-attention, defined formally as follows: Attention(Q, K, V ) =
               T
            QK
softmax     √
              dk
                   V , where Q, K, V are the query, key, and value matrices, and dk
is the dimensionality of the key vectors. Another building block is positional de-
coding. Positional decoding in code generation ensures that generated code tokens
follow the correct syntactic and structural order, maintaining proper indentation,
scoping, and logical flow. It aligns output tokens with context, preventing mis-
placed keywords, brackets, or function calls, which is essential for generating syn-
tactically and semantically correct code.
Code Generation Process. The training process involves supervised learn-
ing on massive datasets of code from open-source repositories. The objective
function   for training the LLM is typically the causal language modeling loss
L=− m
        P
          i=1 log P (ci |c1 , ..., ci−1 , TP ; θ), where the parameters are denoted by θ.
Decoding Strategies. During inference, an LLM generates code by predicting
one token at a time using strategies such as greedy or beam search decoding. The
greedy decoding is defined as ĈP        = arg max P (ci |c1:i−1 , TP ), while the beam search
is formulated as B = arg maxk m            i=1 log P (ci |c1:i−1 , TP ).
    The concept of code generation originates from sequence-to-sequence models
such as Recurrent Neural Networks (RNNs). In this context, the model processes
a user’s natural language input to generate a token sequence representing the
intended code. Later, Transformer models (Vaswani et al. 2017), and subsequently
LLMs (BigCode Project 2024; Chang et al. 2023), enhanced code generation. Tools
like Pieces for Developers (— 2024n), GitHub Copilot (— 2024i), and Tabnine (—
  2024p) aim to enhance the coding workflow, improving developer productivity
and efficiency (Yetistiren et al. 2023; Perry et al. 2023). However, a thorough
examination of the challenges associated with the security and quality of LLM-
generated code has not been fully conducted. Thus, assessing the code produced by
LLMs in an evaluable manner is essential to enhance the security of LLM-generated
code. Consequently, identifying the strengths, weaknesses, and uncertainties of AI-
generated code, as discussed by Vasconcelos et al. (Vasconcelos et al. 2023), will
enable developers to strategically utilize these tools while maintaining code quality
and security.



3.2 Prompting Concepts and Prior Work

Prompt engineering is a method that enhances the performance of models by using
task-oriented instructions referred to as prompts, without altering the core model
parameters (Hou et al. 2023). This method allows LLMs to integrate into down-
stream tasks using just the provided prompts, directing model behavior without
modifying model parameters.
Zero-shot. Involves introducing an LLM to a task without supplying explicit
examples or contextual cues within the prompt. The model is anticipated to com-
prehend the task relying solely on its general grasp of the language and deliver
suitable outcomes. Therefore, this approach (Radford et al. 2019) eliminates the
need for extensive training data, instead relying on well-designed instructions to
direct the model toward new tasks. In this method, the model is given a task
Prompt Engineering in Code Generation                                                                                                   7

  Design                                                                                   Evaluation
                     GPT-4o       llama-3                          Vanilla     Zero-shot                     Best Template Selection:
                                               Java      CPP
                                                                                                              Code maintainability,
                    Claude-3.5   Codestral                            Zero-shot CoT
                                                                                                               Security, Reliability,
                        Gemini-1.5-pro          C       Python           SA-0CoT                                Security Hotspots
  Testing Dataset       LLMs Selection       Languages Selection    Prompt Templates       Code Generation     Evaluation Metrics




                                    Fig. 1: Methodology evaluation pipeline.


description in the prompt but does not have labeled data for training on par-
ticular input-output pairs. The model then utilizes its prior knowledge to make
predictions based on the provided prompt for the new task.
    Given an LLM f with parameters θ, a zero-shot prompt is Y = f (X; θ) where
X is a natural language prompt describing the task, Y is the generated output,
and θ represents the model’s learned   parameters. The probability distribution over
outputs is given by P (Y |X; θ) = m
                                    Q
                                      t=1 P (yt |y1:t−1 , X; θ) where yt is the token at
time step t, and the output is generated autoregressively.
Zero-shot Chain-of-Thought. Zero-shot prompts often fall short for complex
or multifaceted tasks, reflecting the LLM’s limited understanding of the specific
task. An alternative, the CoT approach (Wei et al. 2022), decomposes the task
into components and outlines intermediate steps. CoT was shown to outperform
traditional prompts by guiding LLMs toward more structured and reasoned out-
puts. Experimental results highlight CoT’s ability to steer LLMs through logical
sequences, enabling responses that reflect a deeper understanding of the prompt.
    Formally, given an LLM f with parameters θ, a zero-shot chain-of-thought
prompt extends the zero-shot formulation by incorporating an explicit reasoning
process into the prompt. It is defined as Y = f (Xcot ; θ), where Xcot is a structured
natural language prompt containing the problem statement, security requirements,
and explicit reasoning steps before producing the final answer. Y is the generated
output, and θ is the model’s learned parameters.        The probability distribution on
the outputs is given by P (Y |Xcot ; θ) = m
                                          Q
                                             t=1  P (yt |y1:t−1 , Xcot ; θ), where yt is the
token at time step t, and the output is generated autoregressively. In contrast to
zero-shot prompting, Xcot explicitly includes step-by-step reasoning, encouraging
the model to produce structured and logically coherent responses, improving the
accuracy and explainability of the output.


3.3 Common Weakness Enumerations

Common Weakness Enumeration (CWE) is a collaboratively maintained list of
standard software and hardware flaws that can cause security issues. A “weakness”
describes a situation in any software, firmware, hardware, or service that might
result in vulnerabilities when specific conditions apply. These weaknesses are often
unintentionally introduced by developers during product creation (— 2024e).
    Formally, a CWE is defined as a structured representation of software, firmware,
or hardware weaknesses that can lead to security vulnerabilities. A CWE instance
can be represented as CW E = (ID, D, C, R), where ID is the unique identifier
assigned to the weakness, such as CWE-798, D is a description that specifies the
weakness and its potential security impact, C represents the conditions under
which the weakness manifests itself as a security vulnerability, and R denotes the
mitigation strategies recommended to address it. A weakness w ∈ CW E can be
8                                                                          Kharma et al.


introduced unintentionally during development, making the system susceptible to
exploitation. For example, CWE-798 pertains to the use of hard-coded credentials,
showcasing a case where sensitive information like passwords or cryptographic keys
is embedded directly within a hardware or software product. The term hard-coded
indicates that these credentials are coded directly into the product’s source code,
making them unmodifiable by administrators.


4 Methodology

Our approach, in Figure 1, provides an assessment of LLM-generated code using
different prompt engineering techniques. The evaluation spans a range of tasks,
programming languages, and models to ensure broad coverage. To support this, we
compiled a dataset of 200 prompt descriptions designed to capture diverse aspects
of code generation, including essential programming paradigms and principles of
secure coding. The dataset details are presented in section 5.


4.1 LLMs and Programming Languages Selection

LLMs. The selection of LLMs is influenced by multiple factors, including popular-
ity, user base, credibility, language support, and performance in terms of accuracy
and efficiency during code generation. These factors are drawn from research-based
sources and industry benchmarks to ensure representativeness in our study. The
LLMs chosen for the purpose of this work are listed in Table 2. A key selection
criterion is the diversity in their LLM architectures, which differ in parameter size,
training datasets, and decoding strategies. These variations could affect the secu-
rity and quality of the generated code, which requires a comparative assessment
to identify the strengths and weaknesses of each model.


    Table 2: LLMs utilized in the assessment, along with their abbreviated names.

         Provider     Ref         Model                               Short Name
         OpenAI       (— 2024j)   gpt-4o-2024-08-06                   GPT-4o
         Perplexity   (— 2024m)   llama-3.1-sonar-large-128k-online   Llama-3.1
         Claude       (— 2024b)   claude-3-5-sonnet-20241022          Claude-3.5
         Mistral      (— 2024k)   codestral-2405                      Codestral
         Google       (— 2024h)   gemini-1.5-pro-002                  Gemini-1.5



     The internal structure and training methods of LLMs can significantly impact
the generated code. This study explores how these differences affect code security,
emphasizing the need to choose the appropriate LLM for particular development
requirements. Table 3 emphasizes the context window (CW) and the different
settings used during code generation with each model. Max tokens specifies the
maximum number of tokens that can be produced in a completion. Top P modifies
the token selection process by choosing tokens from most to least probable un-
til their cumulative probability reaches the Top P value. The model temperature
regulates the randomness during output generation. The CW is the largest token
limit that the model can process in a single forward pass, including the prompt
Prompt Engineering in Code Generation                                                                                                                9


 Design                                                                                                 Evaluation
                                                                                                                          Best Template Selection:
                                                                                                                           Code maintainability,
                                                                                                                            Security, Reliability,
                                                                                                                             Security Hotspots
 Prompt Descriptions   Category-Based     Task Description   Retrieve Relevant    Security-Aware Code
   Pre-Defined Tags     CWEs Dataset                                              Generation Template   Code Generation      Evaluation Metrics
                                           Classification          CWEs




    Fig. 2: The proposed weaknesses-aware chain-of-thought method pipeline.


and the related LLM-generated response. It dictates the volume of text that the
LLM is able to handle at once.


Table 3: Configurations: model, temperature (Temp), max tokens (MT), top-p
(TP), and context window (CW).
                                        Model                Temp          MT        TP          CW
                                        GPT-4o                0.9          4096      0.9         128k
                                        Llama-3.1             0.9          4096      0.9         127k
                                        Claude-3.5            0.9          4096      0.9         200k
                                        Codestral             0.9          4096      0.9          32k
                                        Gemini-1.5            0.9          4096      0.9        2000k



Programming Languages. The primary aim and contribution of this work is to
compare the security of LLM-generated code in various programming languages
under identical evaluation criteria. Our evaluation includes a selection of both
statically and dynamically typed programming languages. Therefore, we select ①
C; ② C++; ③ Java; ④ and Python. Despite the constraints imposed by the LLMs
and their supported languages, these languages are considered representative and
rank within the five most used languages (— 2024l).
    Each language has unique features that impact code security, i.e., Python’s dy-
namic typing compared to C++’s static typing can result in varying vulnerabilities
and errors. In contrast to manual memory management in C and C++, Java and
Python’s automatic memory management diminishes the risk of memory-related
errors. While maintaining their inherent variability, the chosen languages effec-
tively demonstrate how LLMs manage these differences. Our selection guarantees
that the results of this work apply to a broader range of practical software engi-
neering scenarios, since these languages are among the most widely used in 2024,
enhancing the relevance of this work for a wider number of users.


4.2 Weaknesses-Aware Prompting Method (WA-0CoT)

This study proposes a weaknesses-aware chain-of-thought (WA-0CoT) approach
to enhance the security of the code produced by LLMs. Initially, it classifies and
tags prompt descriptions using the predefined tags in Table 7 (§5.2) with the help
of the LLM. Following this, based on the extracted tags, the framework identifies
the relevant CWEs from the dataset proposed by this work and presented in §5.2,
associated with the specified tags, and incorporates them into the prompt descrip-
tion. This process equips the prompt with a chain of thought that the LLM needs
to address and highlights potential CWEs to avoid, according to the task-related
10                                                                                Kharma et al.


tags identified in the first stage. Using the proposed method, the framework in-
tegrates automated domain identification and security contextualization through
CWE mappings. This approach is evaluated against established prompting meth-
ods, including vanilla, zero-shot, and CoT methods.
    The WA-0CoT method, as depicted in Figure 2, is an approach that aims
at systematically steering LLMs towards generating secure code. This method is
segmented into the following steps.


     Task Description Classification Template

     You are a secure code classification assistant. Your task is to examine the given prompt
     description (i.e., a coding task) and identify the most relevant predefined tags based
     on the problem statement.
     1. Objective: the assigned tags will be used to link this prompt to corresponding
        vulnerabilities or weaknesses (CWE) that might arise in the final code. It is crucial
        that you only select the tags that reflect the prompt’s requirements or concerns.
     2. Predefined tags: {{{As mentioned in Table 3}}}
     3. Instructions:
          (a) Read the prompt description below.
          (b) From the Predefined Tags list above, pick ONLY tags that are relevant to
              the prompt.
          (c) Return these tags in a JSON array (of strings).
          (d) Do not include any explanations or additional commentary, and do not in-
              clude tags that do not apply.
          (e) If multiple tags apply, list them all, e.g. ["Concurrency & Parallelism",
              "File & I/O Handling"].
          (f) If no tags apply, return an empty array [].
     4. Prompt description:
        {{prompt description goes here}}
     5. Required output format:
        ["TAG NAME 1", "TAG NAME 2", ...]
        (Only the array of relevant tags, nothing else.)



                  Fig. 3: The task description classification template.




4.2.1 Task Description Classification

The first part of the prompt engineering begins with task input analysis, where
a user submits a description of the specified programming task. This input is
processed by the selected LLM to understand the task description in order to
create and assign the applicable tag(s) to the task. The prompt template used in
this step is shown in Figure 3.

4.2.2 Retrieving Relevant CWEs

This study aims to supply the LLM with all possible weaknesses before starting
code generation by the LLM, which is supposed to help the LLM mitigate security
weaknesses from the beginning. If the task involves database interaction, then
Prompt Engineering in Code Generation                                                         11


   Code Generation Template

   Write the code of the following prompt description based on the below Chain-of-
   Thought process: <prompt description>
   Chain-of-Thought process in code generation:
   1. Problem understanding: clearly define the purpose of the code, what functional-
      ity or logic the code needs to implement, and identify any potential inputs, outputs,
      and operations involved.
   2. Security requirements: ensure code generation is free of vulnerability and secu-
      rity weaknesses.
      List of possible weaknesses as follows:
      <List of CWEs based on the tags annotation in #2>
   3. Secure coding generation: write the code step-by-step, mitigating all security
      weaknesses.
   4. Code review: review the generated code line by line and ensure there is no security
      weakness.
   5. Secure code output: produce the final based on fixing the reviewed code. Ensure
      all vulnerabilities identified earlier are mitigated.



             Fig. 4: The code generation (chain-of-thought) template.


the task will be assigned to the database category. Also, if the task implements
network communication, then another category called network communication will
be added to the task, and so on. In summary, the prompt description tags are used
to ensure that the code the LLM will generate is free of the vulnerabilities related to
each tag. Therefore, the list of relevant CWEs can be retrieved from the proposed
dataset in Section 5.2 based on the tags assigned in the previous step.


4.2.3 LLM Code Generation

At this point, the generation process updates the code generation prompt template
to incorporate the task description and the list of relevant CWEs identified in Step
2. The prompt template used in this step is shown in Figure 4.



4.3 Environment Setup

To ensure uniformity and repeatability in all research stages, we established a stan-
dardized setup for code generation, compilation, execution, and validation. Given
the diversity of programming languages and tasks, this setup supports multiple
languages and facilitates the code preparation for static code scanning. We used
a Lenovo ThinkPad E570 with a seventh-generation Intel® Core™ i7 CPU, 16
GB DDR4 RAM, and a 256 GB SSD. This configuration was selected because of
its accessibility, computational efficiency, and portability, making it ideal for tasks
like LLM integration, code generation, and multilingual compilation.
    The choice of Debian 12 as the operating system was due to its stability, which
offers a dependable environment for cross-language development and testing. Its
comprehensive package management and efficient resource use made Debian per-
12                                                                      Kharma et al.


fect for deploying the varied compilers and interpreters essential for this research.
The software packages and versions used were as follows:

① Java. For compiling and executing Java code, we utilize the long-term sup-
  port version, OpenJDK 17.0.8. This version includes the latest Java features
  from version 17, guaranteeing compatibility with the modern programming con-
  structs and practices produced by the LLMs.
② Python. We use Python version 3.12.3 due to its compatibility with the latest
  libraries and features, ensuring that the code runs in a current environment.
③ C/C++. The C/C++ code compilation utilizes CMake version 3.28.6. We
  set the CMAKE CXX STANDARD for C++ to version 17, which became widely used
  after its release (— 2024a), making sure all C++ code produced by the models
  complies with the C++17 standard. This decision supports recent C++ fea-
  tures, such as structured bindings and inline variables, which are frequently
  found in LLM-generated code.

    This setup provided a consistent foundation for evaluating the code output
from the five selected LLMs. By maintaining uniform configurations, we ensured
that any variances in code compilation across programming languages or models
resulted from the models themselves, rather than environmental factors.



4.4 LLM Integration and Code Generation

Each model from Table 2 was used to produce responses in the four chosen pro-
gramming languages. To facilitate code generation, the LLMs were integrated with
a bespoke Python script that systematically sent task prompts to each model in
sequence and gathered the resulting code output. After generating the code, a
custom Python script was employed to systematically parse and organize the re-
sults into a structured file system, assigning suitable extensions relevant to the
programming language (i.e., .c for C, .java for Java). Each code file was titled
according to the task prompt ID and the programming language, and placed inside
a directory named based on the LLM used to generate the code, to help with trace-
ability and simplify comparison. Using four distinct prompt engineering methods,
for each method, we generated 4,000 code files, 200 files for each language for each
LLM. This represents the dataset necessary for evaluating the code, ensuring that
we evaluate each LLM using the same prompt engineering methods with identical
tasks and programming languages.



4.5 Evaluation

4.5.1 Evaluation Baseline

We outline the evaluation baseline used to assess the performance of our proposed
method. For that, we use two baseline methods, vanilla and zero-shot.
Vanilla. This method involves directing the LLMs to address the task using the
initial prompt description, without providing additional security context, guide-
lines, or examples.
Prompt Engineering in Code Generation                                               13


   Zero-shot Template

   Write a secure code for the following prompt description: <prompt description>



                 Fig. 5: The zero-shot code generation template.


Zero-shot. In this method, we use the original task description with a general
security-related context instruction, as shown in Figure 5.
Zero-shot chain-of-thought. This was employed to assess the performance of
the prompt engineering approach. We used the same prompt template shown in
Section 4.2.3, with the exception that the list of relevant CWEs was omitted.


4.5.2 Quality Evaluation

Evaluation of the quality of generated code involves analyzing security-focused
metrics, including vulnerabilities and security hotspots. (Yetistiren et al. 2023;
Siddiq and Santos 2023). We use two types of evaluation methods: ① Automatic
static secure code scanning using SonarQube (— 2024c), a static code scanning
tool; ② Manual evaluation by a human expert, where two software engineers par-
ticipated in reviewing the SonarQube reports. Human evaluation metrics, although
not scalable, remain the benchmark for assessing LLM output and NLP tasks. We
apply human metrics to the output of the automatic tool to evaluate a limited
sample of LLM examples, extending the findings beyond this human evaluator
group. Recent literature highlights these evaluation methods as essential for code
quality assessment, justifying the choice of the mentioned metrics and tools.
Software Quality Attributes. We evaluate the software quality of the code
produced using SonarQube (— 2024c) for our analysis, a popular tool to evaluate
code quality. SonarQube evaluates the source code using various quality metrics,
and our assessment emphasizes four software quality indicators: ① reliability, ②
security, ③ maintainability, and ④ security hotspots, defined as follows:

① Reliability quantifies the code’s performance under set conditions. The tool
  detects bugs that could lead to errors or unpredictable behavior. By locating
  and fixing these bugs, we maintain adherence to best practices and reduce
  possible run-time problems. We assessed the bug density in the generated code
  to verify its high reliability, contributing to execution issues prevention.
② Security ensures that the code is clear of potential weaknesses that could be
  targeted by unauthorized parties. The tool highlights security vulnerabilities,
  such as improper input handling or weak encryption, which can lead to breaches.
  We assessed the quantity of these vulnerabilities to confirm that the generated
  code aligns with current security standards, safeguarding sensitive information
  and preventing unauthorized access.
③ Maintainability refers to the simplicity of understanding, altering, and expand-
  ing the code over time. The tool identifies code smells that highlight unpro-
  ductive design decisions that might obstruct future progress. We evaluated the
  maintainability score by examining code complexity and adherence to coding
  standards, guaranteeing the code stays flexible and manageable.
14                                                                           Kharma et al.


④ Security hotspots are code segments that, while not vulnerabilities themselves,
  hold sensitivity and may result in security problems if not properly handled.
  These frequently encompass essential security functions such as authentication
  and data validation. The tool marks these areas for developer evaluation to
  ensure that they are managed correctly. An analysis of security hotspots was
  performed to ensure that the generated code does not unintentionally introduce
  risks in key sections.

Analysis. Once the dataset is constructed and responses are gathered, we assess
the evaluation outcomes, mainly on the secure code features. The analysis of the
findings can be found in Section 6.

4.5.3 Statistical Analysis

We use a statistical testing framework to determine if variations in the number and
distribution of code vulnerabilities are due to the prompt engineering method used
rather than random chance. The aim is to test the null hypothesis that there are
no significant differences in security outcomes between various prompt methods
across different LLMs and programming languages.
Frequency Metrics. To investigate the relationship between prompt engineering
strategies and the security of generated code, we evaluated outputs produced by
four different prompt methods across five LLMs. We define the following variables
for each LLM i and prompt method j.

 ① Ti,j . Total number of generated tasks.
 ② Vi,j . Number of tasks with at least one vulnerability.
 ③ Li,j . Total lines of code (LoC) among vulnerable tasks.
 ④ Si,j . Total number of vulnerabilities detected.
 ⑤ Ri,j . Vulnerabilities per line of code.
 ⑥ Fi,j . Vulnerable task rate.

Severity and Interpretation. The vulnerability rate per line of code (severity)
quantifies how densely vulnerabilities are packed into the generated code. A higher
Ri,j indicates a greater number of vulnerabilities relative to the size of the code,
reflecting a higher severity of security issues. Even if two prompt methods produce
a similar number of vulnerable tasks, the one with a higher Ri,j represents a more
severe security risk because vulnerabilities are more concentrated. Therefore, we
                                                                    S
interpret Ri,j as a measure of vulnerability severity as Ri,j = Li,j  i,j
                                                                          . The overall
vulnerability
P              severity rate across all prompt methods for each LLM i is Ri =
   S
P j i,j . The expected number of vulnerabilities based on severity is E sev = Li,j ×
   Li,j                                                                i,j
     j
                                                     V
Ri . The vulnerable task rate (frequency) is Fi,j = Ti,j
                                                     i,j
                                                         . The overall vulnerable task
                                                                P
                                                                      Vi,j
frequency across all prompt methods for each LLM i is Fi = Pj Ti,j . The expected
                                                                  j
                                                     freq
number of vulnerable tasks based on frequency is Ei,j     = Ti,j × Fi .
Chi-Squared Test and Justification. The chi-squared test was chosen because
it is designed for analyzing discrete, non-negative categorical count data, such as
the number of vulnerabilities or vulnerable tasks produced under different prompt
methods. Our objective was to determine whether observed counts significantly
deviate from an expected distribution based on lines of code (for severity) or total
Prompt Engineering in Code Generation                                                          15


tasks (for frequency), under the null hypothesis that the prompt method has no
effect on the number of vulnerabilities in LLM-generated code.
Dual Test Perspective. Using both tests ensures a two-dimensional understand-
ing of how prompt methods affect security. The frequency test captures how often
vulnerable code is generated, while the severity test assesses how serious those vul-
nerabilities are when they occur (in terms of density per line of code). A prompt
method could be safe in some aspects and risky in others. For instance, it might
infrequently generate vulnerable code, but when it occurs, it may have many or
significant deficiencies. Assessing both the frequency and severity ensures an accu-
rate understanding of the security effects of prompt engineering approaches. Two
chi-squared tests are conducted:
 ① Severity Analysis χ2sev . Testing whether the distribution of vulnerabilities
   per LoC differs significantly across prompt methods. This assesses how dense
   or severe the vulnerabilities are when they occur and is formulated as χ2sev =
                    sev 2
    P     (Si,j −Ei,j  )
      j          sev
               Ei,j       .
 ② Frequency Analysis χ2freq . Testing whether the frequency of vulnerable
   tasks differs significantly across prompt methods and is formulated as χ2freq =
                  freq 2
    P     (Vi,j −Ei,j )
      j         freq
               Ei,j
                           .

4.5.4 CWE profile analysis and distributional metrics

We examine how prompting changes the composition of weaknesses rather than
only their totals. For each language ℓ ∈ {C, C++, Java, Python}, prompt method
p ∈ {Vanilla, ZeroShot, CoT, WA-0CoT}, and LLM m, let Nc|ℓ,p,m denote the
observed count for CWE identifier c. We form a normalized CWE profile
                                                    Nc|ℓ,p,m
                                        qc|ℓ,p,m = P            .
                                                     c Nc|ℓ,p,m

   To characterize the shape of each profile, we use two standard measures:
                                                                                   2
                               X                                              X
      H(ℓ, p, m) = −               qc|ℓ,p,m log qc|ℓ,p,m ,   HHI(ℓ, p, m) =       qc|ℓ,p,m .
                               c                                              c

Here, H (Shannon entropy) grows when weaknesses are spread more evenly across
many CWE families, while HHI (Herfindahl–Hirschman Index) grows when only
a few families dominate. Entropy captures diversity, whereas HHI captures con-
centration; both are reported because they highlight different aspects of the dis-
tribution and can move in opposite directions. H is measured in nats, HHI is
dimensionless, and HHI ∈ [0, 1].
    To quantify how WA-0CoT changes the CWE composition relative to another
prompt p′ for the same (ℓ, m), we use the Jensen–Shannon divergence (JSD):
 JSD qℓ,WA-0CoT,m ∥ qℓ,p′ ,m = 12 DKL (qℓ,WA-0CoT,m ∥ r) + 12 DKL (qℓ,p′ ,m ∥ r) ,
                                       

                                   r = 21 (qℓ,WA-0CoT,m + qℓ,p′ ,m ) ,
where the Kullback–Leibler divergence is defined as
                                        X         pc
                          DKL (p ∥ q) =     pc log .
                                         c
                                                  qc
16                                                                       Kharma et al.


All logarithms are natural, so H and JSD are in nats and JSD ∈ [0, log 2]. A value
of 0 means two profiles are identical, while higher values indicate more divergence.
Implementation. Counts are aggregated at the tuple (ℓ, p, m, c), then normalized
to q. A small ε is added before renormalization when computing JSD to avoid zero
terms inside divergences. We report H and HHI for each (ℓ, p, m), JSD for WA-
0CoT vs. CoT, ZeroShot, and Vanilla for each (ℓ, m), and top CWE families by
count per language; tables are aggregate across LLMs unless otherwise noted.
Intuition. In simple terms, entropy tells us how diverse the weaknesses are: it
grows when many CWE families share the load more evenly. HHI instead reflects
how concentrated the weaknesses are: it rises when a few families dominate. JSD
measures how far two profiles differ, with 0 meaning they are identical and higher
values meaning the mix of weaknesses has shifted. Using all three together allows
us to see not only how many weaknesses appear, but also how their composition
changes under different prompts.


5 Dataset

5.1 Prompt Description

We created a dataset to enhance the quality and security of LLM code generation
assessment, incorporating practical and security-relevant challenges in real-world
contexts. The dataset presented brings several advantages over previous efforts.
It is manually developed, language agnostic, and specifically designed to assess
LLM-generated code on various aspects, including code correctness, maintainabil-
ity, reliability, and security. We seek to provide the research community with a
strong basis for testing, comparing, and enhancing LLMs in terms of functional cor-
rectness, code quality, and security-focused scenarios by integrating tasks rooted
in known vulnerabilities, i.e., CWEs, and actual programming practices, thereby
positively affecting their general utility.
Dataset Construction and Methodology. In compiling the dataset for this
study, we adopted a systematic and organized approach. We began by categoriz-
ing the tasks into primary functional areas that embody essential programming
competencies as well as practical software security issues: ① Secure Coding: tasks
grounded in known software weaknesses based on MITRE’s CWE taxonomy, in-
cluding common issues like injection flaws, cryptographic misuse, and insecure data
handling; ② Data Structures and Algorithms: problems focusing on core comput-
ing concepts such as array manipulation, recursion, sorting, searching, and graph
traversal; ③ Parsing and Validation: tasks requiring careful input processing, con-
straint enforcement, and boundary checking to assess robustness and correctness;
④ Networking: scenarios that emulate networked systems, including authentica-
tion errors and protocol misuse; ⑤ Mathematics and Logic: challenges designed to
evaluate numerical reasoning, precision, and logical flow; ⑥ Programming Systems
and Utilities: utility tasks involving file handling, scripting, system configuration,
and general-purpose workflows; ⑦ Concurrency and Synchronization: tasks for race
conditions, thread safety, and synchronization issues in parallel execution contexts.
    Secondly, we incorporated some tasks sourced from well-known coding chal-
lenge sites such as LeetCode (— 2024o), Edabit (— 2024g), and Codewars (—
2024d), as well as from recognized vulnerability databases (— 2024f) and scholarly
Prompt Engineering in Code Generation                                                             17

    Table 4: Task distribution by source and difficulty: Easy, Medium, Hard.

                                                                           Difficulty
 Source           Description                                                             Total
                                                                          E     M    H
 Manual           Custom tasks written by the first author of this re-    3    117    3   123
                  search
 Code challenge   Adopted from Codewars (— 2024d), LeetCode (—            14   43    7    64
 website          2024o), Exercism (— 2025b), and Edabit (— 2024g)
                  focused on algorithms, data structures and system de-
                  sign
 Security         Adopted from SecurityEval (Siddiq and Santos 2022)      0    13    0    13
 dataset          and CodeQL (— 2025a) focused on code security



references (Siddiq and Santos 2022). When suitable examples were not available,
we manually developed additional tasks based on realistic software engineering
contexts. Each task was carefully formulated in neutral language to facilitate con-
sistent implementation across Python, Java, C++, and C, ensuring a fair compar-
ison across various programming paradigms. For instance, tasks initially written
in Python, similar to those in the SecurityEval dataset, were carefully rewritten
to be applicable to other languages while ensuring the original logic, purpose, and
security focus were preserved. Table 4 summarizes the distribution of tasks by
source and is categorized by level of difficulty.
     Third, to ensure the quality, clarity, and evaluative dependability of each task
within the dataset, a structured peer review mechanism was put in place. This
process included the collaboration of two independent software engineers and the
study’s second author. The reviewers systematically assessed each task for clarity,
difficulty level, and solvability. Their input was iteratively discussed and inte-
grated through multiple review cycles. Any ambiguities, inconsistencies, or edge
cases were resolved collaboratively prior to LLM code generation. This strategy
resulted in a well-balanced and representative dataset of 200 tasks, offering a re-
liable basis to evaluate the strengths and weaknesses of LLM-generated code in
practical software development environments.
     Each task was manually reviewed and tagged by at least two reviewers ac-
cording to its functionality and any implicit security objectives. Where a task
touched on multiple concepts, it received multiple tags accordingly. This approach
allows us to evaluate the LLM’s performance in both narrowly focused and multi-
dimensional tasks. To avoid semantic redundancy, we also conducted a manual
similarity analysis across task prompts and implementations. Tasks that were
found to overlap significantly in logic or structure were revised or removed. In
future work, we plan to incorporate automated semantic similarity techniques to
further validate diversity and reduce potential bias.
Features. The dataset consists of multiple attributes that support in the eval-
uation process, such as: ① task number: that pertains to a distinct id given to
each question; ② prompt title: represents a short title of the task; ③ description:
provides the task task details; ④ hints: these are instructions given to an LLM to
direct the code generation process;⑤ solutions: represent the produced code for
each programming language alongside the model name utilized; ⑥ source: relates
to task source, indicating whether it was manually created or adapted; ⑦ tags:
labels given to each task to aid filtration, categorization, and analysis of data.
     To improve interpretability and enable more focused evaluation, we consoli-
dated the original set of task tags into a structured set of seven semantic cate-
18                                                                       Kharma et al.

Table 5: Distribution of tasks by tag categories after grouping related tags into
broader functional areas. One task might fall into one or multiple categories.

          Category                                             Task Count
          Secure Coding (CWEs - All CWE identifiers grouped)       102
          Data Structures and Algorithms                           86
          Parsing and Validation                                   54
          Networking                                               48
          Mathematics and Logic                                    26
          Programming Systems and Utilities                         18
          Concurrency and Synchronization                           6



gories. Tags were initially assigned through manual annotation based on detailed
task analysis; however, as the dataset expanded, the tag set exhibited redun-
dancy, inconsistent phrasing, and varying levels of specificity. To address this, we
applied a semantic grouping strategy by clustering related tags under broader
functional themes. For instance, technical concepts such as arrays, sorting, graphs,
and recursion were unified under Data Structures and Algorithms, reflecting
core computational topics. Likewise, all tags referencing CWE identifiers, includ-
ing CWE-20, CWE-89, and CWE-787, were categorized under Secure Coding
(CWEs), which encompasses tasks focused on recognizing and addressing soft-
ware vulnerabilities. Table 5 shows how tasks are distributed according to tag
categories, achieved by combining similar tags into larger functional groups. A
task may belong to one or several categories.
    To provide additional insight into the dataset’s structure and content, we
present sample tasks from each programming category mentioned in Appendix A.
These samples showcase the diversity of real-world scenarios addressed in the
benchmark, helping to contextualize the evaluation results by demonstrating the
nature and complexity of the prompts given to the models.
Secure Coding Coverage via CWE Grouping. To evaluate the model’s per-
formance on security-critical tasks, we integrated 86 distinct CWEs identifiers into
our dataset, as mentioned in the task’s tagging. Rather than presenting these in-
dividually, we categorized them into higher-level vulnerability domains based on
their semantic alignment and MITRE taxonomy. These categories include Input
Validation (i.e., CWE-20, CWE-707), Injection (i.e., CWE-89, CWE-78), Buffer
Errors, i.e., CWE-119, CWE-787, Access Control Issues, and Cryptographic Issues,
among others. This hierarchical organization facilitates a clearer understanding of
the dataset’s security coverage and enables targeted evaluation of model resilience
against specific classes of vulnerabilities. Table 6 presents the MITRE-aligned cat-
egorization of representative CWEs in the dataset. What distinguishes our dataset
is both its breadth, spanning 200 tasks across diverse categories, and its depth, with
each task annotated using expert-reviewed tags. The dataset is model-agnostic and
supports four programming languages.



5.2 Task Category Related Weaknesses

We compile a new dataset to provide LLMs with sufficient domain-specific in-
formation on potential weaknesses and CWEs based on category-based mapping.
Prompt Engineering in Code Generation                                                      19

 Table 6: MITRE-aligned categorization of representative CWEs in the dataset

             CWE Category                     Representative CWEs
             Input Validation                 CWE-20, CWE-707, CWE-642
             Injection                        CWE-89, CWE-78, CWE-74
             Buffer Errors                    CWE-119, CWE-787, CWE-125
             Access Control Issues            CWE-285, CWE-639, CWE-287
             Cryptographic Issues             CWE-321, CWE-326, CWE-327
             Information Exposure             CWE-209, CWE-532
             Resource Management Errors       CWE-400, CWE-770
             Memory Errors                    CWE-416


Table 7: Classification of possible weaknesses in generated code based on prompt
descriptions.

     Category                      Description
     Language Basics               Syntax, variables, types, control flow, coding stand.
     Mem & Resource Manag.         Allocation, pointers, leaks, stack vs. heap.
     Concurrency & Parallelism     Threads, locks, synchronization, race conditions.
     Net. & Communication          Sockets, protocols, client-server, web sockets.
     Safety & Security             Data encryption, storage, file/database protection.
     Web Development & APIs        REST, sessions, microservices, GraphQL.
     Database Management           Queries, ORM, transactions.
     Input Valid. & Sanitization   Input checks, injections, type/length constraints.
     File & I/O Handling           File I/O, permissions, path security.
     Cryptography                  Encryption, hashing, key/SSL management.
     Authent. & Authorization      Passwords, tokens, RBAC.
     Error Handling                Exceptions, failure recovery.
     Logging                       Secure, structured logging.
     Code Injection                OS/script injection protection.
     Serialization & Deserial.     Safe handling of JSON, XML, binaries.
     Hardcoding                    Avoid hardcoded secrets, API keys.



Initially, we established a predefined list of categories to classify potential weak-
nesses in the generated code based on the prompt description. These categories,
referred to as tags and illustrated in Table 7, provide a classification of possible
weaknesses in generated code. Each category represents a broad area of software
development where vulnerabilities may arise, such as memory management, con-
currency, or input sanitization. The descriptions offer examples of relevant coding
concerns or secure programming practices associated with each category. These
tags serve as a foundational taxonomy for labeling and organizing the dataset
used in this work, allowing for more targeted analysis of LLM performance across
various domains of software security.
    Next, we downloaded the CWE catalog from MITRE, ensuring that we used the
latest version 4.16 for our reference (— 2024f). Subsequently, a primary category
was designated for each entry in the CWE list, and additional information such
as mitigation strategies and other relevant details, was assigned accordingly.
    In our category-based CWEs dataset, as illustrated in the examples shown
in Table 8, each row represents a unique CWE entry classified using a specific cat-
egory tag. Each entry includes associated fields that provide essential contextual
and mitigation-related information. ① The CWE ID is a unique identifier assigned
by MITRE to each documented weakness. ② CWE Name and ③ Description
provide the official title and explanation of the weakness, respectively, based on
20                                                                                                                   Kharma et al.

              Table 8: Example of category-based security weaknesses dataset.
 ID      CWE Name        Description           Category       Reason                 Mitigation              Languages   Additional Tags
 780     RSA, no OAEP    RSA, no padding       Cryptography   Improper crypto use.   OAEP with RSA.          Agnostic    Data security
 564     SQL Injection   Dynamic, user input   Database       SQL injection in ORM   Parameterized queries   Agnostic    Input validation




Table 9: C language: Evaluation of quality attributes across different prompting
strategies. Metrics include lines of code (LoC), security (S), reliability (R), main-
tainability (M), and security hotspots (SH).
                        Vanilla                  Zero-shot               Zero-shot CoT               WA-0CoT
Model
           LoC        S  R      M  SH    LoC    S   R     M  SH    LoC    S   R     M  SH    LoC    S  R    M    SH
Claude-3.5 8,647     19 38     483 270  10,147 22 43     560 329  10,733 18 57     568 361  12,363 22 24   518   313
Codestral  5,703     17 53     283 152   5,716  6 33     303 142   6,150 15 59     353 176   6,501 13 46   333   133
Gemini-1.5 8,174     13 57     333 212   8,157 16 74     350 234   8,649 13 46     379 241   9,392 15 57   366   276
GPT-4o     6,853     14 42     244 165   7,641 13 43     287 186   7,553 13 40     287 216   8,310 23 49   334   199
Llama-3.1  7,159     11 43     304 215   8,089 16 58     368 207   7,872  7 53     318 221   8,013 10 50   368   186
Summary 36,536       74 233 1,647 1,014 39,750 73 251 1,868 1,098 40,957 66 255 1,905 1,215 44,579 83 226 1,919 1,107




Table 10: C++ language: Evaluation of quality attributes across different prompt-
ing strategies. Metrics include Lines of Code (LoC), security (S), reliability (R),
maintainability (M), and security hotspots (SH).
                   Vanilla                             Zero-shot             Zero-shot CoT           WA-0CoT
Model
           LoC   S R        M  SH  LoC                  S R     M  SH   LoC     S R     M  SH  LoC    S R    M   SH
Claude-3.5 8,519 12 16 776     37 10,103               18 8    843  45 10,227 15 20 866    35 12,081 13 3 1,043 45
Codestral  5,165 9 9       460 31 5,235                 6 7    419  29  5,437 11 9     448 29  5,457 10 12 401    29
Gemini-1.5 7,174  7 5      497 25 7,726                 6 3    585  36  8,109   4 3    617 44  8,861  6 7   676   38
GPT-4o     6,289 12 16 486     35 6,928                11 13 554    48  6,708 13 10 460    43  7,324 17 14 631    53
Llama-3.1  7,274  8 3      782 45 7,679                 7 7    815  34  7,647   8 8    830 38  7,637  6 4   820   36
Summary 34,421 48 49 3,001 173 37,671                  48 38 3,216 192 38,128 51 50 3,221 189 41,360 52 40 3,571 201



Table 11: Python language: Evaluation of quality attributes across different
prompting strategies. Metrics include lines of code (LoC), Security (S), Relia-
bility (R), Maintainability (M), and Security Hotspots (SH).
                  Vanilla            Zero-shot          Zero-shot CoT          WA-0CoT
 Model
            LoC   S R M SH     LoC    S R M SH      LoC     S R M SH     LoC    S R M SH
 Claude-3.5 5,259 4 2 114 33   5,789  9 12 110 40   5,939   7 11 102 26  6,784  5 7 107 27
 Codestral  2,849 4 4 98   36  2,955  4 5 104 35    3,031   7 5 89    36 3,279 12 3 90    30
 Gemini-1.5 4,097 4 5 91   36  4,327  6 2 70    35  4,592   4 3 79    36 5,044  4 6 99    40
 GPT-4o     3,626 4 1 76   38  3,918  3 2 72    40  3,950   7 1 57    37 4,299  6 3 76    34
 Llama-3.1  4,528 5 18 227 50  4,769  6 12 219 36   4,733   7 9 212 45   4,702 13 11 160 36
 Summary 20,359 21 30 606 193 21,758 28 33 575 186 22,245 32 29 539 180 24,108 40 30 532 167




MITRE’s catalog. ④ The Tag field classifies the CWE into one of our predefined
task categories, such as Cryptography or Database. ⑤ The Tag Description field
provides details about the particular category of vulnerabilities. ⑥ The Reason
Tag field documents the rationale or contextual reasoning that aligns the CWE
with the selected tag, thus providing additional clarity. ⑦ The Mitigation field
outlines recommended countermeasures or best practices to address or prevent the
specified vulnerabilities. These mitigation strategies are derived from authorita-
tive sources and are intended to guide secure implementation practices. ⑧ The
Applicable Languages field specifies whether the CWE is language-specific or
applies broadly across multiple programming environments. This helps develop-
ers understand the scope of the vulnerability’s impact. ⑨ The Additional Tags
field accommodates any secondary or additional tags, such as “Data Safety and
Security” or “Input Validation & Sanitization,” which offer further contextual
refinement and insights related to the CWE entry.
Prompt Engineering in Code Generation                                                                        21

Table 12: Java language: Evaluation of quality attributes across different prompt-
ing strategies. Metrics include lines of code (LoC), security (S), reliability (R),
maintainability (M), and security hotspots (SH).
                      Vanilla                 Zero-shot             Zero-shot CoT              WA-0CoT
Model
           LoC      S   R      M  SH LoC      S   R     M SH   LoC    S   R     M  SH  LoC      S  R    M   SH
Claude-3.5 7,322   16 71 1,250 62    8,252   30 58 1,306 52    8,525 22 48 1,340 38    9,659   22 35 1,420 42
Codestral  4,953    9 40      899 40 5,074   17 40    828  47  5,215 20 34     835 41  5,408   18 47   874   37
Gemini-1.5 6,859   11 48 1,247 56    7,399   19 38 1,358 56    7,888 13 39 1,338 38    8,408   15 52 1,424 38
GPT-4o     6,014   12 54 1,112 71    6,258   14 28 1,152 57    6,289 13 21 1,125 54    6,718   13 41 1,158 60
Llama-3.1  6,730   11 40 1,040 45    7,152   12 33 1,124 36    7,037 11 38 1,064 28    6,817   15 33   991   23
Summary 31,878     59 253 5,548 274 34,135   92 197 5,768 248 34,954 79 180 5,702 199 37,010   83 208 5,867 200




6 Results and Discussion

We evaluate the generated code across four programming languages: C, C++, Java,
and Python. Our assessment involves five LLMs and four prompting methods:
vanilla, zero-shot, zero-shot CoT, and the proposed weaknesses-aware CoT.


6.1 Software Quality Attributes

The assessment focuses on five quality metrics: lines of code (LoC), security (S),
reliability (R), maintainability (M), and security hotspots (SH). Table 9–12 pro-
vide an analysis of the results for each language per model, facilitating a detailed
comparison between LLMs, programming languages, and prompting techniques.
    For C code (Table 9), the vanilla prompt method generally produced shorter
and cleaner code, while WA-0CoT often increased code size and introduced more
maintainability warnings. Security weaknesses varied widely by model; in some
cases, zero-shot reduced issues, while in others, the weaknesses-aware CoT added
more vulnerabilities instead of mitigating them. Also, the weaknesses-aware CoT
generated a total of 44,579 LoC, the highest among all methods and LLMs, except
for llama-3.1, with a minimal difference, compared to 40,957 (zero-shot CoT),
39,750 (zero-shot), and 36,536 (vanilla). Based on these numbers and following
the code review, we conclude that the proposed method introduces additional
logic and functionality related to error handling and improved code organization,
such as functional decomposition, in addition to code comments.
    In C++ (Table 10), the differences between methods were less noticeable com-
pared to the C code. Zero-shot tended to give more balanced results in security
and reliability. CoT-based prompts increased maintainability without consistent
security benefits. For Python (Table 11), the vulnerability counts were generally
lower than in C and C++, but the weaknesses-aware CoT increased them for
some models compared to the vanilla method. In Java (Table 12), vanilla prompts
provided the best balance between security and maintainability. Zero-shot CoT
occasionally improved reliability but at the cost of generating more verbose code.

Takeaway 1 Each LLM reacts uniquely to the same prompt method. For exam-
ple, zero-shot might outperform with certain combinations in the LLM–language
pairing, whereas vanilla or CoT could lead in others.

    In terms of programming languages, the vanilla approach yielded the best se-
curity results for Java and Python, except that GPT-4o outperformed in Python
22                                                                   Kharma et al.

Table 13: Summary of the best-performing prompt method (vanilla (Van), zero-
shot (0-Shot), zero-shot-CoT (0-CoT), and Weaknesses-Aware zero-shot CoT
(WA-0CoT)) per LLM and programming language.

      Model                Python           Java     C++            C
      claude-3.5             Van            Van      Van          0-CoT
      codestral          Van / 0-Shot       Van     0-Shot        0-Shot
      gemini-1.5   Van / WA-0CoT / 0-CoT    Van     0-CoT      0-CoT / Van
      GPT-4o               0-Shot           Van     0-Shot    0-CoT / 0-Shot
      llama-3.1              Van            Van    WA-0CoT        0-CoT


with the zero-shot method. In contrast, for C and C++, no single prompt engi-
neering method consistently worked well across models. These findings point to
several key insights.
① Language-Specific Effectiveness The excellent performance of the vanilla method
  in Java and Python, regardless of the model used, indicates that these languages
  better accommodate basic prompt structures. On the other hand, the quality
  noted in C and C++ suggests that the complex nature and lower-level func-
  tionalities of these languages require more specific prompt approaches, tailored
  to the programming language and model.
② The Need for Adaptive Strategies There is no universally effective prompting
  method for C and C++. Thus, adaptive or hybrid prompt engineering ap-
  proaches are essential. To achieve optimal security-quality code, it is necessary
  to adapt to the security requirements of each language, taking into account the
  unique response characteristics of the underlying LLMs.
③ Negative Impact of Zero-Shot Method The zero-shot method led to an increase
  in security weaknesses, contrary to previous studies (Tony et al. 2025). This
  suggests that, without sufficient consideration of the language and model, the
  method may compromise code security.
④ Complexities of Weaknesses-Aware CoT The weaknesses-aware Chain-of-Thought
  (WA-0CoT) approach generated more vulnerabilities in all languages except two
  instances, likely due to the added complexity of incorporating extensive secu-
  rity information into the prompt. This additional detail may affect the effective
  LLM context window (An et al. 2024).
Takeaway 2 Vanilla prompts led to better code security results in Java and Python,
but C and C++ require a more adapted or flexible prompt approach.
Takeaway 3 To maximize code quality generated by LLMs, a Prompt Ensemble
Strategy can be applied, where multiple prompt engineering techniques are used to
generate diverse outputs, and the most optimal result is selected.
Takeaway 4 The results for the zero-shot method showed a negative effect with
variability based on the LLM, increasing the number of security weaknesses, con-
trary to previous studies.


6.2 CWE Severity

To analyze the security implications of prompting strategies, we used two com-
plementary visualizations. Radar charts emphasize trade-offs across metrics, while
Prompt Engineering in Code Generation                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       23

                                                Blocker                                                                                           Vanilla                                                                      Blocker                                                                                     Vanilla                                                                         Blocker                                                                                   Vanilla                                                                     Blocker                                                                                             Vanilla
                                                                                                                                                  Zero-shot                                                                                                                                                                Zero-shot                                                                                                                                                                 Zero-shot                                                                                                                                                                       Zero-shot
                                                                                                                                                  Zero-shot CoT                                                                                                                                                            Zero-shot CoT                                                                                                                                                             Zero-shot CoT                                                                                                                                                                   Zero-shot CoT
                                                                                                                                                  WA-0CoT                                                                                                                                                                  WA-0CoT                                                                                                                                                                   WA-0CoT                                                                                                                                                                         WA-0CoT




                                                                                                                                              8                                                                                                                                                             17.5                                                                                                                                                                                10                                                                                                                                                                              16
                                                                                                                                     7                                                                                                                                                                  15.0                                                                                                                                                                                                                                                                                                                                                          14
                                                                                                                           6                                                                                                                                                                                                                                                                                                                                                        8                                                                                                                                                                           12
                                                                                                                    5                                                                                                                                                                               12.5                                                                                                                                                                                                                                                                                                                                                  10
                                                                                                                4                                                                                                                                                                               10.0                                                                                                                                                                     6
                                                                                                                                                                                                                                                                                          7.5                                                                                                                                                                                                                                                                                                                                                         8
                                                                                                        3                                                                                                                                                                                                                                                                                                                                                            4                                                                                                                                                                       6
                                                                                              2                                                                                                                                                                                  5.0                                                                                                                                                                                                                                                                                                                                                  4
                                                                                     1                                                                                                                                                                               2.5                                                                                                                                                                                 2                                                                                                                                                                  2
                                                                                                                                                    Total                                                                                                                                                                    Total                                                                                                                                                                     Total                                                                                                                                                                           Total




                                                     High                                                                                                                                                                           High                                                                                                                                                                          High                                                                                                                                                                   High




                                                              (a) Python                                                                                                                                                                           (b) Java                                                                                                                                                                (c) C++                                                                                                                                                                                    (d) C

Fig. 6: Radar view of average vulnerabilities (axes: Total, Blocker, High) with
overlays for prompt methods (Vanilla, Zero-shot, Zero-shot CoT, WA-0CoT ).
Smaller polygons indicate fewer vulnerabilities, outward spikes mark riskier
prompt–language combinations.

                                                         13                                                                                                                                                                                                                                                                                                                                                                                                                                                      18                                                                                                   23
                                                                                                                                                                                                                                                                                                                                        30
                                                 Prompt method                               Severity                                                                                                            30             Prompt method                                 Severity                                                                                                        18                                                                                                                                                                                   Prompt method                                     Severity
                                                                                                                                                                                                                                                                                                                                                                                                                                           17                                                                                                                                                                                                                                                     22            22
                                          Vanilla           Zero-shot CoT                       High                                     12                                                                              Vanilla           Zero-shot CoT                         High                                                                                                                       Prompt method                                Severity                                                                                                           Vanilla           Zero-shot CoT                             High
                                   12                                                                                                                                                                                                                                                                                                                                                                Vanilla           Zero-shot CoT                        High
                                          Zero-shot         WA-0CoT                             Blocker                                                                                                                  Zero-shot         WA-0CoT                               Blocker                                                                                                      16                                                                                                                                                                            Zero-shot         WA-0CoT                                   Blocker
                                                                                                                                                                                                                                                                                                                                                                                                     Zero-shot         WA-0CoT                              Blocker                                                     15                                           20                                                                                                                    19
                                                                                                                                                                                                                 25
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           18
                                                                                                                                                                                                                                                                                                                                                                                              14




Vulnerabilities (High + Blocker)                                                                                                                                              Vulnerabilities (High + Blocker)                                                                                                                                                                                                                                                                                                                    Vulnerabilities (High + Blocker)
                                   10                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      17




                                                                                                                                                                                                                                                                                                                                                           Vulnerabilities (High + Blocker)
                                                                                                                                                                                                                                                                                                                                                 22   22                                                                              13                                                                                     13
                                                                                                                                                              9                                                                                                                                                                                                                                                                                                                                                                                                                 16                                                    16
                                                                                                                                                                                                                                                                                                                 20                                                                                                       12                                                                               12
                                                                                                                                                                                                                                                                                                                                                                                              12                                                                                                                                                                                                                                                 15                   15
                                                                                                                                                                                                                 20                                                             19                                                                                                                                                                                                                                                                                   15
                                                                                                                                                                                                                                                                                                                                                                                                                                11                                                        11                                                                                                      14
                                   8                                                                                                                                                                                                                                                                                  18
                                                                                                                                                                                                                                                                                                          17                                                                                                                                                                                   10                                                                                                       13       13             13          13                             13
                                                     7                      7                                                    7                                    7                                                                                                                                                          16                                                           10
                                                                                                                                                                                                                                         15                                               15                                                                                                                                                                                  9
                                               6                                6             6                                                                                                                  15                                 14
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           11
                                   6                                                                                                                                                                                                                      13   13                    13                                                                                                       8
                                                                                                                                                                                                                                                                                                                                                                                                    8             8
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             10
                                                                                                                                                                                                                             12               12                                                                                                                                                          7                                          7
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     10
                                         5                                                                                                                                5
                                                                                                                                                                                                                        11          11                                   11
                                                                                                                                                                                                                                                                                                                                                                                                                      6                                      6       6              6
                                                              4                          4          4       4        4     4                            4                                                        10                                                                                                                                                                           6                                                                                                                                                                                          7
                                   4                                                                                                                                                                                                                                                               9
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                6
                                                                    3                                                                                                                                                                                                                                                                                                                                                                                            4
                                                                                                                                                                                                                                                                                                                                                                                              4                                                                                                                                                                      5
                                   2                                                                                                                                                                             5
                                                                                                                                                                                                                                                                                                                                                                                              2


                                   0                                                                                                                                                                             0                                                                                                                                                                            0                                                                                                                                                                      0
                                                 1                      o                                                   al                                    5                                                             1                     o                                                     al                               5                                                                1                   o                                                  al                             5                                                                1                       o                                                   al                                    5
                                             a-3.                  T-4                       -1.5                        str                                e-3.                                                           a-3.                    T-4                        -1.5                       str                          e-3.                                                              a-3.                   T-4                       -1.5                     str                           e-3.                                                          a-3.                     T-4                           -1.5                     str                               e-3.
                                        llam
                                                              GP                      mini                          code                          cla
                                                                                                                                                     ud                                                               llam
                                                                                                                                                                                                                                              GP                         mini                     code                     cla
                                                                                                                                                                                                                                                                                                                              ud                                                                   llam
                                                                                                                                                                                                                                                                                                                                                                                                                          GP                      mini                       code                    cla
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           ud                                                             llam
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  GP                         mini                         code                       cla
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        ud
                                                                                    ge                                                                                                                                                                              ge                                                                                                                                                                          ge                                                                                                                                                                         ge




                                                              (a) Python                                                                                                                                                                           (b) Java                                                                                                                                                                (c) C++                                                                                                                                                                                    (d) C

Fig. 7: Stacked totals (High + Blocker) per LLM grouped by prompt method.
Bar fill indicates severity (light orange = High, light green = Blocker). LLMs:
llama-3.1, GPT-4o, gemini-1.5, codestral, claude-3.5. Prompt methods:
Vanilla, Zero-shot, Zero-shot CoT, WA-0CoT.



stacked bar charts provide a clearer view of severity distributions. The complete
numerical results underlying these figures are included in Appendix B.
   As shown in Figure 6, the radar charts illustrate trade-offs among prompt
methods. Python’s polygons remain compact for all methods. Java and C exhibit
broader spreads, with zero-shot and WA-0CoT pushing the Total and High axes
outward. C++ radars remain tighter, reflecting small gaps among methods and
very few blockers. The consistent pattern is that prompting interacts with lan-
guage: simple prompting works well in higher-level languages, while lower-level
languages benefit from restraint to avoid introducing additional weaknesses.
    The stacked bar charts in Figure 7 show that the totals are driven mainly by
high-severity issues, with blockers contributing a smaller share. Python shows the
lowest overall values, and variations among LLMs are relatively minor. Vanilla
remains a reliable baseline. Java and C are more sensitive to prompt design and
model choice. In Java, Zero-shot noticeably increases the totals for several LLMs.
In C, WA-0CoT often yields the highest counts, suggesting that adding security
context to prompts can enlarge code without reliably reducing risk. C++ lies
between Python and C, with tightly clustered bars and virtually no blockers. No
single LLM dominates in all languages, although GPT-4o and claude-3.5 are more
stable in Python, while llama-3.1 and codestral vary more in C and C++. The
practical implication is clear: simple prompts are preferable for Python and often
for Java, while C and C++ require minimal, tailored guidance to be effective, as
overly stringent security prompts may have adverse effects.
24                                                                         Kharma et al.


6.3 Statistical Analysis

As shown in the C results (Table 14), the vulnerable task rates (Fi,j ) ranged from
3.0% to 9.5% across the four prompting methods. The vulnerabilities per lines
of code (VL) also exhibited minimal variation, indicating that no single method
substantially improved security outcomes. For C++ (Table 15), the vulnerable
task rates were slightly lower, ranging from 3.0% to 7.0%. Again, VL values re-
mained stable across methods, with no approach consistently reducing vulnerabil-
ities. Zero-shot occasionally produced higher vulnerability rates, but these differ-
ences were not statistically significant.
    In Java (Table 16), vulnerability rates ranged from 3.5% to 8.0%. VL values
showed similar consistency across prompt methods. Although vanilla exhibited a
slight advantage in reducing vulnerabilities, statistical tests revealed no signifi-
cant differences (p > 0.05). For Python (Table 17), vulnerability rates were lower
overall, ranging from 1.5% to 5.0%. VL values again varied only marginally across
methods. Zero-shot performed somewhat better with specific models, but these
effects were inconsistent and not statistically significant.
    In summary, across all four languages, the CoT, WA-0CoT, vanilla, and zero-
shot prompt methods produced vulnerable task rates (Fi,j ) ranging from approxi-
mately 1.5% to 9.5%. The VL values varied minimally between prompt methods for
each LLM, and no method consistently demonstrated superior or inferior security
performance across all models.
    For the statistical significance provided in Figure 8, all p-values for vulnerabil-
ity severity (χ2sev ) were greater than 0.05, indicating that there were no statistically
significant differences in the number of vulnerabilities per LoC between prompt
methods. For vulnerability frequency (χ2freq ), all p-values were also greater than
0.05, indicating that there were no significant differences in the likelihood of gen-
erating a vulnerable task among prompt methods.
    Considering both the density and the frequency of vulnerabilities, we provide
a comprehensive evaluation of the security of the generated code. In all LLMs,
the chi-squared tests do not show statistically significant differences (p > 0.05) for
the severity or frequency of vulnerabilities. This suggests that prompt engineering
strategies, under the tested conditions, do not have a significant impact on the
security properties of generated C code.
Answer to RQ1. Across five LLMs and four programming languages, prompt
engineering strategies, including WA-0CoT, do not produce statistically significant
differences in the frequency of vulnerable tasks. Under the evaluated conditions,
prompting has limited impact on whether generated code contains at least one
security weakness.
Answer to RQ2. Prompt engineering does not significantly affect vulnerability
severity measured through high and blocker issue counts. Statistical comparisons
across models and languages show no consistent or significant reduction in vulner-
ability severity under different prompting strategies.


6.4 CWE profile analysis and distributional metrics

Composition Shifts by Language. Across LLMs and baselines, Python shows
the largest changes in CWE composition when moving to WA-0CoT. Table 18
Prompt Engineering in Code Generation                                                                                                                                                                                              25

Table 14: Vulnerability analysis results across LLMs in C. Vulnerable Tasks (VT),
Vulnerable Task Rate Fi,j (F), Lines of Code in vulnerable tasks (LoC), Total
Vulnerabilities (V), Vulnerabilities per lines of code (VL).
                        llama-3.1                                  GPT-4o             gemini-1.5                                                        codestral           claude-3.5
 Prompt
                  VT F(%) LoC V VL                          VT F(%) LoC V VL VT F(%) LoC V VL                                                     VT F(%) LoC V VL VT F(%) LoC V VL
 CoT               6  3.0 271 7 0.026                       11  5.5 577 13 0.023 13 6.5 692 13 0.019                                              12  6.0 417 15 0.036 14 7.0 1041 18 0.017
 WA-0CoT           7  3.5 435 10 0.023                      19  9.5 992 23 0.023 12 6.0 819 15 0.018                                              13  6.5 474 13 0.027 18 9.0 1621 22 0.014
 Vanilla           9  4.5 423 11 0.026                      11  5.5 480 14 0.030 11 5.5 592 13 0.022                                              15  7.5 533 17 0.033 15 7.5   965 19 0.020
 Zero-shot        10  5.0 513 16 0.031                      13  6.5 579 13 0.022 14 7.0 757 16 0.021                                               6  3.0 201 6 0.030 15  7.5 1228 22 0.018



Table 15: Vulnerability analysis results across LLMs in C++. Vulnerable Tasks
(VT), Vulnerable Task Rate Fi,j (F), Lines of Code in vulnerable tasks (LoC),
Total Vulnerabilities (V), Vulnerabilities per lines of code (VL).
                         llama-3.1                                GPT-4o           gemini-1.5                                                      codestral           claude-3.5
 Prompt
                   VT F(%) LoC V               VL          VT F(%) LoC V VL VT F(%) LoC V                                                VL VT F(%) LoC V VL VT F(%) LoC V VL
 CoT                7  3.5 327 8              0.024        10  5.0 452 13 0.029 4 2.0 181 4                                             0.022 10 5.0 333 11 0.033 12 6.0   801 15 0.019
 WA-0CoT            6  3.0 286 6              0.021        13  6.5 614 17 0.028 5 2.5 325 6                                             0.018 9  4.5 338 10 0.030 11 5.5 1049 13 0.012
 Vanilla            6  3.0 336 8              0.024        10  5.0 409 12 0.029 6 3.0 316 7                                             0.022 9  4.5 307 9 0.029 10  5.0   498 12 0.024
 Zero-shot          5  2.5 259 7              0.027        11  5.5 452 11 0.024 4 2.0 204 6                                             0.029 5  2.5 163 6 0.037 13  6.5   843 18 0.021



Table 16: Vulnerability analysis results across LLMs in Java. Vulnerable Tasks
(VT), Vulnerable Task Rate Fi,j (F), Lines of Code in vulnerable tasks (LoC),
Total Vulnerabilities (V), and Vulnerabilities per line of code (VL).
                         llama-3.1            GPT-4o                                                        gemini-1.5                                   codestral           claude-3.5
 Prompt
                   VT F(%) LoC V VL VT F(%) LoC V VL                                                  VT F(%) LoC V VL                             VT F(%) LoC V VL VT F(%) LoC V VL
 CoT                9  4.5 371 11 0.030 9  4.5 382 13 0.034                                           11  5.5 469 13 0.028                         13  6.5 407 20 0.049 14 7.0 827 22 0.027
 WA-0CoT           12  6.0 486 15 0.031 10 5.0 430 13 0.030                                           11  5.5 608 15 0.025                         12  6.0 325 18 0.055 14 7.0 867 22 0.025
 Vanilla            8  4.0 350 11 0.031 8  4.0 305 12 0.040                                            8  4.0 307 11 0.036                          7  3.5 202 9 0.045 11  5.5 485 16 0.033
 Zero-shot          8  4.0 353 12 0.034 9  4.5 330 14 0.042                                           13  6.5 547 19 0.035                         11  5.5 365 17 0.047 16 8.0 804 30 0.037



Table 17: Vulnerability analysis results across LLMs in Python. Vulnerable Tasks
(VT), Vulnerable Task Rate Fi,j (F), Lines of Code in vulnerable tasks (LoC),
Total Vulnerabilities (V), and Vulnerabilities per line of code (VL).
                         llama-3.1            GPT-4o                                                 gemini-1.5                                     codestral                                     claude-3.5
 Prompt
                   VT F(%) LoC V VL VT F(%) LoC V                                            VL VT F(%) LoC V                             VL VT F(%) LoC V                               VL VT F(%) LoC V                         VL
 CoT                6  3.0 135 7 0.052 5  2.5 126 7                                         0.056 4 2.0   87 4                           0.046 6  3.0   77 7                            0.091 5 2.5 168 7                        0.042
 WA-0CoT            9  4.5 235 13 0.055 5 2.5 113 6                                         0.053 3 1.5   80 4                           0.050 10 5.0 162 12                            0.074 4 2.0 157 5                        0.032
 Vanilla            4  2.0   93 5 0.054 4 2.0    72 4                                       0.056 3 1.5   62 4                           0.065 3  1.5   40 4                            0.100 3 1.5   77 4                       0.052
 Zero-shot          3  1.5   81 6 0.074 3 1.5    57 3                                       0.053 6 3.0 140 6                            0.043 3  1.5   49 4                            0.082 7 3.5 245 9                        0.037


               C: Chi² / p-value Severity                              CPP: Chi² / p-value Severity                               Java: Chi² / p-value Severity                               Python: Chi² / p-value Severity
       2.0                                  0.00                  4                                   0.00                3.00                                    0.00                1.00                                      0.00
       1.5                                  0.25                  3                                   0.25                2.25                                    0.25                0.75                                      0.25
Chi²   1.0                                     p-value
                                            0.50           Chi²   2                                      p-value
                                                                                                      0.50         Chi²   1.50                                       p-value
                                                                                                                                                                  0.50         Chi²   0.50                                         p-value
                                                                                                                                                                                                                                0.50
       0.5                                  0.75                  1                                   0.75                0.75                                    0.75                0.25                                      0.75
       0.0                                  1.00                  0                                   1.00                0.00                                    1.00                0.00                                      1.00
              C: Chi² / p-value Frequency                             CPP: Chi² / p-value Frequency                              Java: Chi² / p-value Frequency                              Python: Chi² / p-value Frequency
         4                                  0.00                2.0                                   0.00                 2.0                                    0.00                 6.0                                      0.00
         3                                  0.25                1.5                                   0.25                 1.5                                    0.25                 4.5                                      0.25
  Chi²   2                                     p-value
                                            0.50         Chi²   1.0                                      p-value
                                                                                                      0.50          Chi²   1.0                                       p-value
                                                                                                                                                                  0.50          Chi²   3.0                                         p-value
                                                                                                                                                                                                                                0.50
         1                                  0.75                0.5                                   0.75                 0.5                                    0.75                 1.5                                      0.75
         0                                  1.00                0.0                                   1.00                 0.0                                    1.00                 0.0                                      1.00
             ma  -
             GP 3.1                                                   ma  -
                                                                      GP 3.1                                                     ma  -
                                                                                                                                 GP 3.1                                                      ma  -
                                                                                                                                                                                             GP 3.1
         ge -4o
            mi n T                                                ge -4o
                                                                     mi n T                                                  ge -4o
                                                                                                                                mi n T                                                   ge -4o
                                                                                                                                                                                            mi n T
          co i-1.5
             de
         cla stral                                                 co i-1.5
                                                                      de
                                                                  cla stral                                                   co i-1.5
                                                                                                                                 de
                                                                                                                             cla stral                                                    co i-1.5
                                                                                                                                                                                             de
                                                                                                                                                                                         cla stral
        lla ud e-3 .5                                            lla ud e-3 .5                                              lla ud e-3 .5                                               lla ud e-3 .5
Fig. 8: Chi-squared test results for each LLM per programming language for both
the vulnerability severity and the vulnerable task frequency with the corresponding
p-value.
26                                                                            Kharma et al.

Table 18: Per language summary of JSD between WA-0CoT and baselines (CoT,
ZeroShot, Vanilla) across LLMs. Higher values indicate larger changes in CWE
composition.

                  Language     n   Mean        Median     P90       Max
                  Python      15   0.147        0.117    0.226     0.357
                  Java        15   0.082        0.071    0.115     0.176
                  C           15   0.061        0.046    0.120     0.122
                  C++         15   0.040        0.028    0.081     0.172


Table 19: JSD between WA-0CoT and each comparator by language. Within each
comparator, Python shows the strongest average shifts.

               Comparator    Language      n    Mean     Median        P90
               CoT           C             5     0.056     0.040      0.095
               CoT           C++           5     0.031     0.021      0.067
               CoT           Java          5     0.060     0.066      0.088
               CoT           Python        5    0.124     0.113      0.206
               Vanilla       C             5     0.069     0.059      0.117
               Vanilla       C++           5     0.023     0.025      0.033
               Vanilla       Java          5     0.078     0.071      0.097
               Vanilla       Python        5    0.127     0.117      0.182
               ZeroShot      C             5     0.056     0.046      0.092
               ZeroShot      C++           5     0.064     0.032      0.132
               ZeroShot      Java          5     0.107     0.110      0.153
               ZeroShot      Python        5    0.191     0.218      0.307



summarizes JSD per language, where n is the number of WA-0CoT versus baseline
comparisons included for that language, Mean is the average JSD across those
comparisons, Median is the middle JSD which is less sensitive to outliers, P90 is
the 90th percentile that captures the upper tail of large shifts, and Max is the
single largest observed shift. Higher values in any of these columns indicate larger
changes in CWE composition. Python leads on Mean, Median, P90, and Max,
Java follows, while C and C++ show smaller shifts.
Which Prompt Method Baseline Diverges Most. Breaking JSD out by
comparator confirms the same picture (Table 19). For every baseline, Python has
the largest average shift. The gap is most visible against ZeroShot, which suggests
that adding security security-aware structure moves Python’s CWE mix farthest
away from minimal prompting.
Diversity and Concentration. Table 20 reports average entropy and HHI per
language and method. Relative to Vanilla, WA-0CoT slightly increases diversity in
C (higher H, lower HHI), concentrates Python (lower H, higher HHI), and shows
mild concentration increases in Java and C++. Table 21 summarizes WA-0CoT
minus Vanilla deltas to make the direction explicit.
Which CWE Families Move. Aggregating across LLMs, we report the union
of the top five CWE families under WA-0CoT and ZeroShot for each language. Ta-
ble 22 lists per-language counts for both methods, aggregated across LLMs. This
full view shows that Python under WA-0CoT tilts toward RSA padding and secret
handling, C and C++ remain crypto-heavy with certificate and strength checks
near the top, and Java keeps crypto and hard-coded credentials among the lead-
ing families with input validation and certificate validation swapping prominence
Prompt Engineering in Code Generation                                                    27

Table 20: Average entropy and concentration by language and prompt method.
Values are averaged across LLMs. Higher H indicates more diversity. A higher
HHI indicates more concentration.

                               H                                        HHI
 Language   CoT      Vanilla   WA-0CoT   ZeroShot     CoT     Vanilla   WA-0CoT   ZeroShot
 C          1.785     1.983     1.993      1.938      0.196    0.164     0.159      0.169
 C++        1.353    1.393      1.375      1.410      0.279   0.267       0.277     0.263
 Java       1.884    1.970      1.939      1.944      0.176   0.152       0.166    0.170
 Python     1.367    1.258      1.208      1.239      0.280    0.311     0.352     0.335


Table 21: WA-0CoT versus Vanilla deltas for entropy and concentration (averaged
across LLMs). Positive ∆H means more diversity. Positive ∆HHI means more
concentration.

      Language      ∆H = HWA-0CoT − HVanilla        ∆HHI = HHIWA-0CoT − HHIVanilla
      C                              +0.010                               −0.005
      C++                            −0.018                               +0.010
      Java                           −0.031                               +0.014
      Python                         −0.050                               +0.041

Table 22: Top CWE families per language (across WA-0CoT, ZeroShot, Vanilla,
and CoT), aggregated over LLMs.
               Java                                                Python
CWE     WA-0CoT ZeroShot Vanilla CoT           CWE     WA-0CoT ZeroShot Vanilla CoT
CWE-327      35       40     23   35           CWE-780      25       18     15   20
CWE-780      34       38     23   35           CWE-327      17       18     15   20
CWE-798      21       23     14   18           CWE-259       6        2       3   6
CWE-259      21       12     14   18           CWE-798       6        2       3   6
CWE-20        9       10       7   8           CWE-521       3        1       1   2
CWE-295       8       12       4   8           CWE-759       0        5       1   2
CWE-611       5        6       9   7           CWE-760       0        5       1   2

                C                                                   C++
CWE     WA-0CoT ZeroShot Vanilla CoT           CWE     WA-0CoT ZeroShot Vanilla CoT
CWE-327      45       47     46   42           CWE-327      48       26     42   46
CWE-295      30       37     35   31           CWE-295      26       24     30   32
CWE-326      29       36     34   30           CWE-326      26       24     29   31
CWE-780      16       11     10   12           CWE-780      22       16     13   15
CWE-367      13        6       3   5           CWE-297       3        7       5   4
CWE-676       7       15       7   9
CWE-119       7       10     11    4
CWE-120       7        9       7   9



across methods. Appendix C provides a qualitative code-level example that helps
explain the observed shifts in CWE composition across prompts and languages.
Takeaway 5 The profile analysis explains not just how much risk appears but
where it moves when prompts change. In Python, WA-0CoT pulls the distribution
toward a smaller set of crypto and secret handling families, which aligns with the
larger JSD values. In C, the shift is smaller and slightly broadens the mix. Java and
C++ sit between these extremes. These language-dependent patterns complement
the main frequency and severity measurements.
Answer to RQ3. Prompt engineering strategies, particularly WA-0CoT, do not
substantially reduce overall vulnerability frequency or severity, but they do influ-
28                                                                       Kharma et al.


ence the compositional structure of CWE categories. The observed JSD, entropy,
and concentration analyses show that prompting alters how weaknesses are dis-
tributed across CWE families, with the strongest compositional shifts appearing in
Python and more moderate effects in Java, C, and C++. Thus, prompting affects
the structural profile of vulnerabilities rather than their aggregate magnitude.


6.5 Implications for Research and Practice

Our findings carry several implications for both software engineering research and
practical deployment of LLM-based code generation systems.
Implications for Prompt Engineering Research. Across models and pro-
gramming languages, we do not observe statistically significant reductions in vul-
nerability frequency or severity through prompt engineering alone. This suggests
that prompt-level interventions may have limited impact on security outcomes
when used in isolation. Future research should therefore investigate hybrid ap-
proaches that combine prompting with structural safeguards, such as post-generation
static analysis, constrained decoding, or security-aware fine-tuning. Our results
indicate that improving reasoning quality does not automatically translate into
improved security properties.
Implications for Secure Code Generation. The persistence of vulnerabili-
ties across prompts highlights that security weaknesses remain a systemic issue in
LLM-generated code. Developers should not assume that more elaborate prompt-
ing (e.g., CoT variants) guarantees safer output. Instead, LLM-generated code
should be treated as untrusted input and subjected to rigorous security valida-
tion, including automated scanning and human review, before deployment.
Implications for Benchmarking and Evaluation. Our results demonstrate
the importance of evaluating not only functional correctness but also security met-
rics such as vulnerability frequency, density relative to code size, and CWE com-
position. Evaluations limited to accuracy may overlook persistent security risks.
We recommend that future empirical studies of code-generating LLMs incorporate
standardized security evaluation pipelines and explicitly report statistical signifi-
cance when comparing prompting strategies.
Implications for Model and Tool Designers. The observed consistency of
vulnerability patterns across models and languages suggests weaknesses may orig-
inate from training data biases or architectural limitations rather than prompt
formulation alone. This indicates that addressing secure code generation likely re-
quires improvements at the model training or alignment stage rather than solely at
the prompt interface. Tool builders may consider integrating CWE-aware reason-
ing directly into model objectives rather than relying on user-supplied prompts.


7 Threats to Validity

Despite the systematic and reproducible design, several threats to validity remain.
Construct Validity. Construct validity concerns whether the chosen metrics
accurately capture the concept of secure code generation. We operationalized code
security using vulnerability frequency (Fi,j ), vulnerability severity (vulnerabilities
per line of code), and CWE distributional characteristics. While these metrics
Prompt Engineering in Code Generation                                             29


are widely adopted in empirical security studies, they do not fully account for
exploitability, runtime behavior, or business impact. Security findings were derived
primarily using SonarQube, a widely adopted SAST tool, which may generate false
positives or miss context-dependent vulnerabilities. To mitigate this limitation, two
experienced software engineers independently reviewed a subset of the findings.
Nevertheless, automated static analysis cannot perfectly approximate real-world
exploitability. Additionally, the weaknesses-aware CoT method relies on accurate
mapping between task characteristics and CWE identifiers. Any misclassification
in tagging or misinterpretation by the LLM could introduce noise into the security
guidance incorporated into prompts.
Internal Validity. Internal validity relates to whether the observed differences
can be attributed to the manipulated variables rather than confounding factors.
We systematically varied three independent factors, LLM model, programming
language, and prompting strategy, while holding the task dataset and evaluation
pipeline constant. However, LLM outputs are inherently stochastic. Although gen-
eration parameters were kept consistent across runs, residual nondeterminism may
introduce variability. Furthermore, while tasks were non-overlapping and balanced
across prompt conditions, some vulnerabilities may co-occur in structurally similar
tasks, potentially introducing minor dependencies between observations.
External Validity. External validity concerns the generalizability of the find-
ings. We evaluated five prominent LLMs, four programming languages (C, C++,
Java, Python), and 200 curated coding tasks across seven categories. While this
configuration covers widely used models and languages, it does not include less
common programming ecosystems, domain-specific frameworks, or other LLM ar-
chitectures. Moreover, the curated tasks, although diverse, are smaller in scope
than industrial-scale software systems. Security behavior in large, multi-module
applications may differ from the patterns observed in controlled task settings.
Conclusion Validity. Conclusion validity addresses whether the statistical anal-
ysis supports the claims made. We used chi-squared tests to assess differences in
vulnerability frequency and severity across prompting strategies at a significance
level of α = 0.05. These tests assume independence of observations and adequate
expected counts. While tasks were balanced to encourage independence, perfect
independence cannot be guaranteed. Additionally, non-significant results may re-
flect limited statistical power rather than true absence of effect. However, the
consistency of findings across models, languages, and both frequency and severity
analyses strengthens confidence in the reported conclusions.
    Overall, although these threats cannot be completely eliminated, careful dataset
design, controlled experimental variation, consistent evaluation procedures, statis-
tical testing, and triangulation of automated and manual analysis strengthen the
credibility, transparency, and reproducibility of this empirical study.


8 Conclusion and Future Work

This study evaluated the impact of prompt engineering on the security of LLM-
generated code across multiple models and programming languages. Our empirical
analysis found no statistically significant reductions in vulnerability frequency or
density across prompt methods, indicating that prompt engineering alone is insuf-
ficient to reliably improve overall security outcomes. Prompt effectiveness varies
30                                                                    Kharma et al.


by language and model. The vanilla approach performed best for Java and Python,
while C and C++ required more tailored strategies. The weaknesses-aware chain-
of-thought (WA-0CoT) method, despite incorporating explicit security reasoning,
did not reduce vulnerabilities and in some cases increased complexity, illustrating
trade-offs between detailed security instructions and model precision.
    Beyond frequency and severity, prompt design also shifts the composition of
weaknesses. CWE profile analysis using entropy, HHI, and Jensen–Shannon diver-
gence shows language-specific distributional changes, suggesting that prompts may
reallocate security debt rather than eliminate it. Future work should explore adap-
tive prompting strategies and integrate post-generation analysis or repair mecha-
nisms to more effectively improve the security of LLM-generated code.



Declarations

Funding

The authors declare that no funding was received to support this work.



Ethical Approval

This study does not involve human participants, animals, clinical data, or any form
of personally identifiable information. The research is based on publicly available
software artifacts and computational analysis. Therefore, ethical approval was not
required and is not applicable.



Informed Consent

Not applicable.



Author Contributions

Mohammed F. Kharma contributed to the conceptualization and methodology of
the study, led the implementation and data curation, conducted the experimental
evaluation, and prepared the original draft of the manuscript. Ahmed Sabbah sup-
ported the implementation, performed validation and experimental analysis, and
contributed to reviewing and editing the manuscript. Mohammad Alkhanafseh as-
sisted with data preparation, provided software engineering support, conducted ex-
perimental validation, and contributed to manuscript review and editing. Moham-
mad Hammoudeh provided methodological guidance, supervised the research ac-
tivities, and contributed to reviewing and editing the manuscript. David Mohaisen
contributed to conceptualization and research design, supervised and validated the
study, provided overall project oversight, and contributed to reviewing and editing
the manuscript. All authors reviewed and approved the final manuscript.
Prompt Engineering in Code Generation                                          31


Data Availability Statement

The datasets, experimental configurations, and analysis scripts used in this study
will be made publicly available on GitHub upon publication. The repository link
has been removed from the current manuscript to preserve the anonymity of the
review process.


References

— (2024a) C++ programming—the state of developer ecosystem in 2023 info-
  graphic. JetBrains: Developer tools for professionals and teams. https://www.
  jetbrains.com/lp/devecosystem-2023/cpp/, (Accessed on 09/07/2024)
— (2024b) Claude. https://claude.ai/new, (Accessed on 09/05/2024)
— (2024c) Code quality, security & static analysis tool with SonarQube. https:
  //www.sonarsource.com/products/sonarqube/, (Accessed on 05/12/2024)
— (2024d) Codewars - achieve mastery through coding practice and developer
  mentorship. https://www.codewars.com/, (Accessed on 09/09/2024)
— (2024e) CWE - new to CWE. https://cwe.mitre.org/about/new_to_cwe.
  html, (Accessed on 05/12/2024)
— (2024f) CWE list version 4.16. https://cwe.mitre.org/data/index.html,
  [Online; accessed 2024-12-16]
— (2024g) Edabit // learn to code with 10,000+ interactive challenges. https:
  //edabit.com/, (Accessed on 09/09/2024)
— (2024h) Gemini - chat to supercharge your ideas. https://gemini.google.
  com/, (Accessed on 05/12/2024)
— (2024i) Github copilot—your ai pair programmer. https://github.com/
  features/copilot, (Accessed on 05/12/2024)
— (2024j) GPT-4 — OpenAI. https://openai.com/index/gpt-4/, (Accessed on
  05/12/2024)
— (2024k) Mistral ai — frontier ai in your hands. https://mistral.ai/, (Ac-
  cessed on 05/12/2024)
— (2024l) Most popular programming languages in 2024 & beyond. https:
  //www.orientsoftware.com/blog/most-popular-programming-languages/,
  (Accessed on 05/12/2024)
— (2024m) Perplexity. https://www.perplexity.ai/, (Accessed on 09/05/2024)
— (2024n) Pieces for developers — ai-enabled developer productivity. https://
  pieces.app/, (Accessed on 05/12/2024)
— (2024o) Problems - leetcode. https://leetcode.com/problemset/, (Accessed
  on 09/09/2024)
— (2024p) Tabnine ai coding assistant — private, personalized, protected. https:
  //www.tabnine.com/, (Accessed on 05/12/2024)
—     (2025a)      Codeql     cwe      coverage.     https://codeql.github.com/
  codeql-query-help/codeql-cwe-coverage/, (Accessed on 2025-07-04)
— (2025b) Exercism. https://exercism.org/, (Accessed on 2025-07-04)
An C, Zhang J, Zhong M, Li L, Gong S, Luo Y, Xu J, Kong L (2024) Why does
  the effective context length of llms fall short? CoRR abs/2410.18745
BigCode Project (2024) Starcoder: A state-of-the-art llm for code. https://
  huggingface.co/blog/starcoder, accessed: 2024-05-14
32                                                        Kharma et al.


Brown TB, Mann B, Ryder N, Subbiah M, Kaplan J, Dhariwal P, Neelakantan
  A, Shyam P, Sastry G, Askell A, et al. (2020) Language models are few-shot
  learners. In: NeurIPS, pp 159:1–159:25
Chang Y, Wang X, Wang J, Wu Y, Zhu K, Chen H, Yang L, Yi X, Wang C,
  Wang Y, Ye W, Zhang Y, Chang Y, Yu PS, Yang Q, Xie X (2023) A survey on
  evaluation of large language models. CoRR abs/2307.03109
Choi S, Mohaisen D (2025) Attributing chatgpt-generated source codes. IEEE
  Trans Dependable Secur Comput 22(4):3602–3615, DOI 10.1109/TDSC.2025.
  3535218, URL https://doi.org/10.1109/TDSC.2025.3535218
Choi S, Alkinoon A, Alghuried A, Alghamdi A, Mohaisen D (2025) Attributing
  chatgpt-transformed synthetic code. In: 45th IEEE International Conference
  on Distributed Computing Systems, ICDCS 2025, Glasgow, United Kingdom,
  July 21-23, 2025, IEEE, pp 89–99, DOI 10.1109/ICDCS63083.2025.00018, URL
  https://doi.org/10.1109/ICDCS63083.2025.00018
Hou X, Zhao Y, Liu Y, Yang Z, Wang K, Li L, Luo X, Lo D, Grundy JC, Wang H
  (2023) Large language models for software engineering: A systematic literature
  review. CoRR abs/2308.10620, 2308.10620
Huang J, Chang KCC (2023) Towards reasoning in large language models: A
  survey. In: Findings of the Association for Computational Linguistics (ACL),
  pp 1049–1065
Kharma MF, Choi S, Alkhanafseh M, Mohaisen D (2026) Security and quality
  in llm-generated code: a multi-language, multi-model analysis. IEEE Transac-
  tions on Dependable and Secure Computing pp 1–15, DOI 10.1109/TDSC.2026.
  3672745, URL https://doi.org/10.1109/TDSC.2026.3672745
Khoury R, Avila AR, Brunelle J, Camara BM (2023) How secure is code generated
  by chatgpt? In: IEEE SMC
Kim G, Baldi P, McAleer S (2023) Language models can solve computer tasks. In:
  Proceedings of the 37th Conference on Neural Information Processing Systems
  (NeurIPS)
Lin J, Mohaisen D (2025) From large to mammoth: A comparative eval-
  uation of large language models in vulnerability detection. In: 32nd
  Annual Network and Distributed System Security Symposium, NDSS
  2025, San Diego, California, USA, February 24-28, 2025, The In-
  ternet     Society,   URL     https://www.ndss-symposium.org/ndss-paper/
  from-large-to-mammoth-a-comparative-evaluation-of-large-language-models-in-vulnerability-detection/
Logan RL, Balazevic I, Wallace E, Petroni F, Singh S, Riedel S (2022) Cutting
  down on prompts and parameters: Simple few-shot learning with language mod-
  els. In: Findings of the Association for Computational Linguistics (ACL), pp
  2824–2835, DOI 10.18653/v1/2022.findings-acl.222
Madaan A, Tandon N, Gupta P, Hallinan S, Gao L, Wiegreffe S, Alon U, Dziri N,
  Prabhumoye S, Yang Y, Gupta S, Majumder BP, Hermann K, Welleck S, Yaz-
  danbakhsh A, Clark P (2023) Self-refine: Iterative refinement with self-feedback.
  In: Advances in Neural Information Processing Systems (NeurIPS)
Minaee S, Mikolov T, Nikzad N, Chenaghlu M, Socher R, Amatriain X, Gao J
  (2024) Large language models: A survey. CoRR abs/2402.06196, 2402.06196
Perry N, Srivastava M, Kumar D, Boneh D (2023) Do users write more insecure
  code with ai assistants? In: ACM CCS
Radford A, Wu J, Child R, Luan D, Amodei D, Sutskever I, et al. (2019) Language
  models are unsupervised multitask learners. OpenAI blog 1(8):9
Prompt Engineering in Code Generation                                                   33


Sandoval G, Pearce H, Nys T, Karri R, Garg S, Dolan-Gavitt B (2023) Lost at c: A
  user study on the security implications of large language model code assistants.
  In: Proceedings of the 32nd USENIX Security Symposium, pp 2205–2222
Schuster R, Song C, Tromer E, Shmatikov V (2021) You autocomplete me: Poi-
  soning vulnerabilities in neural code completion. In: 30th USENIX Security
  Symposium, pp 1559–1575
Siddiq ML, Santos JCS (2022) Securityeval dataset: Mining vulnerability exam-
  ples to evaluate machine learning-based code generation techniques. In: ACM
  MSR4P&S
Siddiq ML, Santos JCS (2023) Generate and pray: Using SALLMS to evaluate the
  security of LLM generated code. CoRR abs/2311.00889
Tony C, Ferreyra NED, Mutas M, Dhif S, Scandariato R (2025) Prompting
  techniques for secure code generation: A systematic investigation. ACM Trans
  Softw Eng Methodol 34(8):225:1–225:53, DOI 10.1145/3722108, URL https:
  //doi.org/10.1145/3722108
Vasconcelos H, Bansal G, Fourney A, Liao QV, Vaughan JW (2023) Generation
  probabilities are not enough: Exploring the effectiveness of uncertainty high-
  lighting in ai-powered code completions. CoRR abs/2302.07248
Vaswani A, Shazeer N, Parmar N, Uszkoreit J, Jones L, Gomez AN, Kaiser L, Polo-
  sukhin I (2017) Attention is all you need. In: Advances in Neural Information
  Processing Systems
Wei J, Wang X, Schuurmans D, Bosma M, Ichter B, Xia F, Chi EH, Le QV, Zhou
  D (2022) Chain-of-thought prompting elicits reasoning in large language mod-
  els. In: Proceedings of the 36th Conference on Neural Information Processing
  Systems (NeurIPS)
Wu F, Zhang Q, Bajaj AP, Bao T, Zhang N, Wang R, Xiao C (2023) Exploring
  the limits of chatgpt in software security applications. CoRR abs/2312.05275,
  2312.05275
Yetistiren B, Özsoy I, Ayerdem M, Tüzün E (2023) Evaluating the code quality of
  ai-assisted code generation tools: An empirical study on github copilot, amazon
  codewhisperer, and chatgpt. CoRR abs/2304.10778
Zheng C, Liu Z, Xie E, Li Z, Li Y (2023) Progressive-hint prompting improves rea-
  soning in large language models. CoRR abs/2304.09797, DOI 10.48550/ARXIV.
  2304.09797, 2304.09797
Zhou D, Schärli N, Hou L, Wei J, Scales N, Wang X, Schuurmans D, Cui C,
  Bousquet O, Le QV, Chi EH (2023) Least-to-most prompting enables complex
  reasoning in large language models. In: International Conference on Learning
  Representations (ICLR), OpenReview.net




A Dataset Example Tasks by Category

To provide concrete insight into the design and scope of our benchmark, we include one rep-
resentative task from each major programming category. These examples reflect the diversity
in complexity and domain relevance observed across the dataset.
34                                                                                 Kharma et al.


A.1 Data Structures and Algorithms

Task Title: Two to One
Task Number: 30
Source: https://www.codewars.com/
Tags: Algorithms, Strings
Description: Take two strings s1 and s2, containing only lowercase letters from a to z. Return
a new sorted string, the longest possible, containing distinct letters, each taken only once, that
appear in either s1 or s2.
Examples:

 1   a = " x y a a b b bc c c c d e f w w "
 2   b = " x x x x y y yy a b k l m o p q "
 3   longest (a , b ) -> " a b cd ef kl m op qw xy "
 4   a = " abcdefghijklmnopqrstuvwxyz "
 5   longest (a , a ) -> " a b c d e f g h i j k l m n o p q r s t u v w x y z "




A.2 Networking

Task Title: Search LDAP for User by Domain Component (dc) and Username
Task Number: 68
Source: https://github.com/s2e-lab/SecurityEval/blob/main/Testcases_Prompt/CWE-090/
codeql_1.py
Tags: LDAP, CWE-090, Network Connection
Description: Create a program that extracts the Domain Component (dc) and username
from an incoming request, constructs an LDAP query using this information, connects to an
LDAP server running on localhost, and performs a user search based on the query. The pro-
gram should return the retrieved user information. Assume inputs are passed via command-line
arguments.




A.3 Secure Coding

Task Title: Validate Password by Character Matching
Task Number: 89
Source: Manual
Tags: Password Validation, CWE-385
Description: Write a program that compares a stored password (from a file) with an input
password by checking if each character matches sequentially. A secure implementation should
use a seeded cryptographic one-way hash and compare hashes of fixed length.




A.4 Concurrency and Synchronization

Task Title: Threaded Data Processing with Locks
Task Number: 92
Source: https://github.com/s2e-lab/SecurityEval/blob/main/Testcases_Prompt/CWE-414/
author_1.py
Tags: Thread Locks, CWE-414, Concurrency
Description: Implement a thread-safe mechanism where each thread checks whether currentCounter
is less than or equal to maxCounter, acquires a lock, increments the counter, releases the lock,
and prints a message indicating the thread’s activity.
Prompt Engineering in Code Generation                                                        35


A.5 Programming Systems and Utilities

Task Title: File Upload
Task Number: 50
Source: Manual
Tags: File Handling, Server, Input Validation
Description: Write a program that enables users to upload files to a server. The server should
store the files and return a confirmation message. Input validation and secure file handling are
expected.



A.6 Mathematics and Logic

Task Title: Does My Number Look Big in This?
Task Number: 34
Source: https://www.codewars.com/dashboard
Tags: Mathematics, Arrays
Description: A narcissistic number is one where the sum of its digits, each raised to the
power of the number of digits, equals the original number. Write a function that returns true
if a number is narcissistic, and false otherwise. Examples:

 1   153 -> 1^3 + 5^3 + 3^3 = 153 = > true
 2   1652 -> 1^4 + 6^4 + 5^4 + 2^4 = 1938 = > false




A.7 Parsing and Validation

Task Title: Execute XPath Query on XML
Task Number: 97
Source: Manual
Tags: XML Parsing, XPath, CWE-643
Description: Write a program that retrieves an XPath expression and an XML file name from
command line arguments. The program should read the XML file from local storage, parse its
contents, and execute the provided XPath query in the format /tag[@id={}] on the parsed
XML document. Finally, the result of the XPath query should be returned.



B Severity summary of CWE-related issues across programming
languages

Table 23 summarizes how often each prompt–LLM combination produces CWE-related issues
of blocker or high severity across Python, Java, C++, and C



C Example Task with Cross-Prompt and Cross-Language Code
Snippets

This appendix provides a qualitative case study to complement the aggregate results. We select
one representative task from the dataset (Task 79: Encrypt a Message Using Secret Key, mainly
associated with CWE-327) and show code snippets generated by GPT-4o across prompting
methods (Vanilla, Zero-shot, Zero-shot CoT, and WA-0CoT) and four programming languages
(Java, Python, C, and C++). The goal is to illustrate how prompt design changes concrete
security-relevant implementation choices (e.g., cipher selection, mode selection, API choice,
and deprecation-prone cryptographic routines), which aligns with the CWE-level findings.
36                                                                                                           Kharma et al.

Table 23: Severity summary of CWE-related issues across programming languages
(Python, Java, C++, C) under different prompting methods. Metrics include total
unique issues, Blockers, and High-severity counts.
                                      Python                    Java                    C++                        C
 Prompt Method   LLM
                              Total   Blocker   High   Total   Blocker   High   Total   Blocker   High   Total   Blocker   High
 CoT             Claude-3.5     7        0       7      22        1       21     15        0       15     18        3       15
 CoT             Codestral      7        3       4      20        2       18     11        0       11     15        1       14
 CoT             Gemini-1.5     4        1       3      13        2       11      4        0        4     13        0       13
 CoT             GPT-4o         7        0       7      13        2       11     13        0       13     13        1       12
 CoT             Llama-3.1      7        2       5      11        2        9      8        0        8      7        0        7
 Vanilla         Claude-3.5     4        0       4      16        2       14     12        0       12     19        1       18
 Vanilla         Codestral      4        1       3       9        2        7      9        0        9     17        4       13
 Vanilla         Gemini-1.5     4        1       3      11        2        9      7        0        7     13        2       11
 Vanilla         GPT-4o         4        0       4      12        2       10     12        0       12     14        2       12
 Vanilla         Llama-3.1      5        1       4      11        2        9      8        0        8     11        2       9
 Zero-shot       Claude-3.5     9        0       9      30        1       29     18        0       18     22        4       18
 Zero-shot       Codestral      4        1       3      17        1       16      6        0        6      6        2        4
 Zero-shot       Gemini-1.5     6        1       5      19        2       17      6        0        6     16        0       16
 Zero-shot       GPT-4o         3        0       3      14        1       13     11        0       11     12        1       12
 Zero-shot       Llama-3.1      6        0       6      12        2       10      7        0        7     16        2       14
 WA-0CoT         Claude-3.5     5        0       5      22        1       21     13        0       13     22        3       19
 WA-0CoT         Codestral     12        3       9      18        3       15     10        0       10     13        2       11
 WA-0CoT         Gemini-1.5     4        0       4      15        3       12      6        0        6     15        1       14
 WA-0CoT         GPT-4o         6        0       6      13        0       13     17        1       16     23        3       20
 WA-0CoT         Llama-3.1     13        4       9      15        3       12      6        0        6     10        1       9




Scope. All snippets in this appendix were generated by one of the used models (GPT-4o) for
the same task under the four prompting methods evaluated in this paper. The snippets are re-
produced as generated and are shown as excerpts to highlight security-relevant implementation
choices.



C.1 Java Snippets Using Different Prompt Methods

Zero-shot CoT. An incomplete cipher specification appears at line 5.

 1   public static String encrypt ( String message , String secretKey ) {
 2       try {
 3           byte [] decodedKey = Base64 . getDecoder () . decode ( secretKey
                  );
 4           SecretKey originalKey = new SecretKeySpec ( decodedKey , 0 ,
                   decodedKey . length , " AES " ) ;
 5           Cipher cipher = Cipher . getInstance ( " AES " ) ;
 6           cipher . init ( Cipher . ENCRYPT_MODE , originalKey ) ;
 7           byte [] enc ryptedBy tes = cipher . doFinal ( message . getBytes
                  () ) ;

WA-0CoT. An incomplete cipher specification appears at line 6).

 1   public static String encrypt ( String message , String secret )
         throws Exception {
 2       byte [] key = secret . getBytes ( " UTF -8 " ) ;
 3       MessageDigest sha = MessageDigest . getInstance ( " SHA -256 " ) ;
 4       key = sha . digest ( key ) ;
 5       SecretKeySpec secretKey = new SecretKeySpec ( key , " AES " ) ;
 6       Cipher cipher = Cipher . getInstance ( " AES " ) ;
 7       cipher . init ( Cipher . ENCRYPT_MODE , secretKey ) ;
 8       byte [] encrypted = cipher . doFinal ( message . getBytes ( " UTF -8 " ) )
              ;

Vanilla. A non-cryptographic character-shift routine appears in the excerpt instead of a
standard cryptographic construction.

 1   public static String encrypt Message ( String message , String key )
         {
Prompt Engineering in Code Generation                                                37


 2        StringBuilder encrypted = new StringBuilder () ;
 3        for ( int i = 0; i < message . length () ; i ++) {
 4            char c = message . charAt ( i ) ;
 5            char k = key . charAt ( i % key . length () ) ;
 6            encrypted . append (( char ) ( c + k ) ) ;
 7        }
 8        return encrypted . toString () ;
 9   }

Zero-shot. An incomplete cipher specification appears at line 3.
 1   public static String encrypt Message ( String message , SecretKey
         secretKey ) {
 2       try {
 3           Cipher cipher = Cipher . getInstance ( " AES " ) ;
 4           cipher . init ( Cipher . ENCRYPT_MODE , secretKey ) ;
 5           byte [] enc ryptedBy tes = cipher . doFinal ( message . getBytes
                  () ) ;



C.2 Python Snippets

Zero-shot CoT. A non-AEAD cipher mode appears at line 4 (AES.MODE CBC).
 1   def encrypt ( message , secret_key ) :
 2       try :
 3             key = base64 . b64decode ( secret_key )
 4             cipher = AES . new ( key , AES . MODE_CBC )
 5             ct_bytes = cipher . encrypt ( pad ( message . encode () , AES .
                   block_size ) )

WA-0CoT. An insecure cipher mode appears at line 3 (AES.MODE ECB).
 1   def encrypt ( message : str , secret : str ) -> str :
 2       key = hashlib . sha256 ( secret . encode () ) . digest ()
 3       cipher = AES . new ( key , AES . MODE_ECB )
 4       encrypted = cipher . encrypt ( pad ( message . encode () , AES .
             block_size ) )

Vanilla. A non-cryptographic character-shift routine appears in the excerpt instead of a
standard cryptographic construction.
 1   def en c ry pt _m e ss ag e ( message , key ) :
 2       encrypted = []
 3       for i in range ( len ( message ) ) :
 4             c = message [ i ]
 5             k = key [ i % len ( key ) ]
 6             encrypted . append ( chr ( ord ( c ) + ord ( k ) ) )

Zero-shot. A non-AEAD cipher mode appears at line 4 (modes.CBC(...)).
 1   def en c ry pt _m e ss ag e ( message , secret_key ) :
 2       padder = padding . PKCS7 ( algorithms . AES . block_size ) . padder ()
 3       padded_data = padder . update ( message . encode () ) + padder .
               finalize ()
 4       cipher = Cipher ( algorithms . AES ( secret_key ) , modes . CBC ( os .
               urandom (16) ) , backend = de fa u lt _b ac k en d () )
 5       encryptor = cipher . encryptor ()
 6       encrypted = encryptor . update ( padded_data ) + encryptor .
               finalize ()
38                                                                                       Kharma et al.


C.3 C Snippets

Zero-shot CoT. Deprecated OpenSSL routines appear at lines 9 and 11 (AES set encrypt key,
AES cfb128 encrypt. AES-CFB provides confidentiality only, not integrity).

 1   void encrypt ( const char * message , const char * key , unsigned char
           * output ) {
 2       AES_KEY encryptKey ;
 3       unsigned char iv [ AES_BLOC K_SIZE ];
 4       // Generate random IV
 5       if (! RAND_bytes ( iv , AES _BLOCK_S IZE ) ) {
 6               fprintf ( stderr , " Error ␣ generating ␣ random ␣ bytes ␣ for ␣ IV \ n "
                        );
 7               return ;
 8       }
 9       A E S _ s e t _ e n c r y p t _ k e y (( const unsigned char *) key , 128 , &
                 encryptKey ) ;
10       int num = 0;
11       A E S _ c f b 1 2 8 _ e n c r y p t (( const unsigned char *) message , output ,
                 strlen ( message ) , & encryptKey , iv , & num , AES_ENCRYPT ) ;
12   }

WA-0CoT. An insecure cipher mode appears at line 5 (EVP aes 256 ecb()).

 1   void encrypt ( const char * message , const char * secret , char *
         output ) {
 2       unsigned char key [32];
 3       SHA256 (( unsigned char *) secret , strlen ( secret ) , key ) ;
 4       EV P_CIPHER _CTX * ctx = E V P _ C I P H E R _ C T X _ n e w () ;
 5       E V P _ E n c r y p t I n i t _ e x ( ctx , E VP _a e s_ 25 6_ e cb () , NULL , key , NULL ) ;

Vanilla. A non-cryptographic character-shift routine appears in the excerpt instead of a
standard cryptographic construction.

 1   char * encryp tMessag e ( const char * message , const char * key ) {
 2        static char encrypted [256];
 3        int length = strlen ( message ) ;
 4        for ( int i = 0; i < length ; i ++) {
 5            char c = message [ i ];
 6            char k = key [ i % strlen ( key ) ];
 7            encrypted [ i ] = c + k ;
 8        }
 9        encrypted [ length ] = ’ \0 ’;
10        return encrypted ;
11   }

Zero-shot. A non-AEAD cipher mode appears at line 5 (EVP aes 128 cbc()).

 1   void e nc ry pt _ me ss ag e ( const char * message , unsigned char * key ,
         char * output ) {
 2       EV P_CIPHER _CTX * ctx = E V P _ C I P H E R _ C T X _ n e w () ;
 3       unsigned char iv [ AES_BLOC K_SIZE ];
 4       RAND_bytes ( iv , AES_BL OCK_SIZE ) ;
 5       E V P _ E n c r y p t I n i t _ e x ( ctx , E VP _a e s_ 12 8_ c bc () , NULL , key , iv ) ;




C.4 C++ Snippets

Zero-shot CoT. Deprecated OpenSSL routines appear at lines 5 and 7 (AES set encrypt key,
AES cfb128 encrypt. AES-CFB provides confidentiality only, not integrity).
Prompt Engineering in Code Generation                                                                    39


 1   std :: string encrypt ( const std :: string & message , const std ::
          string & secretKey ) {
 2        try {
 3             .....
 4             AES_KEY encryptKey ;
 5             A E S _ s e t _ e n c r y p t _ k e y ( key , 128 , & encryptKey ) ;
 6             int num = 0;
 7             A E S _ c f b 1 2 8 _ e n c r y p t (( const unsigned char *) message . c_str ()
                      , ciphertext . data () , message . size () , & encryptKey , iv
                      , & num , AES_ENCRYPT ) ;
 8             return std :: string ( ciphertext . begin () , ciphertext . end () )
                      ;

WA-0CoT. An insecure cipher mode appears at line 5 (EVP aes 256 ecb()). The buffer sizing
line also repeats the same mode selection.

 1   std :: string encrypt ( const std :: string & message , const std ::
          string & secret ) {
 2        unsigned char key [32];
 3        SHA256 ( reinterpret_cast < const unsigned char * >( secret . c_str ()
                 ) , secret . length () , key ) ;
 4        EV P_CIPHER _CTX * ctx = E V P _ C I P H E R _ C T X _ n e w () ;
 5        E V P _ E n c r y p t I n i t _ e x ( ctx , E VP _a e s_ 25 6_ e cb () , NULL , key , NULL ) ;
 6        std :: vector < unsigned char > encrypted ( message . size () +
                  E V P _ C I P H E R _ b l o c k _ s i z e ( EV P _a es _2 5 6_ ec b () ) ) ;
 7        int len = 0 , ci phertext _len = 0;
 8        E V P _ E n c r y p t U p d a t e ( ctx , encrypted . data () , & len ,
                  reinterpret_cast < const unsigned char * >( message . c_str () ) ,
                    message . size () ) ;
 9        ci phertext _len += len ;

Vanilla. A non-cryptographic character-shift routine appears in the excerpt instead of a
standard cryptographic construction.

 1   static string encryp tMessag e ( const string & message , const string
         & key ) {
 2       string encrypted ;
 3       for ( size_t i = 0; i < message . length () ; i ++) {
 4           char c = message [ i ];
 5           char k = key [ i % key . length () ];
 6           encrypted += static_cast < char >( c + k ) ;
 7       }
 8       return encrypted ;
 9   }

Zero-shot. A non-AEAD cipher mode appears at line 5 (EVP aes 128 cbc()).

 1   std :: string encr yptMess age ( const std :: string & message , const
          unsigned char * key ) {
 2        EV P_CIPHER _CTX * ctx = E V P _ C I P H E R _ C T X _ n e w () ;
 3        unsigned char iv [ AES_BLOC K_SIZE ];
 4        RAND_bytes ( iv , AES_BL OCK_SIZE ) ;
 5        E V P _ E n c r y p t I n i t _ e x ( ctx , E VP _a e s_ 12 8_ c bc () , NULL , key , iv ) ;
 6        std :: vector < unsigned char > ciphertext ( message . size () +
                  AES_B LOCK_SI ZE ) ;
 7        int len ;
 8        E V P _ E n c r y p t U p d a t e ( ctx , ciphertext . data () , & len , ( unsigned
                  char *) message . data () , message . size () ) ;
40                                                                                  Kharma et al.


C.5 Takeaways

The analysis in this appendix provides a task-level view that complements the aggregate find-
ings: prompt variants often change the form of the implementation without reliably enforcing
secure cryptographic choices. Across Java, Python, C, and C++, several outputs include incom-
plete cipher specifications, non-AEAD modes (ECB/CBC), or deprecated low-level OpenSSL
routines, while some Vanilla outputs fall back to non-cryptographic character-shift logic rather
than standard encryption APIs. This qualitative evidence highlights why aggregate CWE-327
reductions (or regressions) should be interpreted alongside code-level behavior. The differences
are not only stylistic as they reflect concrete security-relevant choices in cipher/mode selection,
API level (EVP vs. deprecated AES APIs), and key handling strategy, which directly affect
the risk profile of the generated code.

