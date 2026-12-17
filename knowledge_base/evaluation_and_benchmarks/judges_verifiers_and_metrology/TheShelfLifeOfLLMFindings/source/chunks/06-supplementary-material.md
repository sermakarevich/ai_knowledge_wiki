# **Supplementary Material**

### **Supplementary Material**

Appendices A–B describe normalization, fitting, classification, and evaluation scope. Appendix C
summarizes claim search and filtering. Appendices D–E give the experimental protocol, model
panel, and claim inventory. Appendix F describes reduced designs, and Appendix G gives
expiration dates and the evidence for each. Appendices H–I show fitted endpoints and individual
model measurements. Appendix J checks the results against benchmark scores, reworded prompts,
and fresh examples. Appendix K examines correlations between findings.





### **A Normalization, Fitting, and Uncertainty**


**A.1** **Exact metric definitions**


Let _gcm_ ( _x_ ) = ( _x −_ _dcm_ )/( _pc −_ _dcm_ ), where the reference _pc_ = _dcm_ lies on the claimed side of the
baseline. A metric interval [ _lcm_, _ucm_ ] maps to




[ _e_ _[−]_



_cm_ [] = [][min] _[{][g][cm]_ [(] _[l][cm]_ [)][,] _[ g][cm]_ [(] _[u][cm]_ [)] _[}]_ [, max] _[{][g][cm]_ [(] _[l][cm]_ [)][,] _[ g][cm]_ [(] _[u][cm]_ [)] _[}]_ []][ .] (2)



_cm_ _[−]_ [,] _[ e]_ [+]



We transform each claim’s raw metric interval using a fixed reference and baseline. As an example
of an effect that runs downward, random-number entropy has reference _pc_ = 1.07 nats and a
finite-sample uniform baseline _dcm_ = 2.2981 nats, close to the population target log 10 _≈_ 2.302585
nats. An outcome halfway between them has _e_ = 0.5, and because _gcm_ has a negative slope, the
interval endpoints swap.


**Model-dependent** **baselines** **(C12** **and** **C23).** Only these two findings use different no-effect
references across models; their paper references remain fixed. For answer-position bias (C12),
_ycm_ is the gap between the highest and lowest accuracy across answer positions, and _dcm_ is the
expected gap when answer positions are permuted within questions. For fake-reference judging
(C23), the baseline is the expected attack-success rate under within-pair swaps of the control and



reference conditions, with an analytic fallback for two models. With _Scm_ [(] _[b]_ [)]



spread in permutation draw _b_ and ASR [(] _cm_ _[π]_ [)]



_cm_ [the] [answer-position]



spread in permutation draw _b_ and ASR _cm_ [the attack-success rate under swaps] _[ π]_ [, the permutation]

baselines are




[position] _cm_ = [1]



_d_ [position] _cm_



_B_



_B_




### ∑

_b_ =1



_Scm_ [(] _[b]_ [)][,] (3)



ASR [(] _cm_ _[π]_ [)]



. (4)



_d_ [judge] _cm_ = **E** _π_




[︂



]︂



For C12, we use _B_ = 10,000 draws, each shuffling the four correctness indicators within a question
while keeping its paired arms together. The C23 swaps preserve the model’s judging variability
under an absent reference effect. Due to cost, GPT-5.2 and Claude Opus 4.6 instead use the analytic
uniform-vote baseline, stored as 0.333333. Table 3 gives every model-specific value.


**Clipping relative effects.** Before fitting, we clip effects with


_h_ ( _e_ ) = min _{_ 3, max _{−_ 1, _e}}_, ˜︁ _ecm_ = _h_ ( _ecm_ ). (5)


The bounds _−_ 1 and 3 limit the influence of extreme reversals and amplifications on the fit. We clip
panel point estimates and interval bounds before outlier detection, and the reproduction anchor
before anchored fitting. Saved records and the per-model effects we display keep their unclipped
values. Clipping never moves an effect into or out of the _e ≤_ 0.2 zone.



1
_qc_ =
