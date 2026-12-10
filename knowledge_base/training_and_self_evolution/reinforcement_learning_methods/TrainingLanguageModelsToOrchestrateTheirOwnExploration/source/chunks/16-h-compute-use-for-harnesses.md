# **H. Compute Use for Harnesses**

### **H. Compute Use for Harnesses**


In this section, we record the mean number of tokens generated per trajectory for our various harness
experiments. Results for base models (no training) are recorded in Table 9, while the compute-matched
scaling curves for our **`LOrE`** -MidT and **`LOrE`** -RL models are shown in Figure 7. RSA consumes significantly
more compute than other untrained harnesses, due to its parallel-sampling nature.


48

Training Language Models to Orchestrate Their Own Exploration


Table 9: _**Median (mean) realized generated tokens per ArxivMath trajectory for the base-model comparisons in Table 1**_ . RC,
RSA and **`LOrE`** all use up to eight exploration turns. For RSA, we use ( _𝑁, 𝐾, 𝑇_ ) = (4 _,_ 2 _,_ 8). Token counts include RC reasoning
and summary completions, and RSA population and final-aggregation completions. Untrained **`LOrE`** consumes less test-time
compute than RC and RSA primarily due to premature termination of trajectories.


**Model** **CoT** **RC** **RSA** **`LOrE`** **(no training)**


Qwen3.5-9B 66,109 (68,142) 306,992 (304,561) 1,115,932 (1,077,623) 146,007 (177,461)
Qwen3.5-122B-A10B 53,280 (57,679) 223,437 (207,552) 715,289 (728,738) 116,342 (133,350)
DeepSeek-V4-Flash 29,101 (31,960) 127,439 (131,418) 628,908 (665,130) 213,702 (312,771)
Inkling-2-Small 58,800 (120,300) 387,780 (451,065) 1,377,396 (1,512,080) 541,769 (886,123)





### **I. Prompts**


**I.1.** **`LOrE`** **Prompts**



![](../images/source-p49-1.png)

49

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p50-1.png)



![](../images/source-p50-2.png)





50

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p51-1.png)



**I.2.** **Baseline Prompts**



![](../images/source-p51-2.png)





51

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p52-1.png)



![](../images/source-p52-2.png)



**I.3.** **Judge Prompts**



![](../images/source-p52-3.png)





52

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p53-1.png)



![](../images/source-p53-2.png)

53

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p54-1.png)



54

Training Language Models to Orchestrate Their Own Exploration





### **J. Example TCSBench Problems**


**J.1.** **Example 1**


Example TCSBench proof writing problem, extracted from the STOC 2026 paper _Language Generation_
_and Identification From Partial Enumeration:_ _Tight Density Bounds and Topological Characterizations_ [19].



![](../images/source-p55-1.png)





























![](../images/source-p55-2.png)

55

Training Language Models to Orchestrate Their Own Exploration


dichotomy between infinitely many such eliminations and eventual persistence of only full candidates.


**Zero-credit items (common mistakes)**:


1. Apply a standard identification-in-the-limit theorem to recover the index of _𝐾_, then output _𝐾_ .


Why wrong: Only an arbitrary subset _𝐶_ _⊆_ _𝐾_ is enumerated, so the data need not identify _𝐾_
among candidates that also contain _𝐶_ . No such identification theorem is given or generally applicable.


2. Output the intersection of all languages currently consistent with _𝑆𝑡_ .


Why wrong: This may be a countably infinite intersection and therefore is not a semi-index hypothesis represented by finitely many indices. It may also omit unobserved elements of _𝐶_ at every time.


3. Every language consistent with _𝑆𝑡_ contains _𝐶_ .


Why wrong: Consistency means only _𝑆𝑡_ _⊆_ _𝐿𝑖_ . A candidate may omit elements of _𝐶_ that have not
yet appeared; exploiting their later appearance is a crucial part of the proof.


4. Always increase the number of consistent candidates being intersected and never reset after
eliminations.


Why wrong: Eliminations shift the ordered candidate list. Without a rollback mechanism, the selected intersection can remain tied to non-full candidates or become finite, and neither eventual validity nor
recurrent fullness follows.


**J.2.** **Example 2**


Example TCSBench proof strategy problem, extracted from the FOCS 2026 paper _A Polynomial Coreset_
_for Furthest Neighbor in Planar Metrics_ [20].



![](../images/source-p56-1.png)



















56

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p57-1.png)



![](../images/source-p57-2.png)

57

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p58-1.png)






### **K. LOrE Examples**



![](../images/source-p58-2.png)





![](../images/source-p58-3.png)

58

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p59-1.png)



![](../images/source-p59-2.png)





59

Training Language Models to Orchestrate Their Own Exploration



![](../images/source-p60-1.png)



60

Training Language Models to Orchestrate Their Own Exploration


Table 10: _**Judge**_ _**calibration**_ _**on**_ _**the**_ _**same**_ _**180**_ _**IMO**_ _**ProofBench**_ _**answers.**_ Mean scores are normalized to [0 _,_ 1]. The final
column reports the Pearson correlation with GPT-5.6-Sol at high reasoning effort.


**Grader** **Mean score** **Correlation with Sol-high**


GPT-5.6-Sol (high) 0.457 1.000
GPT-5.6-Luna (xhigh) 0.468 0.938
GPT-5.6-Luna (high) 0.472 **0.963**
Gemini 3.1 Pro (high) 0.480 0.954
GPT-5.6-Luna (medium) 0.490 0.929


Table 11: _**TCSBench scores under different judges.**_ Mean normalized rubric scores (%) for Qwen3.5-9B (Base), **`LOrE`** -MidT-9B
and **`LOrE`** -RL-9B, all evaluated with the **`LOrE`** harness. **`LOrE`** -RL-9B was trained with GPT-5.6-Luna (high) as the reward judge.
Model rankings and the gains from each training stage are consistent across all three judges.


**Model** **Luna** **Sol** **Gemini**


Qwen3.5-9B 13.55 12.06 7.70
**`LOrE`** -MidT-9B 26.71 23.68 19.96
**`LOrE`** -RL-9B 32.86 29.23 26.55





### **L. Judge Calibration**


We make extensive use of LLM judges throughout this work, in order to grade proof-style answers against

answer rubrics. We also train against judges during RL. To ensure that our findings are not the result of
reward hacking, we perform inter-judge calibration in order to understand whether LLM judges tend to
agree or disagree with each other on our tasks.


In Table 10, we calibrate judges against GPT-5.6-Sol ( `high` effort) for IMO ProofBench problems, and
find that all surveyed judges are in strong agreement with each other.


Next, we test whether the improvements from RL depend on the judge used during training. **`LOrE`** -RL-9B
was trained with GPT-5.6-Luna (high) as the reward judge, which is also our primary TCSBench evaluator.
If RL had learned to exploit idiosyncrasies of this judge, we would expect its gains to shrink substantially
under other judges. We therefore re-grade the TCSBench outputs of Qwen3.5-9B, **`LOrE`** -MidT-9B and
**`LOrE`** -RL-9B, all evaluated with the **`LOrE`** harness, using two additional judges: GPT-5.6-Sol (high), a
stronger model from the same family, and Gemini-3.8-Flash (high), a judge from a different model family.
All judges receive the same rubrics and grading prompt (Appendix I).


Table 11 shows the results. Luna is the most lenient of the three judges for every model, and Gemini the
strictest. However, the ordering of models is identical under all judges, and the gains from each training
stage are preserved: RL improves over midtraining by 6.2 points under Luna, 5.6 points under Sol and
6.6 points under Gemini. The gap between Luna and Gemini is similar for all three models (5.9, 6.8 and
6.3 points for the base, midtrained and RL models respectively), so Luna does not favour the RL-trained
model relative to the others. Luna’s margin over Sol grows slightly across training stages (1.5, 3.0 and
3.6 points), but most of this increase arises from midtraining, which does not use Luna as a reward,
rather than from RL. We therefore find no evidence that the gains from RL are driven by exploitation of
the training judge.


61
