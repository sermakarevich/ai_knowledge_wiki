# embeddings _S_ [+] _, S_ _[−]_

embeddings _S_ [+] _, S_ _[−]_ ; group size _G_ ; noise scale _σ_ ; stabilizer _δ_ _>_ 0
1: Sample _{oi}_ _[G]_ _i_ =1 [from] _[π]_ [old][(] _[· |][ x]_ [)]
2: Compute and detach rewards _{Ri}_ _[G]_ _i_ =1 [using] [the] [retrieval] [reward] [in] [Sec.] [B.4]
3: _µR_ _←_ mean _i Ri_ ; _sR_ _←_ std _i Ri_
4: _Ai_ _←_ sg(( _Ri −_ _µR_ ) _/_ max( _sR, δ_ )) for all _i_

5: _d_ [¯][+] _←_ sg(mean( _S_ [+] ))
6: **for** _i_ = 1 **to** _G_ **do**
7: Initialize _wi,t_ _←_ 1 at every generated position
8: **if** _σ_ _>_ 0 and _Ni_ _>_ 0 **then**
9: Replay ( _x, oi_ ) with gradients enabled to obtain _zi_ and _{ei,t}_
10: Sample _ϵi_ _∼N_ (0 _, σ_ [2] _I/d_ )

11: _z_ ˜︁ _i_ _←_ norm( _zi_ + _ϵi_ )
12: ∆ _i_ _←_ sg(︁ _zi_ _[⊤][d]_ [¯][+][)︁] _−_

_i_ _[⊤][d]_ [¯][+]

_−_ _z_ ˜︁ _i_ _[⊤]_

(︁

_z_ _[⊤]_

_i_ _[⊤][d]_ [¯][+][)︁]

13: **for** _t ∈Vi_ **do**
14: _ci,t_ _←_ _⟨∇ei,t_ ∆ _i, ei,t⟩_
15: **end** **for**
16: **if** scores _{ci,t_ : _t ∈Vi}_ are finite and nonconstant **then**

17: _c_ ¯ _i_ _←_ _Ni_ _[−]_ [1]

17: _c_ ¯ _i_ _←_ _Ni_ ∑︁ _t∈Vi_ _[c][i,t]_

18: _wi,t_ _←_ _ci,t/c_ ¯ _i_ for _t ∈Vi_
19: **end** **if**
20: **end** **if**
21: Detach all _wi,t_ before policy optimization

_i_

∑︁

22: **end** **for**
23: Compute current-to-old policy ratios and reference-policy KL on valid generated positions
24: Minimize the weighted clipped GRPO loss in Eq. (9) of the main paper, with _Ai_ and _wi,t_ fixed

or a token-deletion effect; the sequence advantage supplies the update sign. Attribution weights are detached,
so policy optimization does not differentiate through the attribution computation. At _σ_ = 0, we explicitly
use unit weights to recover Uniform-Credit GRPO. The same procedure is applied in both query and target
directions, holding the opposite-side representations fixed for each direction and averaging the two policy
losses.

##### **C Experimental Results**

**C.1** **Per-Task Results on MMEB-V2**

We use Hit@1 for image and video tasks and NDCG@5 for visual-document tasks. Table 6 reports all 78 tasks

in one table, grouped into 36 image, 18 video, and 24 visual-document tasks.

**18**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

**Table 6** Per-dataset scores on MMEB-V2 (78 tasks). Image and video tasks use Hit@1, and visual-document tasks use
NDCG@5.

ColPali GME VLM2Vec VLM2Vec-V2 UME-R1 UME-R1 Embed-RL Causal-R1 [S] Causal-R1 [S]
Dataset v1.3 7B 7B 2B 2B 7B 4B 2B 7B
_Image_ _(36_ _tasks)_
ImageNet-1K 42.4 64.6 80.1 80.8 75.3 80.4 79.5 79.5 81.7
N24News 25.5 50.5 79.7 72.9 83.2 82.3 48.3 85.8 84.6
HatefulMemes 50.6 53.6 69.7 56.3 75.2 79.0 66.2 77.5 81.5
VOC2007 69.8 80.3 80.7 85.0 80.0 90.8 79.5 84.5 91.9
SUN397 56.1 69.5 77.4 71.0 79.4 80.3 79.2 83.1 83.3
Place365 27.5 39.1 37.4 35.9 42.6 46.8 43.1 45.6 47.3
ImageNet-A 14.9 41.2 58.1 47.4 50.4 53.9 58.1 52.5 56.1
ImageNet-R 64.6 83.9 73.9 89.3 88.7 90.1 88.2 93.4 91.5
ObjectNet 45.6 69.0 40.1 65.2 52.0 42.3 75.4 56.0 43.1
Country211 6.0 24.8 29.8 30.2 23.4 25.0 19.4 26.1 27.6
OK-VQA 9.4 33.2 56.8 51.5 62.4 71.7 67.3 65.4 74.6
A-OKVQA 6.6 21.0 47.3 43.6 51.1 58.7 59.3 54.9 59.4
DocVQA 11.3 41.4 89.7 90.1 92.2 93.8 94.3 96.5 95.3
InfographicsVQA 5.0 20.3 60.0 58.8 67.7 79.2 77.5 70.2 81.3
ChartQA 5.7 17.8 56.9 47.4 64.9 75.1 80.9 67.6 76.3
Visual7W 6.1 22.2 52.7 52.9 54.1 55.2 55.3 58.2 57.6
ScienceQA 16.3 28.0 38.5 38.2 42.7 53.7 61.6 47.2 56.3
VizWiz 27.6 39.0 39.9 43.3 46.8 51.6 56.2 48.9 52.6
GQA 8.3 76.9 55.1 64.9 67.3 69.3 68.5 70.5 69.8
TextVQA 18.8 46.8 71.6 72.2 78.6 83.5 84.3 82.2 86.6
VisDial 41.2 60.8 81.9 82.7 76.6 80.7 84.9 80.5 82.7
CIRR 8.2 54.9 51.1 57.5 53.7 55.3 61.2 56.6 56.9
VisualNews_t2i 50.1 79.7 80.5 74.5 71.7 76.8 73.7 74.1 79.5
VisualNews_i2t 47.6 83.6 81.2 78.2 74.2 82.0 73.9 78.6 82.7
MSCOCO_t2i 59.2 71.2 77.2 75.3 75.1 78.3 78.9 78.6 79.3
MSCOCO_i2t 49.9 57.7 73.9 71.4 68.9 71.4 76.3 72.2 73.8
NIGHTS 65.5 67.6 67.6 68.6 67.2 68.1 66.4 69.8 70.3
WebQA 53.8 91.4 88.3 90.6 90.0 90.9 90.5 94.2 92.1
FashionIQ 5.9 37.8 17.1 19.5 17.1 23.4 31.9 21.1 23.9
Wiki-SS-NQ 80.5 78.2 62.3 66.9 62.0 72.5 69.6 64.7 75.4
OVEN 50.0 75.1 66.5 64.3 66.9 71.4 60.7 69.1 73.2
EDIS 64.7 96.0 85.7 84.1 88.0 92.0 87.4 92.6 93.6
MSCOCO (GD) 36.7 31.4 75.7 67.1 69.5 72.7 93.6 73.3 75.3
RefCOCO 64.5 60.9 87.6 87.1 83.3 91.4 95.9 86.3 92.2
RefCOCO-Matching 3.9 78.4 84.6 85.8 84.4 91.1 88.0 88.8 92.4
Visual7W-Pointing 56.1 66.5 81.0 69.2 71.5 84.2 87.9 73.9 86.3
_Video_ _(18_ _tasks)_
K700 23.4 39.7 35.5 38.0 35.8 42.8 56.8 36.4 44.8
SmthSmthV2 25.1 30.6 32.1 42.8 44.1 50.4 59.5 46.5 51.2
HMDB51 24.8 47.9 42.2 40.9 54.4 58.3 60.1 56.3 58.6
UCF101 49.4 54.7 61.8 60.0 67.2 70.0 78.5 68.3 72.5
Breakfast 10.9 14.3 23.8 14.8 20.1 21.5 33.0 22.9 23.2
MVBench 33.7 46.6 28.5 33.7 49.9 58.2 55.9 50.1 59.3
Video-MME 30.6 39.2 27.8 30.7 41.7 47.3 50.5 42.6 49.5
NExTQA 35.2 53.6 20.3 20.9 59.9 69.6 58.2 62.0 70.2
EgoSchema 38.4 46.8 21.8 34.0 45.4 52.4 52.8 47.1 52.5
ActivityNetQA 51.3 65.6 51.4 52.3 57.8 76.0 74.4 59.1 78.7
DiDeMo 22.8 26.4 29.3 30.4 32.4 40.0 46.8 32.8 41.9
MSR-VTT 17.6 31.8 34.5 28.3 34.3 38.9 46.2 36.8 39.8
MSVD 45.4 49.7 46.7 48.1 55.4 60.8 65.8 57.3 61.8
VATEX 16.7 24.9 25.5 26.5 29.9 32.6 43.4 30.8 34.4
YouCook2 5.3 9.1 9.0 10.6 12.7 18.5 23.3 13.4 20.8
QVHighlight 19.9 59.5 57.7 49.4 57.5 54.9 73.6 59.7 55.4
Charades-STA 29.0 14.0 19.8 20.2 20.4 21.9 25.0 22.2 23.0
MomentSeeker 27.6 37.4 39.3 40.8 41.2 41.1 49.9 42.3 42.6
_VisDoc_ _(24_ _tasks)_
ViDoRe_arxivqa 81.7 86.9 60.2 80.6 73.9 73.6 88.7 83.3 80.7
ViDoRe_docvqa 56.6 57.5 34.7 44.9 37.9 41.1 47.5 45.8 50.2
ViDoRe_infovqa 84.9 91.6 70.4 83.7 76.2 80.8 86.9 83.7 89.3
ViDoRe_tabfquad 86.9 94.6 78.2 89.2 86.1 90.2 94.7 96.0 97.9
ViDoRe_tatdqa 70.9 74.1 27.6 43.8 40.6 46.7 54.8 49.7 55.9
ViDoRe_shiftproject 75.1 96.8 38.6 60.8 66.8 65.0 69.0 75.0 72.0
ViDoRe_artificial_intelligence 95.7 99.6 67.7 88.5 85.9 89.5 91.6 94.3 97.0
ViDoRe_energy 94.7 95.3 60.4 86.5 83.3 85.7 88.1 92.3 94.4
ViDoRe_government_reports 93.6 98.8 61.8 85.0 82.6 89.8 90.7 92.1 98.7
ViDoRe_healthcare_industry 95.9 99.3 69.9 92.2 90.8 94.3 90.4 98.5 99.2
ViDoRe_esg_reports_human_labeled_v2 51.3 63.4 6.8 45.6 50.2 50.4 59.8 57.7 58.7
ViDoRe_biomedical_lectures_v2_multilingual 54.7 49.5 5.1 44.3 46.2 50.7 50.1 55.9 58.6
ViDoRe_economics_reports_v2_multilingual 49.0 54.2 13.9 43.0 45.7 57.8 53.9 54.5 64.5
ViDoRe_esg_reports_v2_multilingual 52.9 55.4 11.9 46.6 42.7 43.2 49.7 51.1 52.5
VisRAG_ArxivQA 80.9 87.4 52.6 76.9 74.3 80.5 86.9 81.6 89.2
VisRAG_ChartQA 72.3 86.1 57.7 83.7 86.0 85.0 88.5 95.9 92.3
VisRAG_MP-DocVQA 82.0 89.7 60.6 88.1 75.6 83.4 79.3 84.8 91.1
VisRAG_SlideVQA 85.1 92.6 54.7 84.1 87.1 91.5 92.6 95.1 99.8
VisRAG_InfoVQA 83.5 88.6 66.0 82.3 84.4 89.2 89.6 92.6 98.4
VisRAG_PlotQA 79.3 76.5 62.7 75.9 68.0 72.7 72.4 77.0 79.5
ViDoSeek-page 38.1 32.6 16.3 29.1 21.2 21.3 84.4 30.8 28.9
ViDoSeek-doc 87.5 90.3 69.4 79.0 75.9 75.3 82.4 83.5 83.8
MMLongBench-page 27.1 36.9 0.4 15.8 11.9 12.3 51.0 20.4 21.3
MMLongBench-doc 80.4 85.2 28.8 63.0 39.7 41.3 50.7 48.4 48.5

**19**

**Unlocking the Embedding Potential of MLLMs through Causal Reasoning**

**C.2** **Qualitative Analysis**

The supplied cases on pages 21 and 22 illustrate
compression under a frozen SFT scoring backbone (0824-RIME-2B-SFT). They report original and
pruned reasoning in full, together with reasoningtoken counts and positive-target cosine similarities.
The displayed difference is _U_ ( _C_ ) _−_ _U_ ( _C_ ) after actual

[˜︁]
pruning, rather than a step-masking score. Negative
values therefore indicate improved positive alignment.
These cases concern offline data refinement, not the
final GRPO checkpoint.

_Case_ _1:_ _MSCOCO_ _motorcycle_ _grounding._ For sample P_MSCOCO_98_85bad120, removing steps 0 and
2 reduces the reasoning from 79 to 41 tokens, a reduction of 38 tokens (48 _._ 1%). Positive-target cosine
similarity increases from 0.82550 to 0.83163, giving
_U_ ( _C_ ) _−_ _U_ ( _C_ ) = _−_ 0 _._ 00613. The retained steps de
[˜︁]
scribe protective gear and the sky, while the deleted
steps explicitly mention the motorcycle and stunt.
Thus, the result should not be read as evidence that
the edited text is a better standalone explanation of
the target object. Rather, the reasoning-conditioned
embedding still has access to the original query image
and instruction; the additional textual descriptions
are not required to preserve positive alignment for
this particular pair. This example illustrates why
semantic relevance alone does not determine the conditional utility of a reasoning step.

_Case_ _2:_ _NIGHTS_ _interior-image_ _retrieval._ For sample P_NIGHTS_18_dcc7fd1e, removing steps 0 and 3
reduces reasoning from 87 to 47 tokens, a reduction
of 40 tokens (46 _._ 0%). Positive-target cosine similarity
increases from 0.80025 to 0.80405, corresponding to
_U_ ( _C_ ) _−_ _U_ ( _C_ ) = _−_ 0 _._ 00380. The pruned chain retains

[˜︁]
floor reflections, chandelier appearance, wall colors,
and trim, while removing the broad room description
and the conjecture about possible event use. A broad
aesthetic summary also remains, showing that the
retained text is not determined by a fixed rule that
removes every generic statement. The observed gain
is specific to the encoded pair and edited context.

_Scope_ _and_ _visual_ _provenance._ Both displayed edits
are direct deletions: the retained steps are reproduced
verbatim, so these examples do not independently
validate local rewriting. Both shorten the reasoning
and improve the recorded utility, satisfying the length
and positive-alignment conditions. Neither case reports candidate rankings, negative-target similarities,
or individual masking scores; consequently, the examples do not establish improved retrieval rank or
validate the step-ordering mechanism on their own.
As disclosed in the supplied PDFs, the visual panels are AI-assisted watermark-cleaned illustrations,
whereas the reported metrics were computed on the
original inputs. We preserve that distinction when
reproducing the case pages.

_Token-level_ _credit_ _allocation._ Page 23 reproduces
three supplied qualitative examples. In the memorandum case, the explicit date strings, including
10/10/2010 and October, receive stronger displayed
highlights than much of the surrounding description.
In the imports case, the value 30% is strongly highlighted in both the chart description and the answer.
In the lunch-break case, emphasis also appears on the
low-information assessment and the absence of evidence needed to infer a time. These patterns illustrate
nonuniform attribution across evidence descriptions,
answer content, and uncertainty statements. Structural headings are also prominently highlighted, so
the visualization does not establish that attribution
is confined to task-specific facts.

The supplied PDF remaps the relative intensities
visible in screenshots: token boundaries and shades
are approximate, and numerical credit weights were
not provided. The panels therefore illustrate qualitative variation, not calibrated values of _wi,t_ . Neither sequence advantages nor update magnitudes are
available, so color intensity alone cannot establish an
update’s sign or quantify its training effect. We retain the original disclosure and do not infer numerical
weights from the shades.

**20**

#### **CoT pruning: motorcycle grounding**

MSCOCO | SFT-supervised CoT | 0824-RIME-2B-SFT **CASE 01**

![](../images/source-p21-1.png)

![](../images/source-p21-2.png)

![](../images/source-p21-3.png)

![](../images/source-p21-4.png)

![](../images/source-p21-5.png)

**(c) Original CoT** **79 tokens**

**0** ~~The image depicts a motocross rider performing an aerial stunt on a green motorcycle.~~

**1** The rider is wearing protective gear, including a helmet, gloves, and a full-body suit.

**2** ~~The motorcycle is airborne, with the rider's body positioned upside down, showcasing~~
~~impressive acrobatic skills.~~
