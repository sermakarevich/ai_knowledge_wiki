# questions using the provided passages as

questions using the provided passages as your only source

of facts.” The corresponding user instruction explicitly per
mitted comparison, synthesis, and conclusions provided that

every factual statement came from the supplied passages; a

genuinely absent fact was to be noted without preventing the

model from answering the remaining parts. Closed Book

used the system instruction “You answer questions from your

own knowledge.” Generation was deterministic for all con
ditions.

**Required-Claim Extraction and Coverage**
**Evaluation**

We extracted one required claim per gold passage, inde
pendently of the answer model and context condition. The

extraction judge used:

**System.** “You extract, from each evidence passage, the key

fact that a complete answer to a question must state. Reply

with ONE JSON object only.”
**User.** [QUESTION] [NUMBERED GOLD PASSAGES]

For each passage, write the single most important fact from

that passage needed for a complete answer. Make each fact

a standalone sentence with an explicit entity, and return the

facts in passage order.

We then used a fixed Qwen3.6-27B judge for the soft

semantic-matching version of required-claim coverage. We

use the following prompt for soft required-claim coverage:

**System.** “You check whether a candidate answer actually

states specific required facts. Reply with ONE JSON object

only.”
**User.** [QUESTION] [CANDIDATE ANSWER] [NUM
BERED REQUIRED FACTS] For each required fact, decide
whether the candidate answer _states_ that fact. An unambigu
ous paraphrase counts. Mark it not stated when the answer

only says that the information is unavailable or absent from

![](../images/source-p13-1.png)

0° 15° 30° 45° 60° 75°
Evidence spread

0° 15° 30° 45° 60° 75°
Evidence spread

2000

1500

1000

500

0

2000

1500

1000

500

0

2500

2000

1500

1000

500

0

2000

1500

1000

500

0

![](../images/source-p13-2.png)

0° 15° 30° 45° 60° 75°
Evidence spread

0° 15° 30° 45° 60° 75°
Evidence spread

3500

3000

2500

2000

1500

1000

500

0

2500

2000

1500

1000

500

0

![](../images/source-p13-3.png)

0° 15° 30° 45° 60° 75°
Evidence spread

0° 15° 30° 45° 60° 75°
Evidence spread

2000

1500

1000

500

0

2500

2000

1500

1000

500

0

![](../images/source-p13-4.png)

0° 15° 30° 45° 60° 75°
Evidence spread

0° 15° 30° 45° 60° 75°
Evidence spread

![](../images/source-p13-5.png)

![](../images/source-p13-6.png)

![](../images/source-p13-7.png)

![](../images/source-p13-8.png)

Figure 10: **Benchmark** **coverage** **across** **native** **embedding** **models.** Columns are ordered Arctic-Embed-L, E5-Mistral-7B,

EmbeddingGemma-300M, LFM2.5-350M (top row), then Nemotron-3-Embed-1B and Qwen3-Embedding 0.6B, 4B, and 8B

(bottom row).

1.0

0.8

0.6

0.4

0.0

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.0

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

![](../images/source-p13-9.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.0

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.0

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.0

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.0

15° 30° 45° 60°
Evidence spread

![](../images/source-p13-10.png)

![](../images/source-p13-11.png)

![](../images/source-p13-12.png)

![](../images/source-p13-13.png)

![](../images/source-p13-14.png)

![](../images/source-p13-15.png)

![](../images/source-p13-16.png)

Figure 11: **Recall@10 versus evidence spread for all native encoders.** Panel order follows Figure 10.

the passages, mentions the topic vaguely, or gives a conflict
ing value. For each fact, return a brief reason, the shortest

supporting answer span (or NONE), and a Boolean verdict.

Required-claim coverage is the query-level fraction of these

passage-aligned facts marked as stated. This soft criterion

credits semantically equivalent wording while excluding

topic-only mentions, abstentions, and contradictions.

**Evidence Spread and Query Alignment**

Evidence spread _ρ_ ( _Eq_ ) is the smallest angular radius with

which any single direction can cover the gold passages for
query _q_ . To measure the radius required by the encoded
query itself, let _rq_ denote the angle from its embedding

to the farthest gold-passage embedding. The alignment gap
∆ _q_ = _rq −_ _ρ_ ( _Eq_ ) is nonnegative by construction and is zero

when the query points toward a minimum-radius cap center.

This distinction lets us ask whether high-spread queries re
main harder to retrieve even when their alignment gaps are

comparable.

Using Qwen3-Embedding-4B, we measured both quan
tities on four benchmarks. The median alignment gap was
21 _._ 08 _[◦]_ on SpreadRAG, 27 _._ 57 _[◦]_ on MuSiQue, 30 _._ 60 _[◦]_ on
MultiHopRAG, and 23 _._ 90 _[◦]_ on FanOutQA. The Spearman correlation between _ρ_ ( _Eq_ ) and _rq_ was strongest on
SpreadRAG (0 _._ 896), followed by FanOutQA (0 _._ 768), MultiHopRAG (0 _._ 604), and MuSiQue (0 _._ 502).

On SpreadRAG, the mean query radius increased from
53 _._ 20 _[◦]_ in the lowest spread quintile to 76 _._ 65 _[◦]_ in the highest,

while Recall@20 fell from 93.88% to 23.67%. To examine

whether this decline persisted at comparable alignment gaps,
we restricted the comparison to queries with ∆ _q_ between 9 _._ 2 _[◦]_
and 17 _._ 5 _[◦]_ . Within this band, Recall@20 was 99.6% in the

lowest spread quintile and 28.6% in the highest. Thus, even

when the encoded query incurred a similar excess radius

over the geometric minimum, retrieval recovered a smaller

fraction of the gold passages at high spread.

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

![](../images/source-p14-1.png)

![](../images/source-p14-2.png)

![](../images/source-p14-3.png)

![](../images/source-p14-4.png)

![](../images/source-p14-5.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p14-6.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p14-7.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p14-8.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

![](../images/source-p14-9.png)

![](../images/source-p14-10.png)

![](../images/source-p14-11.png)

Figure 12: **Recall@20 versus evidence spread for all native encoders.**

![](../images/source-p14-12.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p14-13.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p14-14.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

![](../images/source-p14-15.png)

![](../images/source-p14-16.png)

![](../images/source-p14-17.png)

Figure 13: **nDCG@10 versus evidence spread for all native encoders.**

![](../images/source-p14-18.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p14-19.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p14-20.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

![](../images/source-p14-21.png)

![](../images/source-p14-22.png)

![](../images/source-p14-23.png)

![](../images/source-p14-24.png)

Figure 14: **nDCG@20 versus evidence spread for all native encoders.**

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

|Col1|Col2|
|---|---|
|||
|||
|SpreadRAG (ours)<br>FanOutQA<br>~~otpotQA~~||
|MuSiQue<br>MultiHopRAG||

|Col1|Col2|
|---|---|
|||
|||
|SpreadRAG (ours)<br>FanOutQA<br>~~otpotQA~~||
|MuSiQue<br>MultiHopRAG||

|30° 45° Evidence spread|60°|
|---|---|
|||
|||
|||
|RAG (ours)<br>QA<br>~~A~~||
|e<br>pRAG||

|Col1|Col2|
|---|---|
|||
|||
|SpreadRAG (ours)<br>FanOutQA<br>~~otpotQA~~||
|MuSiQue<br>MultiHopRAG||

15° 30° 45° 60°
Evidence spread

|Col1|Col2|
|---|---|
|||
|||
|SpreadRAG (ours)<br>FanOutQA<br>~~otpotQA~~||
|MuSiQue<br>MultiHopRAG||

15° 30° 45° 60°
Evidence spread

![](../images/source-p15-1.png)

15° 30° 45° 60°
Evidence spread

![](../images/source-p15-2.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p15-3.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

![](../images/source-p15-4.png)

Figure 15: **MRR@10 versus evidence spread for all native encoders.**

![](../images/source-p15-5.png)

|30° 45° Evidence spread|60°|
|---|---|
|||
|||
|||
|RAG (ours)<br>QA<br>~~A~~||
|e<br>pRAG||

15° 30° 45° 60°
Evidence spread

![](../images/source-p15-6.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

![](../images/source-p15-7.png)

![](../images/source-p15-8.png)

15° 30° 45° 60°
Evidence spread

15° 30° 45° 60°
Evidence spread

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

1.0

0.8

0.6

0.4

0.2

0.0

![](../images/source-p15-9.png)

![](../images/source-p15-10.png)

Figure 16: **MRR@20 versus evidence spread for all native encoders.**

**Item** **Released text (relevant excerpt)**

Query How do the foundational components of AI knowledge representation, such as ontologies and knowledge bases,

support the development of specialized applications like the opioid sleep monitoring system created by Fullpower

and OPOS?

Evidence 1
_Artificial intelligence_

Passage 1891

Evidence 2
_Fullpower Technologies_

Passage 236172

A knowledge base is a body of knowledge represented in a form that can be used by a program. An ontology is

the set of objects, relations, concepts, and properties used by a particular domain of knowledge.

Fullpower develops an application in conjunction with opioid risk management company OPOS that combines

artificial intelligence and sleep sensors to help monitor the effects of opioids on a patient’s sleep cycles.

Table 4: **Knowledge representation and an applied AI system (** _m_ = 2 **).** Evidence 1 defines the representational components requested by the query, while Evidence 2 identifies the concrete monitoring application. Public query ID: spreadrag_003701.

**Item** **Released text (relevant excerpt)**

Query How do hybrid algorithms and local search methods both utilize cycle cutsets to manage complexity in constraint

satisfaction problems?

Evidence 1 An alternative to using this algorithm is to let search evaluate variables, but check at each step whether the
_Hybrid_ _algorithm_ _(con-_ remaining graph is a forest, and run inference if this is the case. In other words, instead of finding a set of
_straint satisfaction)_ variables at the beginning and use only them during search, the algorithm starts as a regular search; at each step,

Passage 64234 if the assigned variables form a cutset of the problem, inference is run to check satisfiability.
