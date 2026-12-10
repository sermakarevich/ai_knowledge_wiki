# **Evaluation.** We instruct the describer model

**Evaluation.** We instruct the describer model to write ten independent descriptions of every benchmark
program, using the describer instruction (Prompt B.1.2) with the bin-packing task context and program
interface (Prompt B.1.1). We embed every description with DRAMA-1B (Section B.1) and compare each
pair of programs by the similarity of their descriptions. A good describer gives programs of the same class

48

**Table** **2** _Natural-language_ _description_ _embeddings_ _separate_ _the_ _algorithm_ _classes_ _of_ _the_ _bin_ _packing_ _benchmark_ _far_
_better_ _than_ _the_ _source_ _code_ _of_ _the_ _program._ Mean cosine separation and pairwise accuracy computed using three

representations of the benchmark programs: embedded natural-language descriptions, embedded source code and
TF-IDF vectors of the source code. Descriptions are generated using Muse Spark 1.3 at medium effort, with _n_ des = 5
descriptions per program. Descriptions and source code are each embedded with DRAMA-1B (Ma et al., 2025) or
CodeRankEmbed (Suresh et al., 2025), and TF-IDF (Salton and Buckley, 1988) serves as a lexical baseline.

Representation Mean cosine separation Pairwise accuracy (%)

DRAMA-1B on descriptions 0.528 99.7
CodeRankEmbed on descriptions 0.572 99.7

TF-IDF on code 0.066 82.9
CodeRankEmbed on code 0.227 84.8
DRAMA-1B on code 0.204 88.1

more similar descriptions than programs of different classes. To examine how well different describer models
separate the classes from one another, we define two metrics, the _mean_ _cosine_ _separation_ and the _pairwise_
_accuracy_ . Both compare a program _x_ of class _C_ with the other programs of its class and with the programs of

another class _C_ _[′]_ . The cosine separation is the mean similarity of _x_ to the other programs of its class minus its
mean similarity to the programs of _C_ _[′]_,

1
∆( _x, C_ _[′]_ ) =
_|C| −_ 1

∑︂

_y∈C\{x}_

∑︂

_z∈C_ _[′]_

1
_s_ ( _x, y_ ) _−_
_|C_ _[′]_ _|_

_s_ ( _x, z_ ) _,_ (41)

_e_ ¯( _x_ ) _−_ _µ,_ _e_ ¯( _y_ ) _−_ _µ_

)︁

where _s_ ( _x, y_ ) = cos

where _s_ ( _x, y_ ) = cos (︁ _e_ ¯( _x_ ) _−_ _µ,_ _e_ ¯( _y_ ) _−_ _µ_ )︁ is the cosine similarity of the mean description embeddings _e_ ¯( _x_ ) =

_n_ des1 ∑︁ _nm_ des=1 _[e][m]_ [(] _[x]_ [)][,] [centered] [on] [the] [mean] _[µ]_ [of] [all] [description] [embeddings] [of] [the] [bin] [packing] [benchmark.] [It]

(︁

∑︁ _n_ des

_n_ des1 ∑︁ _m_ des=1 _[e][m]_ [(] _[x]_ [)][,] [centered] [on] [the] [mean] _[µ]_ [of] [all] [description] [embeddings] [of] [the] [bin] [packing] [benchmark.] [It]

is a large positive value when _x_ is closer to its own class than to _C_ _[′]_ . The mean cosine separation further
averages ∆( _x, C_ _[′]_ ) over all programs _x_ and pairwise classes _C_ and _C_ _[′]_ . For the pairwise accuracy, we classify
each program _x_ between its own class and each other class _C_ _[′]_, assigning it to the class whose programs are
more similar to it on average. This classification is correct when ∆( _x, C_ _[′]_ ) _>_ 0, and the pairwise accuracy is
the fraction of correct classifications over all programs and other classes.

**Lexical and code-embedding baselines.** To test whether the descriptions are needed in the first place, we
compare the natural-language description embeddings with two representations of the source code (Table 2).
The first code representation is a classical lexical baseline, TF-IDF (Salton and Buckley, 1988), which represents
a program by the counts of its Python tokens, with comments and layout removed, each weighted by how rare
the token is across the 70 programs. Two programs are therefore similar under TF-IDF when they share tokens.
The second embeds the source code directly, with CodeRankEmbed (Suresh et al., 2025), an embedding model
trained for code retrieval. Table 2 shows that compared to the natural-language description embeddings, the
two baselines perform poorly. TF-IDF reaches a mean cosine separation of 0 _._ 07 and a pairwise accuracy of 83%,
and the code embeddings reach 0 _._ 23 and 85%, against 0 _._ 53 and 99 _._ 7% for the descriptions. To test whether
the embedding model confounds this comparison, we also embed the descriptions with CodeRankEmbed
and the source code with DRAMA-1B. The descriptions embedded with CodeRankEmbed reach a mean
cosine separation of 0 _._ 57 and a pairwise accuracy of 99 _._ 7%, and the code embedded with DRAMA-1B reaches
0 _._ 20 and 88%. With either embedding model, the natural-language descriptions separate the classes more
than twice (as measured by the mean cosine separation) compared to the code, so the gap comes from the
descriptions and not from the embedding model.

**The effect of describer models and number of descriptions.** Figure 18 compares three describer models, Muse
Spark 1.3, Claude Opus 5.5 and GPT-5.5, at different reasoning levels. For every describer model, the mean
cosine separation grows quickly with the number of descriptions per program up to about _n_ des = 5 and more
slowly beyond it (Figure 18(a)). Averaging more descriptions reduces the noise of a single description, so
programs of the same class move closer together relative to programs of other classes. The pairwise accuracy
saturates much earlier. It exceeds 99% from _n_ des = 3 for every describer model except GPT-5.5 at low effort,
which levels off at about 98% (Figure 18(c)). Muse Spark 1.3 and Claude Opus 5.5 separate the classes about
equally well, and their reasoning effort matters little. GPT-5.5 separates them almost as well at high effort

49

**(a)**

0.6

0.5

0.4

0.3

**(c)**

100

99

98

![](../images/source-p50-1.png)

1 2 3 4 5 6 7 8 9 10
Descriptions per program _n_ des

1 2 3 4 5 6 7 8 9 10
Descriptions per program _n_ des

**(b)**

0.6

0.5

0.4

0.3

**(d)**

100

99

98

![](../images/source-p50-2.png)

0.2 0.5 1 2
Total tokens (millions)

0.2 0.5 1 2
Total tokens (millions)

![](../images/source-p50-3.png)

![](../images/source-p50-4.png)

**Figure 19** Verification barely changes the performance on the bin packing benchmark. Mean cosine separation (a, b)
and pairwise accuracy (c, d) of Muse Spark 1.3 at medium effort against the number of descriptions per program _n_ des
(a, c) and against the total tokens (b, d), for descriptions verified and revised until approved (solid lines and filled

markers, Prompts B.2.1 and B.2.3) and without verification (dashed lines and open markers).

but clearly worse at low effort.

The describer models differ much more in computational cost, as shown in Figure 18(b, d). For the same
_n_ des, Claude Opus 5.5 uses about nine times more tokens than Muse Spark 1.3 at medium effort, so at equal
computational cost Muse Spark 1.3 and GPT-5.5 separate the classes much better. We therefore use Muse
Spark 1.3 at medium effort with _n_ des = 5 descriptions per program for all descriptions in this work.

**Verification.** A generated description may deviate from the instruction or include claims unsupported by the
code. We therefore tested a variant in which a _verifier_ model (Prompts B.2.1 and B.2.2) checks whether the
description is factually supported by the code and follows the describer instruction. If a description is rejected,
the review is returned to the describer, which revises the description accordingly (Prompts B.2.3 and B.2.4).
A description that is still rejected after ten revisions is discarded and generated again, so every description is
approved. Figure 19 shows that verifying and revising the descriptions does not improve the performance
on the bin packing benchmark. For Muse Spark 1.3 at medium effort, the mean cosine separation and the
pairwise accuracy are almost the same with and without verification, while verification roughly triples the
tokens. The other describer models of Figure 18 behave the same way. We do not verify the descriptions in
our setup to reduce the computational cost.

50

![](../images/source-p51-1.png)

![](../images/source-p51-2.png)

![](../images/source-p51-3.png)

![](../images/source-p51-4.png)

**Description prompt.** We also compared the general description of Prompt B.1.2 with descriptions that focus
only on the algorithm or only on the implementation, and with embeddings of the raw code. The general
description separates the algorithm classes best, ahead of algorithm descriptions, implementation descriptions
and raw code, so we use it throughout.

**B.3** **Semantic distance and memory**

**B.3.1** **Semantic memory**

Semantic memory measures how much the current program of a search depends on its trajectory, which is
a signature of glassy dynamics (Section 4.1). A single trajectory gives no reference for this, so we compare
several independent trajectories on the same task and ask whether each stays closer to its own earlier programs
than to the programs of the others. For completeness, we restate its definition from Section 4.1 and then
specify the programs it uses.

**Agent-identity memory.** Consider _n_ agents working on the same task and let _xi_ ( _t_ ) be the program of agent _i_
at step _t_ . The mean distance between the programs of the same agent at a waiting time _tw_ and a lag _t_ later is

_D_ self( _tw, tw_ + _t_ ) = [1]

_n_

_n_
∑︂

_i_ =1

_d_ sem ( _xi_ ( _tw_ ) _, xi_ ( _tw_ + _t_ )) _,_

and the mean distance between the programs of different agents at the same two times is

1
_D_ cross( _tw, tw_ + _t_ ) =
_n_ ( _n −_ 1)

_n_
∑︂

_i_ = _j_

_d_ sem ( _xi_ ( _tw_ ) _, xj_ ( _tw_ + _t_ )) _._

51

The agent-identity memory of Equation (31) compares the two,

_M_ ( _tw, tw_ + _t_ ) = _[D]_ [cross][(] _[t][w][, t][w]_ [ +] _[ t]_ [)] _[ −]_ _[D]_ [self][(] _[t][w][, t][w]_ [ +] _[ t]_ [)] _._

_D_ cross( _tw, tw_ + _t_ )

It equals one at zero lag, because _d_ sem vanishes for identical programs, and decays to zero when an agent is
no closer to its own past program than to the past programs of other agents. The relaxation time _τr_ ( _τ_ 1 _/_ 2
in Figure 16) is the smallest lag at which _M_ ( _tw, tw_ + _τr_ ) = 1 _/_ 2. In an ergodic system _M_ decays quickly
and _τr_ does not depend on _tw_ . In a glassy system _M_ either never decays to zero (freezing) or decays with a
relaxation time that grows with _tw_ (aging). Figure 8 shows the semantic _D_ self of single agents and Figure 16
the semantic memory of bin-packing Metropolis agents.

**Programs and reference set.** For the Metropolis harness, _xi_ ( _t_ ) is the current program of agent _i_ after the
acceptance decision at step _t_, that is, the program _xt_ kept in its context (Section 3). For IID sampling, _xi_ ( _t_ )
is the program generated at step _t_ . We center the description embeddings (Equation (37)) on the reference
set _X_ 1 of the first programs of the IID and _T_ = 0 Metropolis trajectories together. Then _µ_ is the embedding
of a typical starting program, and IID sampling and all temperatures are measured from the same origin.
Programs generated with the diversity prompt are centered on the first programs of that prompt.

Figure 20 shows the IID sampling results corresponding to Figure 8. IID programs are unrelated to each other
and to the first program, so their semantic distance stays at _d_ sem _≈_ 1 in every column and at all times, with
and without the Diversity prompt. The Metropolis curves lie well below this level.

**B.4** **Exploring the semantic space of autoresearch programs**

Given the programs of an autoresearch run, we would like to understand how many distinct program families
its agents explore during the search. Such families can act like separate basins of the reward landscape, and
identifying these basins can help us understand the different strategies that the agents use to explore the
landscape. For example, agents that find genuinely different approaches would move between several basins,
while agents that refine variations of one approach would mostly stay within a single basin. We cluster the
programs with _k_ -means and then assign an algorithm family to each cluster and then analyze how individual
walkers move between them.

**Program vectors.** Let _D_ be the set of distinct programs of autoresearch runs that we compare, and represent
each program _x ∈D_ by its mean description embedding _e_ ¯( _x_ ) = _n_ des1 ∑︁ _nm_ des=1 _[e][m]_ [(] _[x]_ [)][.] [Then,] [the] [corresponding]

∑︁ _n_ des

eachnormalizedprogramprogram _x ∈D_ vectorby its meanis givendescriptionby: embedding _e_ ¯( _x_ ) = _n_ des1 ∑︁ _m_ des=1 _[e][m]_ [(] _[x]_ [)][.] [Then,] [the] [corresponding]

_e_ ¯( _x_ ) _−_ _e_ ¯ _D_
_u_ ( _x_ ) =
_∥e_ ¯( _x_ ) _−_ _e_ ¯ _D∥_ 2

_,_ (42)

where _eD_ = _|D|_ 1

∑︁ _x∈D_ _[e]_ [¯][(] _[x]_ [)] [is] [the] [mean] [embedding] [vector] [of] [the] [program] [set] _[D]_ [.]

**Clustering.** We cluster the program vectors with _k_ -means. For a given number of clusters _κ_, _k_ -means places _κ_
centroids, assigns every program to its nearest centroid and chooses the centroids that minimize the mean
squared distance between the program vectors and their centroids. We keep the partition with the lowest
mean squared distance over ten random initializations of the centroids.

To choose _κ_, we measure how well the clusters are separated from one another. For programs _x_ and _y_, let
_s_ ( _x, y_ ) = _u_ ( _x_ ) _[⊤]_ _u_ ( _y_ ) be the cosine similarity of their program vectors (Equation (42)) and 1 _−_ _s_ ( _x, y_ ) their
cosine distance. For a program _x_ of cluster _C_, the mean similarity to the other programs of its cluster is given
by

1
_s_ own( _x_ ) = _|C| −_ 1

∑︂

_y∈C\{x}_

_s_ ( _x, y_ ) _,_

and the mean similarity to the programs of the most similar cluster is given by

∑︂

_y∈C_ _[′]_

_s_ near( _x_ ) = max

_C_ _[′]_ = _C_

1
_|C_ _[′]_ _|_

_s_ ( _x, y_ ) _._

52

IID, Direct prompt IID, Diversity prompt Metropolis, _T_ = 0 Metropolis, best-reward _T_ IID level, _d_ sem = 1

**(a)**

1.0

0.5

0.0

**(d)**

1.0

0.5

0.0

**(g)**

1.0

0.5

0.0

**(j)**

1.0

0.5

0.0

**(m)**

1.0

0.5

0.0

_d_ sem ( _x_ ( _t_ ), _x_ ( _t_ + 8))

0 256 512 768 1024
Time _t_

0 256 512 768 1024
Time _t_

0 256 512 768 1024
Time _t_

0 256 512 768 1024
Time _t_

0 256 512 768 1024
Time _t_

**(b)**

1.0

0.5

0.0

**(e)**

1.0

0.5

0.0

**(h)**

1.0

0.5

0.0

**(k)**

1.0

0.5

0.0

**(n)**

1.0

0.5

0.0

_d_ sem ( _x_ (1), _x_ ( _t_ ))

0 256 512 768 1024
Time _t_

0 256 512 768 1024
Time _t_

0 256 512 768 1024
Time _t_

0 256 512 768 1024
Time _t_

0 256 512 768 1024
Time _t_

**(c)**

1.0

0.5

0.0

**(f)**

1.0

0.5

0.0

**(i)**

1.0

0.5

0.0

**(l)**

1.0

0.5

0.0

**(o)**

1.0

0.5

0.0

_d_ sem ( _x_ (64), _x_ (64 + __ ))

0 320 640 960
Time lag __

0 320 640 960
Time lag __

0 320 640 960
Time lag __

0 320 640 960
Time lag __

0 320 640 960
Time lag __

![](../images/source-p53-1.png)

![](../images/source-p53-2.png)

![](../images/source-p53-3.png)

![](../images/source-p53-4.png)

![](../images/source-p53-5.png)

![](../images/source-p53-6.png)

![](../images/source-p53-7.png)

![](../images/source-p53-8.png)

![](../images/source-p53-9.png)

![](../images/source-p53-10.png)

![](../images/source-p53-11.png)

![](../images/source-p53-12.png)

![](../images/source-p53-13.png)

![](../images/source-p53-14.png)

![](../images/source-p53-15.png)

**Figure 20** _Semantic_ _distance_ _of_ _IID_ _sampling_ _and_ _the_ _Metropolis_ _harness_ _in_ _five_ _code_ _tasks._ Rows show the tasks, with
Muse Spark 1.3 at low effort, and at medium effort for square matrix multiplication and function minimization. The
columns are those of Figure 8. Colors denote IID sampling with the Direct prompt (black) and the Diversity prompt
(gray dashed), and the Metropolis harness at _T_ = 0 (blue) and at the best-reward temperature of Figure 8 (orange-red).

The dotted line marks the IID level _d_ sem = 1. Lines show the mean over runs, and bands show _±_ 1 standard error.

53

0.40

0.35

0.30

0.25

0.20

|Col1|Col2|Col3|Col4|Col5|Col6|Col7|Col8|Col9|Col10|Col11|Col12|Col13|
|---|---|---|---|---|---|---|---|---|---|---|---|---|
||||||||||||||
||||||||||||||
||||||||||||||
||||||||~~7 classe~~|~~ s~~|||||
||||||||||||||
||||||||||||||

2 3 4 5 6 7 8 9 10 11 12
Number of clusters __

Muse Spark 1.3, low

Muse Spark 1.3, medium

Muse Spark 1.3, high

Claude Opus 5.5, low

Claude Opus 5.5, high

GPT-5.5, low

GPT-5.5, high

**Figure 21** Cluster separation peaks at the seven algorithm classes of the bin packing benchmark for six of the seven
describer models. Each line shows the cluster separation _S_ ( _κ_ ) (Equation (43)) against the number of clusters _κ_ for one
describer model with _n_ des = 5 descriptions per program. Filled markers show the largest separation of each describer
model.

Then, the _cluster_ _separation_ of the partition (Rousseeuw, 1987) is

1
_S_ ( _κ_ ) =
_|D|_

∑︂

_x∈D_

_s_ own( _x_ ) _−_ _s_ near( _x_ )
max (1 _−_ _s_ own( _x_ ) _,_ 1 _−_ _s_

(

_._ (43)
1 _−_ _s_ own( _x_ ) _,_ 1 _−_ _s_ near( _x_ ))

The denominator normalizes each term to lie between _−_ 1 and 1. _S_ ( _κ_ ) is close to one when every program is
much more similar to its own cluster than to any other, close to zero when programs lie between clusters, and
negative when they are more similar to another cluster than to their own.

Starting from an optimal clustering, splitting a group of similar programs into two clusters lowers _S_, because
the programs on either side of the cut are almost as similar to the other half as to their own, so _s_ near( _x_ ) comes
close to _s_ own( _x_ ). On the other hand, merging two separate groups into one cluster also lowers _S_, because
_s_ own( _x_ ) then averages over the programs of the other group, which are dissimilar to _x_, and falls toward
_s_ near( _x_ ). _S_ ( _κ_ ) is therefore largest when the clusters match the groups. We compute _S_ ( _κ_ ) for _κ_ = 2 _, . . .,_ 12
and select the _κ_ at which it is largest. On the bin packing benchmark, _S_ ( _κ_ ) is largest at the seven algorithm
classes for six of the seven describer models, and at _κ_ = 8 for Claude Opus 5.5 at low effort (Figure 21).

**Cluster** **names.** To interpret the clusters, we name them with a language model. A cluster can contain
thousands of programs, so we represent each cluster by 40 of its programs drawn at random, each with two
of its _n_ des = 5 descriptions. GPT-6.1 Sol at high reasoning effort receives the programs of all _κ_ clusters in
a single call (Prompts B.4.1 and B.4.2), so that it can choose names that tell the clusters apart. For each
cluster, it returns a short, general name of two to four words for the approach that most of its programs share
and one or two sentences on how they differ from the programs of the other clusters. The prompt gives the
task and the size of each cluster, but not the rewards.

54

![](../images/source-p54-1.png)

![](../images/source-p55-1.png)

**B.4.1** **Effect of the diversity prompt and temperature**

Now equipped with the clustering method, we will analyze how the diversity prompt and the Metropolis
temperature change the dynamics in the semantic space. In both cases, we cluster the programs of the
compared settings together and ask how the programs of each setting fall into the clusters.

**The effect of the diversity prompt.** The diversity prompt asks the model for programs that avoid the most
common strategy families of a task, such as best fit in bin packing. To test whether it changes the sampled
program families, we plot PCA and t-SNE maps of the bin-packing programs that Claude Opus 5.5 writes at
medium effort with and without the diversity prompt (Figure 22). The maps show three groups of programs,
identified with _k_ -means on both settings together. GPT-6.1 Sol names them Conservative Best-Fit, Sequential
Score Differencing and Guarded Best-Fit. Without the diversity prompt, the model writes mostly one kind of
program, with 91% of its programs labeled as Conservative Best-Fit. With the diversity prompt, the model
80% of the time generates programs from the Sequential Score Differencing family, which it rarely generates
otherwise. A further 11% belong to Guarded Best-Fit, which hardly appears without the prompt (0 _._ 5%), and
only 10% remain in Conservative Best-Fit. The diversity prompt therefore replaces the dominant family with
others.

**The effect of the Metropolis temperature.** Figure 23 shows the trajectories of Metropolis walkers at different
temperatures, projected onto the first two principal components of the semantic space, on two tasks: bin
packing with Muse Spark 1.3 at low reasoning effort, and square matrix multiplication with Muse Spark 1.3
at medium reasoning effort. To compare walkers at different temperatures in the same space, we perform
PCA and clustering on the programs of all three temperatures of a task together. In bin packing, a walker
changes its cluster 3 _._ 6 times on average at _T_ = 0, 7 _._ 3 times at _T_ = 0 _._ 2 and 20 times at _T_ = 0 _._ 8. Every walker
visits all three clusters at _T_ = 0 _._ 8, against 6 of 32 walkers at _T_ = 0. In square matrix multiplication, a walker
changes its cluster 1 _._ 1 times on average at _T_ = 0, 44 times at _T_ = 0 _._ 2 and 34 times at _T_ = 0 _._ 8, and all 32
walkers at _T_ = 0 end in the Pre-split BF16 GEMM cluster. Higher temperatures thus keep walkers moving
between clusters throughout the run, whereas walkers at _T_ = 0 rarely change their approach.
