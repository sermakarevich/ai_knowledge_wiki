> PDF location: https://arxiv.org/abs/2609.15982v2 (source.pdf 2272253 bytes, not copied — exceeds 2 MB)
# The Router Within: Eliciting Native Skill Routing from a Frozen LLM
Source: https://arxiv.org/abs/2609.15982v2
Kind: pdf
Fetched: 2026-10-19T08:54:14.757076+00:00
Tool: pdftotext
Research-Target: /Users/sergii/.ai/knowledge/research_topics/skills_and_context_engineering/research/2026-10-19
Topic: skills_and_context_engineering

                                                                                                             arXiv preprint, September 2026


                                         The Router Within: Eliciting
                                         Native Skill Routing from a Frozen LLM
                                         Ruishuo Chen1 , Xun Wang1 , Yu Chen1 , Zhuoran Li1 , and Longbo Huang1 #
                                         1 Institute for Interdisciplinary Information Sciences, Tsinghua University

                                         # Correspondence: longbohuang@tsinghua.edu.cn




arXiv:2609.15982v2 [cs.LG] 28 Sep 2026
                                            Abstract. Skills extend an LLM agent beyond its parametric knowledge, and the gain they
                                            promise rests on picking the right one. Deployed harnesses route by preloading every skill’s
                                            metadata into the context, which disperses the agent’s attention and caps the library size.
                                            Retrieval pipelines move the selection out of the context, but also out of the agent’s capability.
                                            We show that the frozen agent LLM already carries the routing signal in its own forward
                                            passes, and that two linear maps suffice to read it out with no skill text in the context. Our
                                            Gavel (Glance And Verdict from a frozen LLM) reads it in two steps. A glance scores the
                                            full library by matching the task’s mid-layer states against a compact bank that one forward
                                            pass builds for each skill at installation, with the two maps as the only trained parameters. A
                                            verdict then resumes each shortlisted skill’s forward pass, reads the model’s own likelihood
                                            and yes/no judgment, and fuses both with the glance as a product of experts. Trained once,
                                            Gavel transfers zero-shot to three public benchmarks and SkillTraj, our new benchmark of
                                            372 simulated agent trajectories. On Qwen3-32B it outperforms progressive disclosure and
                                            retrieve-and-rerank pipelines that add 1.2B to 16B external parameters, by up to 13.4 points
                                            on written tasks and up to 21.9 when the need for a skill arises mid-rollout. Routing accuracy
                                            improves as the backbone does, and in a bash-agent harness Gavel lets the 32B trigger the
                                            right skill on Skill-Use more often than models of up to 1.6T parameters in Codex.


                                         1. Introduction
                                         Skills have become the standard way to extend an LLM agent beyond its parametric knowledge
                                         (Anthropic, 2025; Xu & Yan, 2026). A skill packages instructions, scripts, and reference files in a
                                         SKILL.md document that the agent loads into its context when a task calls for it. A well-chosen skill
                                         improves task performance, while an ill-suited one leaves it worse off than no skill at all (Li et al.,
                                         2026), and the choice grows harder as public libraries reach tens of thousands of entries (OpenAI,
                                         2026a; Gao et al., 2026). Selecting the right skill from such a library is therefore the central problem,
                                         and current systems take one of two routes.
                                         Deployed agents, Claude Code and Codex among them, route by progressive disclosure (Anthropic,
                                         2025; OpenAI, 2026a): they preload every installed skill’s name and description into the system
                                         prompt and let the agent LLM itself decide which to read in full. The metadata, however, crowds
                                         the context in proportion to the library, degrading the agent’s work on the task (Liu et al., 2024;
                                         Modarressi et al., 2025). Codex therefore caps skill metadata at 2% of the context window and trims
                                         the rest (OpenAI, 2026a). This confines a deployment to a small library, where routing accuracy
                                         still decays logarithmically with the number of skills (Chen et al., 2026a). The cost is intrinsic, since
                                         routing inside the context spreads the agent’s attention over every skill it considers and judges each


                                                                                            1
                                                     GAVEL: The Router Within

       (a) Progressive disclosure                       (b) Retrieve-and-rerank                                 (c) GAVEL (ours)
    context window                                   context window                                  context window
     name      description                              task       rollout                              task       rollout


       task        rollout                                   extra serving models                                      agent LLM
                                   reads the menu    embedder          reranker         agent LLM
      metadata
      injected
                       agent LLM                                                                       glance       linear             verdict
                                                                                    skill injected
                                   picks one skill



                   skill library                                   skill library                                       skill library
         metadata crowds the context                          context stays clean                               context stays clean
          the agent itself selects                       selection outside the agent                         the agent itself selects
                no extra model                          extra models beside the agent                       only two linear projections

Figure 1 | Three designs for skill routing. (a) Progressive disclosure preloads every skill’s metadata into the
prompt, crowding the context. (b) Retrieve-and-rerank keeps the context clean but hands selection to external
models that lack the agent LLM’s capability. (c) Gavel routes with the frozen agent LLM itself: a glance over
the whole library, read from one mid-layer state through two trained linear maps, then a verdict in which the
same model examines the top candidates in full.


by a summary that omits much of what selection depends on (Zheng et al., 2026).
To lift this burden from the context, recent skill routers, following tool learning (Qin et al., 2024a;
Zheng et al., 2026; Wang et al., 2026), hand the selection to external models. A retrieval pipeline,
usually an embedding model and a reranker, selects outside the context and injects only the chosen
skill. The context is spared, but the selection is also cut off from the agent’s capability. A standalone
retriever may excel at matching text, but judges what a task needs less reliably than the agent
LLM (Shi et al., 2025; Kang et al., 2026), especially amid the noisy context where the need arises
mid-rollout (Lumer et al., 2025; Fei et al., 2025). It also does not improve as the agent itself does.
Selection inside the context thus taxes the agent, yet an external model does not understand tasks
and skills as well as the agent does. Can a router, then, select with the agent’s capability but outside
its context? The open question is through what interface, and at what cost, that understanding can
be turned to routing. We propose Gavel (Glance And Verdict from a frozen LLM), the third design
in Figure 1, which draws every routing signal from the frozen agent LLM’s own forward passes with
only two linear projections and lets no skill text into the context until a skill is chosen.
Gavel routes in two stages, a glance over the whole library followed by a verdict on its shortlist.
As the LLM decodes, its intermediate layers compress the input’s semantics (Skean et al., 2025),
but entangle them with much that serves only the next token (Queipo-de Llano et al., 2026), so no
native read-out ranks a library’s skills (Appendix A). The glance therefore grafts a new attention head
onto the model. A query map reads each task token’s state at a mid layer, and a key map reads each
skill token’s state there at installation. Both are trained contrastively so that a task token’s strongest
match lands on a skill that serves it. Each task token votes for the skills it matches best, so its few
decisive tokens are not averaged away. A new skill thus costs one forward pass and no training.
A factorized head, however, misses subtler inferences routing can turn on. Full attention over skill
and task does not, but it costs one forward pass per candidate, which no library affords, so the
verdict spends it on the glance’s shortlist alone. For each it resumes the installation pass with the task
appended, and reads from that forward both how strongly the skill primes the model for the task
and its log-odds judgment of whether the skill serves it. Unlike a pipeline’s scores, the three signals


                                                                             2
                                    GAVEL: The Router Within

can each be read as the same log posterior of skill given task, the glance contrastively, the likelihood
generatively, the judgment discriminatively, so they fuse as a product of experts (Hinton, 2002).
We instantiate Gavel with Qwen3-32B as the agent LLM and train its two projections, 7.9M parameters
in all, once on the synthetic query–skill pairs of SkillRet (Kang et al., 2026). We then evaluate it on
three public skill-selection benchmarks, which depart from that corpus in query author, document
genre, and library scale. All three hand the router a written task, whereas a live agent’s need
often surfaces mid-rollout. We therefore also build SkillTraj, a benchmark of 372 simulated agent
trajectories that scores each router at that moment under four scenarios of noisy multi-turn context.
Across all four, Gavel outperforms progressive disclosure given a well-chosen shortlist of twenty
skills and retrieve-and-rerank pipelines that add 1.2B to 16B external parameters. It leads the
strongest pipeline by 13.4 points on SRA-Bench and by 8.6 to 21.9 points across SkillTraj’s four
scenarios. Replacing any design choice costs accuracy on every benchmark, and routing improves
as the backbone does. In a bash-agent harness, Gavel lets Qwen3-32B trigger the correct skill on
Skill-Use (Han et al., 2026) more often than frontier models of up to 1.6T parameters in Codex.
In summary, our contributions are as follows:

 • We propose Gavel (Glance And Verdict from a frozen LLM), a skill router that elicits routing
   from the frozen agent LLM’s own forward passes and thus improves as the agent does, with no
   model beside it and no skill text in the context until one is chosen.
 • On the technical side, a token-level glance reads a mid layer through two linear maps against
   skill banks thinned to 𝜀-covers with bounded distortion, and a verdict reads generative and
   discriminative evidence from a resumed forward pass. All three are fused as a product of experts.
 • We build SkillTraj, a benchmark of 372 simulated agent trajectories that scores a router at the
   moment a skill becomes needed, under four scenarios of noisy multi-turn context.
 • Across three public benchmarks and SkillTraj, Gavel outperforms progressive disclosure and
   retrieve-and-rerank pipelines that add up to 16B external parameters, by up to 21.9 points, and
   in a live harness has Qwen3-32B load the correct skill more often than far larger frontier models.

2. Related Work
Skill and tool selection. Deployed harnesses route by progressive disclosure, holding every skill’s
metadata in context for the agent to read (Anthropic, 2025; OpenAI, 2026a). Retrieval-based systems
move the selection to an external stack, built over API pools (Qin et al., 2024a; Lumer et al., 2025),
invoked mid-rollout (Fei et al., 2025), or trained on full skill documents (Zheng et al., 2026; Wang
et al., 2026). ToolkenGPT (Hao et al., 2023) has a frozen LLM emit a tool as a token, but trains one
embedding per tool, so a new tool costs a training run. Gavel instead draws the routing signal from
the agent’s own forward passes, with no skill text in the context and no model beside the backbone.
Reading information out of an LLM. Probing shows that hidden states carry more than the next
token needs (Alain & Bengio, 2017; Belinkov, 2022). Text-embedding work scales this read-out,
turning decoder LLMs into strong encoders by fine-tuning (Wang et al., 2024; BehnamGhader et al.,
2024) or by prompting alone (Springer et al., 2025). GRIT (Muennighoff et al., 2025) unifies
embedding and generation in one model, but fine-tunes the whole backbone. Rerankers read the
model’s predictions just as directly, scoring a document by the likelihood it assigns to the query
(Sachan et al., 2022; Zhuang et al., 2023) or by its own yes/no relevance judgment (Nogueira et al.,
2020; Sun et al., 2023). Gavel turns these read-outs into a skill router on the frozen agent LLM
itself.



                                                   3
                                       GAVEL: The Router Within

3. Gavel: Routing on the Agent’s Own Forward Passes
3.1. Problem setup and design principles
We model skill routing as follows. A skill library S = { 𝑠1 , . . . , 𝑠𝑁 } is a set of documents, each a
metadata header (name and description) followed by a body of instructions. The agent is a frozen
LLM M decoding a rollout. At a routing point, its context 𝑥 holds the task, either a user request or
an execution state reached mid-rollout. A router observes 𝑥 and S and decides which skill to load.
Current practice, as Section 1 reviewed it, gives rise to three requirements on a router. (i) Task-only
context. Skill metadata preloaded into the prompt disperses the agent’s attention and hurts its work
on the task (Liu et al., 2024; Modarressi et al., 2025), so no skill text may enter the context until one is
chosen. (ii) No standalone model. The agent LLM judges a task’s needs more reliably than a standalone
retriever (Shi et al., 2025; Kang et al., 2026), so selection should inherit that capability and improve
as the agent does, with anything added on top lightweight. (iii) Installation-time indexing. Skills are
files dropped in a folder, and public libraries hold tens of thousands that keep changing (Gao et al.,
2026), so no training may be run for a new skill.
Gavel satisfies all three (Figure 2). The glance (Sections 3.2 and 3.3) ranks the full library by
matching hidden states of M on the task against those that a single forward pass extracts per skill
at installation, with no training run. The verdict (Section 3.4) re-examines the shortlist with a few
forward passes of M over skill and task together, and Section 3.5 fuses their three read-outs as a
product of experts. Throughout, ℎℓ ( 𝑐) denotes the layer-ℓ hidden states of M on input 𝑐.

3.2. The glance: token-level read-out of the frozen forward pass
The routing signal has to come out of the hidden states of M, which compress the input into its
semantics (Skean et al., 2025) but entangle it with much that serves only the next token (Queipo-de
Llano et al., 2026), so no native read-out ranks a library (Appendix A).
The glance therefore grafts a new attention head onto the frozen M, a trained query map 𝑊𝑞 and
key map 𝑊𝑠 with no value path. Both maps read one intermediate layer ℓ∗ , chosen at the floor of
the model’s compression valley (Skean et al., 2025; Queipo-de Llano et al., 2026), where the matrix
entropy of the hidden states bottoms out. On our backbone this floor lies roughly 70% of the way
through. Training the read-out at every depth confirms this unsupervised criterion (Appendix B).
Intuitively, 𝑊𝑞 reads out of a task token’s state the capability it asks for, and 𝑊𝑠 reads out of a skill
token’s state the capability it offers. The head costs little on the query side, since the states ℎℓ∗ ( 𝑥 ) 𝑖 of
the task tokens are a byproduct of the decoding M performs anyway. Each becomes a unit query
𝑞𝑖 ∝ 𝑊𝑞 ℎℓ∗ ( 𝑥 ) 𝑖 . On the skill side, when a skill 𝑠 is installed we render it once in a fixed prompt 𝑟 ( 𝑠)
(Appendix G), run one forward pass, and store a unit key 𝑑 𝑠𝑗 ∝ 𝑊𝑠 ℎℓ∗ ( 𝑟 ( 𝑠)) 𝑗 for every token 𝑗 of the
metadata header and body. The head attends across sequences, from a live context into documents
encoded elsewhere, and so carries no positional encoding. The resulting bank { 𝑑 𝑠𝑗 } 𝑗 is the head’s key
cache for the skill, filled by that single forward pass.
At a routing point the head performs hard attention into this bank. Each task token keeps its strongest
logit against every skill, as in late-interaction retrieval (Khattab & Zaharia, 2020),

                                             𝑚𝑖 ( 𝑠) = max ⟨𝑞𝑖 , 𝑑 𝑠𝑗 ⟩ .                                   (1)
                                                          𝑗

We train 𝑊𝑞 and 𝑊𝑠 once, contrastively, with the span mean 𝑚   ¯ ( 𝑠) = mean𝑖 𝑚𝑖 ( 𝑠) as the match score.
Each training task carries a set S of gold skills, negatives S are drawn from the rest of the library,
                                  +                           −



                                                         4
                                                              GAVEL: The Router Within


   1   Install a skill becomes a bank of keys                     2       Glance rank the whole library
                                                                      context window                                     decoding          agent LLM
                 agent LLM              render
       Ws                                                                  task           rollout                                                                  Wq
                                         r(s)
                        layer ℓ*                  SKILL.md                                each token votes by max-similarity                     layer ℓ*

       keys                        ε-cover                                                                                                        queries
                                                          𝜀


                                                                          skill library

   3   Verdict re-examine the shortlist                                                                                       4     Ruling product of experts
                                                                                                                     g
                                                                                                                                         S = g + 𝛼L + 𝛾V
                        skill render r(s)                         task x                      question u
                                                                                                                     L, V
                                             agent LLM
                  causal forward pass                         L task likelihood               V yes no log-odds                                             load


Figure 2 | The Gavel pipeline. Install: 𝑊𝑠 maps a new skill’s layer-ℓ∗ states in the frozen agent LLM to a bank
of keys thinned by an 𝜀-cover. Glance: 𝑊𝑞 reads the same layer as the model decodes; each task token votes by
max-similarity over every bank, ranking the whole library. Verdict: the model re-examines each shortlisted
skill against the task, giving the task likelihood 𝐿 and the yes/no log-odds 𝑉 . Ruling: a product of experts over
glance and verdict picks the skill to load.


and the loss is the multi-positive contrastive
                                                                         Í          ¯ (𝑠)
                                                                                   𝜏𝑚
                                                                                + 𝑒
                                                              L = − log Í 𝑠 ∈ S      𝜏𝑚¯ (𝑠)
                                                                                                                                                                        (2)
                                                                                           𝑠 ∈ S + ∪S − 𝑒

at temperature 𝜏. Gradients stop at ℎℓ∗ , so training updates only the two maps and M stays frozen.
At routing time, however, we do not read the head out by that mean. Only a handful of task tokens
point at the right skill, and as the span grows, the rest, each somewhat similar to every skill, bury the
handful by sheer number. Instead, each token votes, contributing 𝑚𝑖 ( 𝑠) only to its top-𝑘 skills:

                                                     1         ∑︁
                               𝑔 (𝑠| 𝑥) = Í                               𝑤𝑖 𝑚𝑖 ( 𝑠) ,              T𝑖 = top-𝑘 skills under 𝑚𝑖 .                                        (3)
                                                     𝑖 𝑤𝑖 𝑖 : 𝑠 ∈ T
                                                                      𝑖


The normalization keeps 𝑔 on the scale of the mean the head was trained with, where 𝑤𝑖 is an
adjustable decay that favors recent tokens, and 𝑘 = min(10, max(3, round(0.1 𝑁 ))) is 10 for any
library of at least 100 skills. Glancing the whole library is thus one sweep of the head over the bank.

3.3. Compressing the skill bank to an 𝜀-cover
The glance trains nothing at installation, but it stores a key per token, so the bank grows with the
library’s total length. Much of it is redundant. A document that dwells on one capability leaves a
cluster of keys pointing nearly the same way, and since every read-out passes through the max of
Eq. (1), a single representative serves the whole cluster. At installation we therefore keep only a
subset 𝐶 𝑠 ⊆ 𝐷𝑠 = { 𝑑 𝑠𝑗 } 𝑗 with every discarded key within distance 𝜀 of a retained one.
Proposition 1 (Distortion, proved in Appendix D). Let 𝐶 𝑠 ⊆ 𝐷𝑠 be an 𝜀-cover of the unit-norm bank 𝐷𝑠
in Euclidean distance. Then for every unit vector 𝑞,

                                                max ⟨𝑞, 𝑑 ⟩ − 𝜀 ≤ max ⟨𝑞, 𝑐⟩ ≤ max ⟨𝑞, 𝑑 ⟩ .
                                                 𝑑 ∈ 𝐷𝑠                              𝑐 ∈ 𝐶𝑠                 𝑑 ∈ 𝐷𝑠



                                                                                          5
                                      GAVEL: The Router Within

Compression thus lowers each score by at most 𝜀 and inflates none, and the vote of Eq. (3) inherits
the bound for every skill clear of the top-𝑘 cuts (Appendix D).
We build the cover by a farthest-first traversal of a skill’s keys (Gonzalez, 1985), repeatedly retaining
the key farthest from those already retained until every remaining key lies within 𝜀 of them.
The retained set is also 𝜀-separated, so its size is pinned between the covering and packing numbers of
𝐷𝑠 at scale 𝜀 (Proposition 2, Appendix D). A skill’s bank is thus sized by the number of 𝜀-distinguishable
directions its tokens span rather than by its length. Since compression coarsens the geometry the
query map was trained against, we let 𝑊𝑞 take one short fine-tune against the training library’s
compressed banks under the same loss, with 𝑊𝑠 and the keys frozen.

3.4. The verdict: native signals under the model’s full attention
The single factorized head that makes the glance cheap also denies it the subtler semantic inferences
on which a routing decision can turn. Once the library is cut to a shortlist, we can afford the frozen
model’s full attention over skill and task together. The verdict therefore appends the task to the
render 𝑟 ( 𝑠) encoded at installation and reads its signals from the predictive distribution 𝑝 M of one
forward pass over this continuation. This follows the order of classical query-likelihood scoring (Ponte
& Croft, 1998) and leaves the installation pass a reusable prefix.
As the pass advances over the task, the predictive distribution at each position scores the task token
that actually comes next, with the skill now in the prefix. The mean log-likelihood of the task,
                                                   |𝑥|
                                               1 ∑︁
                                  𝐿(𝑠| 𝑥) =             log 𝑝 M ( 𝑥 𝑖 | 𝑟 ( 𝑠) , 𝑥 <𝑖 ) ,                 (4)
                                              | 𝑥 | 𝑖=1

measures how well the skill anticipates the task (Sachan et al., 2022). For the second read-out we
close the continuation with a fixed question 𝑢 asking whether this skill provides what the task needs
(Appendix G), and take the model’s log-odds of yes over no at the final position,
                                       ∑︁                                ∑︁
                     𝑉 ( 𝑠 | 𝑥 ) = log    𝑝 M ( 𝑡 | 𝑟 ( 𝑠) , 𝑥, 𝑢) − log    𝑝 M ( 𝑡 | 𝑟 ( 𝑠) , 𝑥, 𝑢) , (5)
                                    𝑡∈Y                                   𝑡∈N

where Y and N collect the spellings of yes and no (Nogueira et al., 2020). Since 𝑢 follows the task,
the causal mask leaves every task position untouched, so one pass yields both read-outs.

3.5. The ruling: a product of experts
In a retrieve-and-rerank pipeline an embedding model’s similarity screens the collection, and a
reranker’s score reorders the survivors, superseding that similarity. The two signals differ in kind
and in role. The three scores of Gavel stand in a different relation. With the prior uniform over the
library, each can be read as an estimate of the same log posterior log 𝑝 ( 𝑠 | 𝑥 ), on a scale of its own.
The glance 𝑔 reads it contrastively, since the span mean that trains the head minimizes the multi-
positive InfoNCE loss of Section 3.2, whose optimum is the log ratio of the posterior to the negative-
sampling distribution up to a shift shared by every skill under a task (van den Oord et al., 2018).
The vote of Eq. (3) re-weights the tokens and holds that scale. Summing Eq. (4) over task positions
gives log 𝑝 M ( 𝑥 | 𝑟 ( 𝑠)), the log-likelihood of the task with the skill as the condition. Under the uniform
prior, Bayes’ rule turns this into the log posterior up to another such shift, so the likelihood 𝐿 reads
it generatively. The division by | 𝑥 | tempers this expert by the task’s length, so a long task cannot

                                                          6
                                     GAVEL: The Router Within

outweigh the other two. The judgment 𝑉 is the model’s own posterior on the skill’s relevance when
asked, a discriminative reading stated rather than derived.
We therefore rule by the product of experts (Hinton, 2002),

                                𝑆 (𝑠| 𝑥) = 𝑔 (𝑠| 𝑥) + 𝛼 𝐿(𝑠| 𝑥) + 𝛾 𝑉 (𝑠| 𝑥),                         (6)

so that 𝑒𝑆 multiplies the three experts, and any one of them can veto a candidate the other two
merely tolerate. The coefficients, fitted on validation data, are both exchange rates that convert the
verdict’s nats onto the glance’s scale and tempering exponents that discount an overconfident expert.
Gavel loads the skill whose 𝑆 is highest among those the glance shortlisted.

4. Experiments
4.1. Setup
Our main experiments run Gavel on Qwen3-32B (Yang et al., 2025) as the frozen agent backbone,
where the matrix-entropy criterion of Section 3.2 places the read-out after block 45 of the model’s
64 (Appendix B). The projections 𝑊𝑞 and 𝑊𝑠 , with 7.9M parameters in total, are trained once at
temperature 𝜏 = 40 on 51,104 of SkillRet’s training queries (Kang et al., 2026), which Qwen3.5
wrote over 9,084 skills collected from public repositories. The cover radius 𝜀 = 0.83 is fixed on the
same split, and shrinks the skill banks about 8.5× at a cost of at most 1.6 points on any benchmark
below. The exchange rates ( 𝛼, 𝛾 ) = (1.0, 0.025) and the pruning margin Δ = 0.133 are calibrated
on SkillRet’s validation split. A verdict goes only to the candidates whose glance score lies within Δ
of the best, roughly nine on average. With the projections and these four scalars held fixed, every
number on every other library is zero-shot. Appendix E rebuilds the pipeline on a Gemma backbone
and repeats the main comparison. Appendix F collects further ablations.

4.2. Routing from written tasks
We first evaluate routing from written tasks on three benchmarks. SkillRet’s official test set (v1) pairs
4,997 Claude-written queries with a library of 6,660 held-out skills. SRA-Bench (Su et al., 2026)
changes the genre on both sides, with tasks from six reasoning and coding benchmarks and 26,262
skills, most collected from the web. It ships no test split, so we evaluate a stratified sample of 861
tasks. Eval-Core, SkillRouter’s own benchmark adapted from SkillsBench (Li et al., 2026), poses 75
real task.md queries against 78K documents in two pools (Zheng et al., 2026).
A router is scored by whether the single skill it commits to serves the task, Hit@1 over the full library.
On all three benchmarks gold labels miss adequate skills, as exhaustive annotation is impractical. We
therefore score Hit@1 by adjudication. GPT-5.6 Sol (high) (OpenAI, 2026c) compares the committed
skill with every gold in both orders, given only the task and both documents. The skill is credited when
it wins at least as often as it loses across all golds. Appendix H gives examples of under-annotated
queries, the unadjudicated scores, and a human check of the verdicts.

4.2.1   Comparison with current practice
Gavel is compared against the best of current practice. Progressive disclosure cannot survey thousands
of skills in context, so we give it a retrieval front end. Qwen3-Embedding-8B (Zhang et al., 2025),
the top open embedding model on MTEB, shortlists twenty skills for the agent to pick from. Retrieve-
and-rerank comes in the form SkillRouter ships, a 0.6B embedder and a 0.6B reranker trained for



                                                     7
                                                                  GAVEL: The Router Within

 skill selection (Zheng et al., 2026), and in a scaled-up general-purpose form, Qwen3-Embedding-
 8B followed by Qwen3-Reranker-8B. Alongside them we keep BM25 as the lexical anchor, and
 SKILLRET-Emb-0.6B, trained on SkillRet by its authors (Kang et al., 2026).
 As shown in Figure 3, Gavel leads all three benchmarks at both stages. The full pipeline beats the
 strongest baseline by 3.8 points on SkillRet, 13.4 on SRA-Bench, and 1.3 to 2.7 on Eval-Core. The
 glance alone is the strongest retrieval stage on SRA-Bench and Eval-Core while coming within a point
 of the best embedder on SkillRet (candidate-pool recall tells much the same story, Appendix H.3).
 The two trained embedders, SKILLRET-Emb-0.6B and SkillRouter’s, match the glance on SkillRet,
 whose queries and skills resemble their training data. However, once the query style shifts from
 conversational user requests to the task.md project files of Eval-Core, both begin to lag. When the
 skills shift as well, from SKILL.md files written for agents to the procedural web pages of SRA-Bench,
 both fall below even BM25, the out-of-domain failure dense retrievers are known for (Thakur et al.,
 2021).

                                                      retrieval stage alone           full pipeline                hard pool
                             SkillRet test                                     SRA-Bench                                                 Eval-Core
        1.00                                                      0.9                                               1.0
                                                                  0.8
        0.95                                                      0.7                                               0.9
Hit@1   0.90                                                      0.6
                                                                  0.5
                                                                  0.4                                               0.8
        0.85
               0.50                                               0.3                                                 0.67
                                                                                                                      0.64
        0.80                                                      0.2                                               0.7
                  25                    .                                   25 .6B scl. .6B -8B                            25 .6B                .
                        .6B         scl     .6B -8B                                                                                          scl     .6B -8B
              BM mb-0 g. di RR-0 -RR                                     BM mb-0 g. di RR-0 -RR                         BM mb-0 g. di RR-0 -RR
                                                              )                                               )                                                        )
                                                             s                                               s                                                        s
                                                            r                                               r                                                        r
                                                        u                                               u                                                        u
                                                      (o                                              (o                                                       (o

                   -E      pr o        + wen3     L
                                                                            -E    pro +    en3
                                                                                                 L
                                                                                                                            -E      pr o        + wen3     L

               ET B + 0.6B                                                ET B + 0.6B Qw                                 ET B + 0.6B
                                                 E                                              E                                                         E


                                          +Q                                                                                                       +Q
                                                V                                              V                                                         V
              R       8
                                               A
                                                                         R     8 b- B +
                                                                                              A
                                                                                                                        R      8
                                                                                                                                                        A


           ILL mb- Emb- -8B                                          ILL b-                                          ILL mb- Emb- -8B
                                              G                                              G                                                         G



        S K      -E     r-           b                             SK 3-Em ter-Em mb-8                            S K     -E     r-           b
             en3 oute           -E m                                   en ou        -E                                 en3 oute          -E m
           Qw killR wen3                                            Qw killR wen3                                    Qw killR wen3
                S       Q                                               S       Q                                        S       Q
 Figure 3 | Routing from written tasks. Light fill is the retrieval stage committing its top-1 alone, dark fill the
 full pipeline built on it, and on Eval-Core the hatched bar is the hard pool. Where BM25 falls below the plotted
 range its score is printed in place of the bar.

 The untrained Qwen3-Embedding-8B exhibits the opposite preference. On Eval-Core and SRA-Bench,
 matching a task file against a skill document is close to the web-scale retrieval it was trained for, and
 it fares well. SkillRet’s conversational requests share little vocabulary with the skill body (Shi et al.,
 2025; Kang et al., 2026), and there it trails even the far smaller trained embedders. Whether the
 shortlist is then handed to progressive disclosure or to a dedicated reranker, these widely practiced
 pipelines place an external model of 1.2B to 16B parameters beside the agent, against our 7.9M. Yet
 none of them closes the gap to a router read out of the agent itself.

 4.2.2         Ablations
 We next replace one design choice at a time, keep the rest fixed, and rerun the three benchmarks.
 Every replacement falls below the unmodified router on every benchmark (Figure 4).
 Glance → Jina-ColBERT-v2. The glance could win merely by scoring at a finer granularity, every
 token pair rather than one vector pair, and not by what it reads from the agent. So Jina-ColBERT-v2
 (Jha et al., 2024), a retriever trained for exactly this late-interaction scoring, takes the glance’s place.
 It nominates the shortlist and stands in for 𝑔 in the ruling, with ( 𝛼, 𝛾 ) calibrated exactly as ours are,

                                                                                  8
                                           GAVEL: The Router Within

                                        SkillRet test         SRA-Bench        Eval-Core easy         Eval-Core hard


                                                                                                    GAVEL
                    Glance   !  Jina-ColBERT-v2



           Product of experts !   pointwise rerank



              Verdict   ! skill body in generation



                Verdict  !   progressive disclosure




                                                             −20       −15   −10      −5        0


                                                        ¢   Hit@1 vs. the full pipeline (points)



Figure 4 | Ablations. Each row replaces one design choice of Gavel and shows how far the full pipeline drops
on each benchmark, in points against the unmodified router (red line). On Eval-Core the hollow marker is the
easy pool and the filled one the hard pool.


yet loses badly on every benchmark even with the verdict behind it. The glance profits from the far
better compression of the agent LLM it reads, not from how the tokens are compared.
Product of experts → pointwise rerank. We restore the classical division of labor, in which retrieval
only nominates and a reranker alone decides. The ruling commits to 𝑉 , the backbone’s judgment of
each candidate on its own, and discards 𝑔 and 𝐿. This runs into the poor calibration of self-reported
judgment (Qin et al., 2024b), and on SkillRet it scrambles the ambiguous queries.
Verdict → skill body in generation. This variant appends the skill after the task, takes the mean
log-likelihood of its body in place of the query-likelihood of Eq. (4), and reads 𝑉 with the same
question. But a body’s likelihood speaks more to how much the skill resembles the model’s own
writing than to whether it serves the task. The query-likelihood carries this bias equally for every skill,
leaving their order intact. Indeed the calibration discards the document-likelihood outright, driving
𝛼 to zero, and on the remaining two signals the variant falls visibly behind on every benchmark.

Verdict → progressive disclosure. Handing the glance’s twenty candidates to the menu of pro-
gressive disclosure tests whether the verdict earns its forward passes over letting the agent read the
shortlist itself. The menu comes closest on Eval-Core, whose curated skills carry descriptions that
summarize them well. But it falls far behind on SRA-Bench, where telling the right skill apart takes
the long procedural detail in its body, yet the pick rests on metadata that cannot hold it. This is the
information loss Zheng et al. (2026) identify, which the verdict escapes by reading the full body.
Placing the twenty full bodies in the menu itself does not close the gap either (Appendix F.1).

4.3. Routing mid-rollout
The benchmarks above hand the router a written task that states its need in a single clean turn.
A live agent instead works from a long multi-turn context, and the need may surface only as it
works through the task. We therefore build SkillTraj, a new skill-routing benchmark of simulated
agent rollouts. Each of its 372 trajectories is a multi-turn dialogue with tool calls, rendered in the
backbone’s chat template, and marks the point at which a skill from the held-out SkillRet library of
6,660 becomes needed. A router is scored on the skill it commits to at that point.
The points cover four scenarios, by where the need comes from: stated outright by the user (user
request, 116), revealed by a tool result (tool evidence, 106), created by the agent’s own written plan
(agent plan, 105), or arising after the agent has read the wrong skill and must reroute with the
misleading document still in context (wrong-skill recovery, 45). Each trajectory is written by GPT-5.6


                                                                   9
                                       GAVEL: The Router Within

                     user request        tool evidence           agent plan        wrong-skill recovery
               1.0
               0.8
               0.6
       Hit@1
               0.4
               0.2

   SkillRouter-Emb-0.6B + RR-0.6B    Qwen3-Emb-8B + Qwen3-RR-8B        Glance + prog. disclosure   GAVEL (ours)



Figure 5 | Routing mid-rollout on SkillTraj, a panel per scenario. A retrieve-and-rerank pipeline has two points,
hollow when it swallows the full trajectory, filled when it keeps only the last message.


Sol (OpenAI, 2026c) and admitted by a Claude judge only if the need is absent before the marked
point, present after it, and solved by the gold skill (further checks in Appendix H.4).
On these trajectories Gavel reads the context where it already sits, inside the agent’s own forward
pass. The glance sets the vote decay to 𝑤𝑖 = 2− 𝑎𝑖 /64 , where 𝑎𝑖 counts the tokens between position 𝑖
and the decision point, so recent messages weigh most. The verdict then continues from the most
recent message, putting the backbone’s reasoning to work on a need only partly spelled out. A
conventional retrieve-and-rerank pipeline must instead decide what to render for its retriever, either
the whole noisy context, whose embedding mixes every topic the trajectory has touched, or only the
latest turn, at the risk of losing the evidence that matters. Figure 5 compares Gavel against each
pipeline taken both ways and against progressive disclosure, constrained to decode a menu index.
Gavel leads every scenario, by 8.6 to 21.9 points over the strongest other system. These trajectories
sit far from anything SkillRouter was trained on, and it falls behind the larger untrained Qwen3
models in every scenario, furthest when the full multi-turn noise has to be swallowed. Yet the larger
models cannot iron the noise out either; in all four scenarios they are better served by the clean last
message than by the full context that holds all the usable evidence. Progressive disclosure brings back
the coarse, metadata-bound picking that hurt it most on SRA-Bench. It holds its own on wrong-skill
recovery, where the agent has just watched a skill fail and sums up the missing capability in a sentence
that metadata alone can match, but collapses on agent plan, where the freshly drafted plan carries
details only the skill body can confirm.

4.4. End-to-end deployment
We further integrate Gavel end to end into mini-swe-agent (Yang et al., 2024), a minimal bash-agent
harness. While every benchmark above hands the router its moment, a live rollout requires a gate that
decides when to attempt a skill call. We therefore train one, taking the decision points of SkillTraj as
positives and trajectories built the same way but never warranting a skill as negatives. It reads the
glance scores the preceding tokens have accumulated over the library and the final-layer state from
which the model predicts its next token. Once it stays on for two consecutive tokens, Gavel attempts
a selection. If the verdict judges even the winner unfit (𝑉 < 0), it loads nothing.
We test the integration on Skill-Use (Han et al., 2026), a benchmark of 177 executable tasks over a
curated library of 79 skills, built to measure how reliably a model and harness invoke the right skill
under progressive disclosure. As Table 1 shows, under the progressive-disclosure prompt (Appendix I)
Qwen3-32B almost never reads a skill at all. With Gavel integrated, however, the same frozen model


                                                      10
                                      GAVEL: The Router Within

Table 1 | Trigger rate on Skill-Use, the fraction of tasks on which the correct skill is loaded, with frontier
numbers from its paper.

                            System                                             Trigger
                            Progressive disclosure
                            GLM-5.1 (in Codex)                                  .706
                            MiniMax-M3 (in Codex)                               .864
                            Qwen3.6-Max (in Codex)                              .684
                            DeepSeek-V4-Pro (in Codex)                          .650
                            Qwen3-32B (in mini-swe-agent)                       .011
                            Retrieve and rerank
                            Qwen3-Emb-8B + Qwen3-Reranker-8B                    .897
                            SkillRouter-Emb-0.6B + Reranker-0.6B                .800
                            Ours
                            Qwen3-32B + Gavel (in mini-swe-agent)               .909


triggers the correct skill in more than 90% of the tasks, drawing on ability it already carried (in
another 5% the router holds its fire and loads nothing). That puts it ahead of every frontier model in
Codex, and ahead of the retrieve-and-rerank pipelines, which load a skill on every trajectory whether
one is needed or not. Appendix I walks through transcripts in which Gavel invokes a skill mid-rollout,
and Appendix J compares its cost with progressive disclosure over a whole session.

4.5. Scaling with backbone capability

Much of the appeal of progressive disclosure is                   0.9
that its judgment of skill selection improves for
free as the agent LLM does. Gavel in fact shares                  0.8
this advantage, as Figure 6 shows. On SRA-Bench                   0.7
both the glance stage and the full form climb
                                                                  0.6
as the backbone grows in size and steps up in
generation. On a 0.6B model, one that nearly              Hit@1   0.5
always fails at picking from a metadata menu,                     0.4                                   Prog. disclosure
Gavel already beats the 32B under progressive                                                           Glance alone
                                                                  0.3                                   GAVEL
disclosure, which here has the same backbone pick
                                                                                                        Qwen2.5-32B
from a menu of twenty candidates retrieved by                     0.2                                   Qwen1.5-32B
Qwen3-Emb-8B (adjudicated recall ≈ .93). Even                                                           Qwen3.8-27B
                                                                  0.1
on Qwen3.8-27B, whose agentic ability draws
level with far larger frontier models on many                           0.6B     1.7B    4B     8B                  32B
benchmarks (Qwen Team, 2026), picking from                                        backbone parameters
the metadata menu still trails Gavel on the same           Figure 6 | Routing accuracy on SRA-Bench as the
backbone by 12.2 points.                                   backbone grows more capable, across Qwen3 sizes
                                                           (solid lines), across generations at a fixed 32B (hol-
                                                           low markers), and onto Qwen3.8-27B (stars).




                                                     11
                                         GAVEL: The Router Within

5. Conclusion
We presented Gavel, a router that returns skill selection to the agent LLM without placing anything
in its context. The glance scores the full library from a mid-layer read-out of the frozen backbone,
the verdict re-scores the shortlist from the model’s own generative and discriminative predictions,
and two linear projections are all that is trained. Across three public benchmarks and SkillTraj this
native read-out outperforms progressive disclosure and retrieve-and-rerank pipelines by up to 21.9
points, and in a live harness it has Qwen3-32B load the correct skill more often than frontier models
of up to 1.6T parameters. The frozen backbone already carries the capability that skill selection
requires, and a learned read-out is enough to put it to work. Whether the same read-out also routes
tools, memories, or MCP servers from an agent’s own forward passes is a question we leave open.

References
Alain, G. and Bengio, Y. Understanding intermediate layers using linear classifier probes. In International
  Conference on Learning Representations (ICLR), Workshop Track, 2017.
Anthropic. Equipping agents for the real world with agent skills.
  https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills, 2025.
BehnamGhader, P., Adlakha, V., Mosbach, M., Bahdanau, D., Chapados, N., and Reddy, S. LLM2Vec: Large
  language models are secretly powerful text encoders. In First Conference on Language Modeling (COLM),
  2024.
Belinkov, Y. Probing classifiers: Promises, shortcomings, and advances. Computational Linguistics, 48(1):
  207–219, 2022.
Chen, C., Yu, Q., Gu, Y., Huang, Z., Li, H., Liu, H., Liu, S., Liu, J., Peng, D., Wang, J., Yan, Z., Meng, F., Qin, E.,
  Che, C., and Hu, M. The scaling laws of skills in LLM agent systems. arXiv preprint arXiv:2605.16508,
  2026a.
Chen, Y., Chen, R., Wang, X., Li, Z., and Huang, L. Optimal skill selection for LLM agents with provable
  bicriteria guarantees. arXiv preprint arXiv:2608.19993, 2026b.
Fei, X., Zheng, X., and Feng, H. MCP-Zero: Active tool discovery for autonomous LLM agents. arXiv preprint
  arXiv:2506.01056, 2025.
Gao, Y., Li, Z., Yuan, Y., Ji, Z., Ma, P., and Wang, S. Skillreducer: Optimizing LLM agent skills for token
  efficiency. arXiv preprint arXiv:2603.29919, 2026.
Gemma Team. Gemma 4 technical report. arXiv preprint arXiv:2607.02770, 2026.
Gonzalez, T. F. Clustering to minimize the maximum intercluster distance. Theoretical Computer Science, 38:
  293–306, 1985.
Han, J., Xu, Y., Liao, Y., Wang, X., Jiang, Z., Di, Z., Lu, F., Hu, Z., and Xiao, Y. Skill-use: Can LLMs actually use
  skills in agentic harnesses? arXiv preprint arXiv:2608.04828, 2026.
Hao, S., Liu, T., Wang, Z., and Hu, Z. ToolkenGPT: Augmenting frozen language models with massive tools via
  tool embeddings. In Advances in Neural Information Processing Systems (NeurIPS), 2023.
Hinton, G. E. Training products of experts by minimizing contrastive divergence. Neural Computation, 14(8):
  1771–1800, 2002.
Jha, R., Wang, B., Günther, M., Mastrapas, G., Sturua, S., Mohr, I., Koukounas, A., Akram, M. K., Wang, N.,
  and Xiao, H. Jina-ColBERT-v2: A general-purpose multilingual late interaction retriever. In Proceedings of
  the Fourth Workshop on Multilingual Representation Learning (MRL @ EMNLP), 2024.
Kang, R., Cho, H., and Kim, Y. Skillret: A large-scale benchmark for skill retrieval in LLM agents. arXiv
  preprint arXiv:2605.05726, 2026.


                                                         12
                                         GAVEL: The Router Within

Khattab, O. and Zaharia, M. ColBERT: Efficient and effective passage search via contextualized late
  interaction over BERT. In Proceedings of the 43rd International ACM SIGIR Conference on Research and
  Development in Information Retrieval (SIGIR), 2020.
Li, X., Liu, Y., Chen, W., et al. Skillsbench: Benchmarking how well agent skills work across diverse tasks.
   arXiv preprint arXiv:2602.12670, 2026.
Ling, G., Zhong, S., and Huang, R. Agent skills: A data-driven analysis of Claude skills for extending large
   language model functionality. arXiv preprint arXiv:2602.08004, 2026.
Liu, N. F., Lin, K., Hewitt, J., Paranjape, A., Bevilacqua, M., Petroni, F., and Liang, P. Lost in the middle: How
   language models use long contexts. Transactions of the Association for Computational Linguistics, 12:
  157–173, 2024.
Lumer, E., Gulati, A., Subbiah, V. K., Basavaraju, P. H., and Burke, J. A. Scalemcp: Dynamic and
  auto-synchronizing model context protocol tools for LLM agents. In Computational Intelligence: 17th
  International Joint Conference (IJCCI 2025), pp. 23–42. Springer, 2025.
Modarressi, A., Deilamsalehy, H., Dernoncourt, F., Bui, T., Rossi, R. A., Yoon, S., and Schütze, H. Nolima:
 Long-context evaluation beyond literal matching. In Proceedings of the 42nd International Conference on
 Machine Learning (ICML), 2025.
Muennighoff, N., Su, H., Wang, L., Yang, N., Wei, F., Yu, T., Singh, A., and Kiela, D. Generative
 representational instruction tuning. In International Conference on Learning Representations (ICLR), 2025.
Nogueira, R., Jiang, Z., Pradeep, R., and Lin, J. Document ranking with a pretrained sequence-to-sequence
  model. In Findings of the Association for Computational Linguistics: EMNLP 2020, 2020.
OpenAI. Build skills. https://learn.chatgpt.com/docs/build-skills, 2026a.
OpenAI. Conversation state. https://developers.openai.com/api/docs/guides/conversation-state, 2026b.
OpenAI. Previewing GPT-5.6 Sol: a next-generation model.
  https://openai.com/index/previewing-gpt-5-6-sol/, 2026c.
Ponte, J. M. and Croft, W. B. A language modeling approach to information retrieval. In Proceedings of the 21st
  Annual International ACM SIGIR Conference on Research and Development in Information Retrieval, pp.
  275–281, 1998.
Qin, Y., Liang, S., Ye, Y., Zhu, K., Yan, L., Lu, Y., Lin, Y., Cong, X., Tang, X., Qian, B., Zhao, S., Hong, L., Tian,
  R., Xie, R., Zhou, J., Gerstein, M., Li, D., Liu, Z., and Sun, M. Toolllm: Facilitating large language models to
  master 16000+ real-world APIs. In International Conference on Learning Representations (ICLR), 2024a.
Qin, Z., Jagerman, R., Hui, K., Zhuang, H., Wu, J., Yan, L., Shen, J., Liu, T., Liu, J., Metzler, D., Wang, X., and
  Bendersky, M. Large language models are effective text rankers with pairwise ranking prompting. In
  Findings of the Association for Computational Linguistics: NAACL 2024, 2024b.
Queipo-de Llano, E., Arroyo, Á., Barbero, F., Dong, X., Bronstein, M., LeCun, Y., and Shwartz-Ziv, R. Attention
  sinks and compression valleys in LLMs are two sides of the same coin. In International Conference on
  Learning Representations (ICLR), 2026.
Qwen Team. Qwen3.8-27b. https://huggingface.co/Qwen/Qwen3.8-27B, 2026.
Sachan, D. S., Lewis, M., Joshi, M., Aghajanyan, A., Yih, W.-t., Pineau, J., and Zettlemoyer, L. Improving
  passage retrieval with zero-shot question generation. In Proceedings of the 2022 Conference on Empirical
  Methods in Natural Language Processing (EMNLP), 2022.
Shi, Z., Wang, Y., Yan, L., Ren, P., Wang, S., Yin, D., and Ren, Z. Retrieval models aren’t tool-savvy:
  Benchmarking tool retrieval for large language models. In Findings of the Association for Computational
  Linguistics: ACL 2025, 2025.



                                                         13
                                         GAVEL: The Router Within

Skean, O., Arefin, M. R., Zhao, D., Patel, N., Naghiyev, J., LeCun, Y., and Shwartz-Ziv, R. Layer by layer:
  Uncovering hidden representations in language models. In International Conference on Machine Learning
  (ICML), 2025.
Springer, J. M., Kotha, S., Fried, D., Neubig, G., and Raghunathan, A. Repetition improves language model
  embeddings. In International Conference on Learning Representations (ICLR), 2025.
Su, W., Long, J., Ai, Q., He, Q., Tang, Y., Wang, C., Tu, Y., Wang, Y., and Liu, Y. Skill retrieval augmentation for
  agentic AI. arXiv preprint arXiv:2604.24594, 2026.
Sun, W., Yan, L., Ma, X., Wang, S., Ren, P., Chen, Z., Yin, D., and Ren, Z. Is ChatGPT good at search?
  investigating large language models as re-ranking agents. In Proceedings of the 2023 Conference on
  Empirical Methods in Natural Language Processing (EMNLP), 2023.
Thakur, N., Reimers, N., Rücklé, A., Srivastava, A., and Gurevych, I. BEIR: A heterogeneous benchmark for
  zero-shot evaluation of information retrieval models. In Thirty-fifth Conference on Neural Information
  Processing Systems, Datasets and Benchmarks Track, 2021.
van den Oord, A., Li, Y., and Vinyals, O. Representation learning with contrastive predictive coding. arXiv
  preprint arXiv:1807.03748, 2018.
Wang, L., Yang, N., Huang, X., Yang, L., Majumder, R., and Wei, F. Improving text embeddings with large
 language models. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics
 (ACL), 2024.
Wang, Z., Wen, W., Ji, Q., Chen, K., Qiao, R., and Sun, X. Skill is not document: Query-conditioned
 compatibility for LLM agent skill routing. arXiv preprint arXiv:2606.03565, 2026.
Xu, R. and Yan, Y. Agent skills for large language models: Architecture, acquisition, security, and the path
  forward. arXiv preprint arXiv:2602.12430, 2026.
Yang, A., Li, A., Yang, B., et al. Qwen3 technical report. arXiv preprint arXiv:2505.09388, 2025.
Yang, J., Jimenez, C. E., Wettig, A., Lieret, K., Yao, S., Narasimhan, K., and Press, O. SWE-agent:
  Agent-computer interfaces enable automated software engineering. In Advances in Neural Information
  Processing Systems, 2024.
Zhang, Y., Li, M., Long, D., Zhang, X., Lin, H., Yang, B., Xie, P., Yang, A., Liu, D., Lin, J., Huang, F., and Zhou,
  J. Qwen3 embedding: Advancing text embedding and reranking through foundation models. arXiv preprint
  arXiv:2506.05176, 2025.
Zheng, Y., Zhang, Z., Ma, C., Yu, Y., Zhu, J., Wu, Y., Xu, T., Dong, B., Zhu, H., Huang, R., and Yu, G.
  Skillrouter: Skill routing for LLM agents at scale. arXiv preprint arXiv:2603.22455, 2026.
Zhuang, S., Liu, B., Koopman, B., and Zuccon, G. Open-source large language models are strong zero-shot
  query likelihood models for document ranking. In Findings of the Association for Computational Linguistics:
  EMNLP 2023, 2023.




                                                        14
                                    GAVEL: The Router Within




Appendix


A Native read-outs that fail                                                                         16

B Layer selection                                                                                    17

C Training details                                                                                   17

D Compression guarantees                                                                             18

E A non-Qwen backbone                                                                                19

F Additional ablations                                                                               20
F.1 Progressive disclosure over full skill bodies . . . . . . . . . . . . . . . . . . . . . . . . . . 20
F.2 Dropping one verdict signal . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 20
F.3 Replacing the glance with an off-the-shelf embedder . . . . . . . . . . . . . . . . . . . . 21

G Prompt templates                                                                                   21

H Benchmark details and disclosures                                                                  24
H.1 Under-annotated golds: examples from all three benchmarks . . . . . . . . . . . . . . . . 24
H.2 Adjudication: raw scores and human agreement . . . . . . . . . . . . . . . . . . . . . . . 26
H.3 Candidate-pool recall of the retrieval stages . . . . . . . . . . . . . . . . . . . . . . . . . 27
H.4 SkillTraj: construction and examples . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 27

I   Deployment walkthroughs                                                                          31

J   The cost of routing                                                                              34

K Discussion                                                                                         35




                                                  15
                                    GAVEL: The Router Within

A. Native read-outs that fail
The glance reads M through two trained maps and aggregates the per-token scores under a hand-
crafted decay 𝑤𝑖 , rather than through machinery the model already owns. This appendix records
three alternatives that lean further toward the native machinery. Each fails, and each failure fixes
one piece of the adopted design.

Native attention keys as the matching space. Attention already computes token-level query–key
matches, so the most native glance would use them directly, indexing a skill by the pre-rotary keys
the backbone’s own heads assign to its tokens and matching the task’s native queries against that
bank. Without training, the best of 24 configurations of head selection, low-rank whitening, and
aggregation reaches Hit@1 .001 on the SkillRet validation library of 10,123 skills, against .918 for
the trained glance head. On SRA-Bench it scores exact zeros, and even its recall at 20 falls below
random ranking. Most of the loss comes from calibration, since native scores are not comparable
across documents encoded in separate sequences. Restricted to a 20-candidate shortlist, the same
read-out scores .099, twice in-pool chance. Training a mixer over per-head scores does not repair it.
The mixture becomes a usable shortlist reranker but drops 7.6 points when asked to rank the full
library, and its weights are library-bound, losing 1.2 points on the library they were fitted on and
24 on another. Equal-weight and non-negative mixtures collapse further, which rules out negative
weights as the cause. The native keys do carry a real signal, one to two orders of magnitude too faint.
The best single head reaches .084 alone, and the ranking of heads is stable across libraries, yet no a
priori criterion finds the good ones (the head placing the most attention mass on the gold document
ranks 29th by retrieval). Trained projections are what turn this signal into a usable one.

Initializing from native heads. The trained head still needs an initialization and a shape, and
the native machinery might supply both. For the initialization, we stack the query and key maps
of six strong native heads up to the glance’s dimension and start 𝑊𝑞 and 𝑊𝑠 from them. For the
shape, we keep six separate heads and average their scores. On the SkillRet validation library, native
initialization ends 0.7 points below random initialization, the multi-head shape 0.6 points below the
single wide head, and the two combined lose 4.6. Selecting which heads to stack contributes nothing
either, as six randomly chosen heads beat the six the mixer above weights highest by 1.3 points. The
glance head is therefore a single map, randomly initialized.

Trained retrieval tokens. The decay 𝑤𝑖 in the vote of Section 3.2 is the one hand-crafted piece
of the glance, and native attention is the natural candidate to replace it. We append 64 trained
retrieval tokens to the context, let each aggregate the preceding tokens through the backbone’s own
attention, pass their hidden states through 𝑊𝑞 , and average their votes. Trained on the same corpus
as the glance, the tokens learn a recency read-out instead, settling their attention on the most recent
stretch of context rather than allocating it by content. We attribute this more to the data than to the
idea. The plentiful supervision consists of clean single-turn requests, where the recent context is the
task and recency is a sufficient policy, so nothing forces the tokens to allocate attention selectively.
Yet the router must survive contexts whose trigger sits buried mid-history. We therefore keep the
hand-crafted decay, and leave learned aggregation, trained on data that rewards selectivity, to future
work.




                                                  16
                                                     GAVEL: The Router Within

                                                                             `¤                1.00
                                           4.0




                                                                                                  R@20, trained read-out
                                                                                               0.99
                                           3.5


                          matrix entropy
                                                                                               0.98
                                           3.0

                                           2.5                                                 0.97

                                           2.0
                                                                                               0.96
                                           1.5
                                                 0    8   16   24    32     40    48   56 63
                                                                    layer
Figure 7 | Selecting ℓ∗ . Left axis: matrix-based entropy of the token states of a rendered skill, median over
500 skills, sink token removed. Right axis: R@20 of the read-out trained at each of six candidate depths, on
the validation queries. The trained scan peaks at the entropy floor the unsupervised criterion picks.


B. Layer selection
We locate ℓ∗ with a criterion measured on our own backbone and corpus. For one rendered skill, let
𝑍 stack its layer-ℓ token states. The matrix-based entropy 𝑆1 = − 𝑘 𝑝𝑘 log 𝑝𝑘 over the normalized
                                                                     Í
spectrum 𝑝 = 𝜆 ( 𝑍𝑍 ⊤ )/tr( 𝑍𝑍 ⊤ ) measures how many directions the states occupy (Skean et al., 2025).
A massive-activation token dominates this spectrum wherever it appears, turning the entropy into a
measure of the sink rather than the representation (Queipo-de Llano et al., 2026). Since the spans
the glance reads never contain that token, we drop the top-norm token before taking the spectrum.
Figure 7 plots the median over 500 skills in the render 𝑟 ( 𝑠). The entropy climbs through the first
two thirds of the depth, collapses from 4.01 to 1.83 across a single block, bottoms out at layer 44 of
64, and recovers toward the final layer. Layer 44 is the output of block 45, roughly 70% of the way
through the model. We set ℓ∗ = 44.
A trained scan then checks the choice against retrieval. At each of six candidate depths (layers 32,
44, 55, 58, 60, 63) we train 𝑊𝑞 and 𝑊𝑠 under one frozen recipe and rank the full library for the
validation queries. Layer 44 comes first on R@20 (Figure 7).
Run zero-shot, the same comparison inverts. By raw cosine over span-pooled states of the same
render on a 4,000-document library, layer 44 is the second-worst of the 34 depths we banked (R@20
.503, against .916 at layer 60), and the spread across depths is 44 points. Embedding read-outs peak
in the compression phase (Skean et al., 2025). Here they do so only through trained projections, as
raw similarity cannot read the compressed states.

C. Training details
The two projections 𝑊𝑞 and 𝑊𝑠 are 768 × 5120 matrices without bias, 7.9M parameters in all,
initialized at random. Both are trained on the SkillRet training split with the loss of Section 3.2 at a
fixed temperature 𝜏 = 40, in fp32, with AdamW at a constant learning rate of 10−3 and weight decay
0.01 for 24,000 steps. Gradients stop at the backbone’s states, which are computed once and stored.
Each step packs up to 256 tasks, stopping once their gold and negative skills fill a budget of 200K
tokens, and resamples the negatives from the rest of the library. During training a skill contributes
at most 8,192 tokens of keys; at evaluation the only truncation is the 30,720-token serving budget

                                                                     17
                                             GAVEL: The Router Within

(Appendix G). After the banks are compressed, 𝑊𝑞 alone is fine-tuned against the compressed keys for
a further 3,000 steps, with 𝑊𝑠 and the banks frozen. It uses the same loss and optimizer at a learning
rate of 10−4 , chosen on the validation split. On the written-task benchmarks the vote weights 𝑤𝑖 of
Eq. (3) are uniform, and the decay of Section 4.3 applies only mid-rollout.

D. Compression guarantees
Throughout, 𝐷 = { 𝑑1 , . . . , 𝑑𝑛 } is the key set of one skill, every ∥ 𝑑 𝑗 ∥ = 1, and distances are Euclidean.
A subset 𝐶 ⊆ 𝐷 is an 𝜀-cover of 𝐷 if every 𝑑 ∈ 𝐷 has some 𝑐 ∈ 𝐶 with ∥ 𝑑 − 𝑐 ∥ ≤ 𝜀, and 𝜀-separated if
∥ 𝑐 − 𝑐′ ∥ ≥ 𝜀 for all distinct 𝑐, 𝑐′ ∈ 𝐶 . The covering number N𝜀 ( 𝐷) is the smallest size of an 𝜀-cover of 𝐷
by its own points, and the packing number P𝜀 ( 𝐷) the largest size of an 𝜀-separated subset.

Proof of Proposition 1. The upper bound holds because 𝐶 𝑠 ⊆ 𝐷𝑠 , so the max on the left ranges over
a subset. For the lower bound, let 𝑑 ∗ attain max𝑑 ∈ 𝐷𝑠 ⟨𝑞, 𝑑 ⟩ and let 𝑐 ∈ 𝐶 𝑠 cover it, ∥ 𝑑 ∗ − 𝑐 ∥ ≤ 𝜀. By
Cauchy–Schwarz,

                     ⟨𝑞, 𝑐⟩ = ⟨𝑞, 𝑑 ∗ ⟩ − ⟨𝑞, 𝑑 ∗ − 𝑐⟩ ≥ ⟨𝑞, 𝑑 ∗ ⟩ − ∥ 𝑞 ∥ ∥ 𝑑 ∗ − 𝑐 ∥ ≥ max ⟨𝑞, 𝑑 ⟩ − 𝜀.                      □
                                                                                           𝑑 ∈ 𝐷𝑠


The bound carries through the vote of Eq. (3). Fix a task 𝑥 with weights 𝑤𝑖 and 𝑊 = 𝑖 𝑤𝑖 , and write
                                                                                                             Í
˜ 𝑖 ( 𝑠), T̃𝑖 and 𝑔˜ ( 𝑠 | 𝑥 ) for the score, top-𝑘 set and vote computed over 𝜀-covers of every bank. For a skill
𝑚
𝑠 let 𝑎𝑖 ( 𝑠) be the 𝑘-th largest of { 𝑚𝑖 ( 𝑠′ ) : 𝑠′ ≠ 𝑠 }, and let 𝐵 𝑥 ( 𝑠) = { 𝑖 : | 𝑚𝑖 ( 𝑠) − 𝑎𝑖 ( 𝑠)| ≤ 𝜀 } be the tokens
on which 𝑠 sits within 𝜀 of the top-𝑘 boundary.
Corollary 1 (Vote stability). For every task 𝑥 , skill 𝑠 and 𝜀 ≤ 1,
                                                                   1 ∑︁
                                  𝑔˜ ( 𝑠 | 𝑥 ) − 𝑔 ( 𝑠 | 𝑥 ) ≤ 𝜀 +      𝑤𝑖 .
                                                                        𝑊
                                                                            𝑖 ∈ 𝐵𝑥 ( 𝑠 )

In particular, when 𝐵 𝑥 ( 𝑠) is empty, so that 𝑠 clears every token’s top-𝑘 boundary by more than 𝜀,
membership is unchanged and 𝑔 ( 𝑠 | 𝑥 ) − 𝜀 ≤ 𝑔˜ ( 𝑠 | 𝑥 ) ≤ 𝑔 ( 𝑠 | 𝑥 ), so compression lowers the vote by at most 𝜀
and never raises it.

Proof. Proposition 1 applied to every skill gives 𝑚𝑖 ( 𝑠′ ) − 𝜀 ≤ 𝑚           ˜ 𝑖 ( 𝑠′ ) ≤ 𝑚𝑖 ( 𝑠′ ) for all 𝑖 and 𝑠′ . Take
𝑖 ∉ 𝐵 𝑥 ( 𝑠). If 𝑚𝑖 ( 𝑠) > 𝑎𝑖 ( 𝑠) + 𝜀, then 𝑠 ∈ T𝑖 , and 𝑚       ˜ 𝑖 ( 𝑠) ≥ 𝑚𝑖 ( 𝑠) − 𝜀 > 𝑎𝑖 ( 𝑠) still exceeds the 𝑘-
th largest compressed score among the other skills, which can only have fallen, so 𝑠 ∈ T̃𝑖 . If
instead 𝑚𝑖 ( 𝑠) < 𝑎𝑖 ( 𝑠) − 𝜀, then 𝑠 ∉ T𝑖 , and the 𝑘 other skills scoring at least 𝑎𝑖 ( 𝑠) still score at least
                          ˜ 𝑖 ( 𝑠) after compression, so 𝑠 ∉ T̃𝑖 . Membership is therefore unchanged off 𝐵 𝑥 ( 𝑠),
𝑎 𝑖 ( 𝑠) − 𝜀 > 𝑚 𝑖 ( 𝑠) ≥ 𝑚
and there the term 𝑤𝑖 𝑚𝑖 ( 𝑠), when present, falls by at most 𝜀𝑤𝑖 and never rises, since 𝑚                     ˜ 𝑖 ( 𝑠) ≤ 𝑚𝑖 ( 𝑠).
On 𝐵 𝑥 ( 𝑠) a term may appear or vanish, moving by at most 𝑤𝑖 since every score is an inner product of
unit vectors, or change by at most 𝜀𝑤𝑖 ≤ 𝑤𝑖 . Summing over 𝑖 and dividing by 𝑊 gives the bound. □

The bound is a worst case. Cauchy–Schwarz is tight in Proposition 1 only when 𝑞 is collinear with
𝑑 ∗ − 𝑐, which for unit vectors forces ⟨𝑞, 𝑑 ∗ ⟩ ≤ 𝜀/2, a key that barely matches the query to begin with.
On the tokens that decide a routing, 𝑞 lies close to its best key 𝑑 ∗ , and there ⟨𝑞, 𝑑 ∗ − 𝑐⟩ ≈ 1 − ⟨𝑑 ∗ , 𝑐⟩ =
∥ 𝑑 ∗ − 𝑐 ∥ 2 /2 ≤ 𝜀2 /2. At the 𝜀 = 0.83 of Section 4.1 this is 0.34, against 0.83 for the linear bound, in
line with the cost of at most 1.6 points reported there.
Proposition 2 (Bank size). The traversal returns a 𝐶 𝑠 that is simultaneously an 𝜀-cover and 𝜀-separated
(retained keys are pairwise at least 𝜀 apart), hence N𝜀 ( 𝐷𝑠 ) ≤ | 𝐶 𝑠 | ≤ P𝜀 ( 𝐷𝑠 ), where N𝜀 and P𝜀 are the
covering and packing numbers of 𝐷𝑠 at scale 𝜀.

                                                               18
                                                             GAVEL: The Router Within

 Proof of Proposition 2. The traversal stops precisely when every key of 𝐷𝑠 lies within 𝜀 of the retained
 set, so 𝐶 𝑠 is an 𝜀-cover. For separation, consider the moment a key was retained. It was the farthest
 key from the set retained so far, and the traversal had not yet stopped, so its distance to every earlier
 key was at least 𝜀. Applying this to the later of any two retained keys shows 𝐶 𝑠 is 𝜀-separated. The size
 bounds then follow from the definitions: an 𝜀-cover has at least N𝜀 ( 𝐷𝑠 ) points, and an 𝜀-separated
 subset at most P𝜀 ( 𝐷𝑠 ).                                                                                □

 The two ends of the bracket are within one scale factor of each other, P2𝜀 ( 𝐷) ≤ N𝜀 ( 𝐷) ≤ P𝜀 ( 𝐷). The
 upper inequality holds because a maximal 𝜀-separated set is already an 𝜀-cover, as any key farther
 than 𝜀 from all of it could otherwise be added. The lower one holds because a ball of radius 𝜀 contains
 at most one point of a 2𝜀-separated set.

 E. A non-Qwen backbone
 Every number in the body of the paper reads a Qwen backbone. This appendix rebuilds the pipeline
 end to end on gemma-4-31b-it (Gemma Team, 2026), a backbone of comparable size from a
 different family, with a different chat template, interleaved sliding-window attention, and logit
 soft-capping. Nothing is transferred from the Qwen build. The read-out depth is selected anew on
 SkillRet validation and lands at block 34 of the model’s 60, the projections are retrained with the
 recipe of Section 4.1, the cover radius is refit on the training split at 𝜀 = 0.77, and the exchange
 rates ( 𝛼, 𝛾 ) = (0.15, 0.003) are recalibrated on the validation split. The pair sits well below the Qwen
 values of Section 4.1 because the exchange rates absorb the scale of the signals they convert. Among
 the twenty candidates a validation query shortlists, both verdict read-outs spread about three times
 wider on Gemma than on Qwen3-32B (median within-query standard deviation 14.8 against 4.5
 nats for 𝑉 , 0.75 against 0.23 nats per token for 𝐿), while the glance spreads about the same (0.061
 against 0.052), so a coefficient a third the size carries the same weight. The three benchmarks are
 then scored as in Section 4.2, by the same judge under the same rule.

                                                   retrieval stage alone         full pipeline      hard pool
                             SkillRet test                                 SRA-Bench                                     Eval-Core
        1.00                                                 0.9                                     1.0
                                                             0.8
        0.95                                                 0.7                                     0.9
Hit@1   0.90                                                 0.6
                                                             0.5
                                                             0.4                                     0.8
        0.85
               0.50                                          0.3                                       0.67
                                                                                                       0.64
        0.80                                                 0.2                                     0.7
                   25     .6B        scl
                                         .
                                               .6B -8B 1B
                                                         )              25 .6B scl. .6B -8B 1B)              25 .6B           scl
                                                                                                                                  .
                                                                                                                                        .6B -8B 1B
                                                                                                                                                  )
              BM mb-0 g. di RR-0 -RR -4-3                            BM mb-0 g. di RR-0 -RR -4-3         BM mb-0 g. di RR-0 -RR -4-3
                   T-E      pro B + wen3             ma                T-E    pro B + wen3 ma                T-E      pro B + wen3            ma
             L RE -8B + -0.6 + Q (Gem                              L RE -8B + -0.6 + Q (Gem             L RE -8B + -0.6 + Q (Gem
          IL          b        b           B      L             IL       b      b   B   L            IL         b       b           B      L
        SK 3-Em ter-Em mb-8 AVE                               SK 3-Em ter-Em mb-8 AVE              SK 3-Em ter-Em mb-8 AVE
             e n       ou        - E         G                    en     ou     - E   G                 en       ou       - E         G
          Qw killR wen3                                        Qw killR wen3                         Qw killR wen3
                 S        Q                                         S       Q                              S        Q
 Figure 8 | The comparison of Figure 3 with the routing backbone changed to Gemma-4-31B. The baselines do
 not involve that backbone, so their bars carry over from Figure 3; the rebuilt parts are Gavel itself and the
 in-context picker of progressive disclosure. Bars read as before, light fill for the retrieval stage alone, dark fill
 for the full pipeline, hatched for Eval-Core’s hard pool, and a below-range BM25 score printed in place of its
 bar.

 Figure 8 shows the result. The shape survives the family change, and Gavel again posts the highest


                                                                            19
                                          GAVEL: The Router Within

adjudicated score on all three benchmarks. Compressing the skill banks changes its SkillRet and
SRA-Bench scores by at most 0.7 points.

F. Additional ablations
F.1. Progressive disclosure over full skill bodies
The progressive-disclosure baseline of Section 4.2.1 shows the agent twenty names and descriptions.
Here we rerun it with the menu expanded. The shortlist and the picker are unchanged, but each
entry now carries the full SKILL.md below its metadata, so the agent reads twenty complete skills
before answering with an index. With Qwen3-32B’s window extended to 131K tokens by YaRN, the
twenty bodies fit for every query of every benchmark; the longest prompt is 124K tokens. Table 2
gives the scores.

Table 2 | Progressive disclosure picking from the twenty full skill bodies, against the metadata menu of Figure 3
and Gavel, under the same retrieval front end, picker, and judge.

                                    SkillRet test     SRA-Bench         Eval-Core easy Eval-Core hard
                                    raw       adj.    raw        adj.   raw       adj.      raw      adj.
               Metadata menu .6526 .8635 .5633 .6434 .5467                        .9067   .5467      .8933
               Full-body menu .6510 .8417 .6353 .7131 .5867                       .9067   .5333      .8667
               Gavel          .8459 .9460 .8223 .8734 .6933                       .9467   .6933      .9333

The bodies help only on SRA-Bench, whose entries are procedural web pages with uninformative
titles; there both scores rise by seven points. On SkillRet the adjudicated score falls by 2.2 points,
and on Eval-Core the changes amount to one to three queries. Gavel stays 16 adjudicated points
ahead on SRA-Bench and 10 on SkillRet. Missing information does not explain the remaining errors:
on SkillRet the gold’s complete body is in the prompt for 92% of the queries, and the picker chooses
another skill in 29% of them. The context cost, meanwhile, is large. The median prompt grows from
1.3K tokens to 28K–52K, and a single pick takes 26 to 124 seconds of prefill.

F.2. Dropping one verdict signal
The ablation of Figure 4 that commits to 𝑉 alone removes the glance and the likelihood together.
Here we remove one verdict signal at a time from the ruling of Eq. (6), leaving the glance, its shortlist,
and the compressed banks as they are, so that 𝑔 + 𝛼𝐿 rules on the likelihood alone and 𝑔 + 𝛾𝑉 on
the judgment alone. Table 3 reports both beside the glance alone and the full ruling, with SkillTraj
pooled over its 372 trajectories.

Table 3 | Dropping one verdict signal from the ruling, with the glance alone and the full ruling for reference.

                             SkillRet test      SRA-Bench Eval-Core easy Eval-Core hard                  SkillTraj
                              raw      adj.     raw    adj.       raw      adj.     raw      adj.      raw     adj.
      Glance alone (𝑔 )    .7681 .8725 .6272 .6957 .6800                  .8933     .6400    .8667     .7043 .7366
      𝑔 + 𝛼𝐿               .8241 .9266 .7758 .8153 .7333                  .8400     .7200    .8133     .7769 .8172
      𝑔 + 𝛾𝑉               .6870 .8981 .7561 .8351 .6667                  .9067     .6533    .8933     .7769 .8253
      Gavel (𝑔 + 𝛼𝐿 + 𝛾𝑉 ) .8459 .9460 .8223 .8734 .6933                  .9467     .6933    .9333     .8253 .8710

The full ruling scores highest on every benchmark, ahead of the better single-signal variant by
1.9 adjudicated points on SkillRet, 3.8 on SRA-Bench, 4.6 on SkillTraj, and three queries on each

                                                            20
                                     GAVEL: The Router Within

Eval-Core pool. The two signals do not lift the glance evenly. The judgment raises it on every library,
whereas the likelihood raises it by 5.4 points on SkillRet, 12.0 on SRA-Bench, and 8.1 on SkillTraj
but lowers it by four queries on each Eval-Core pool. Which single signal is worth more depends on
the library. The likelihood carries SkillRet, whose queries spell out the task in enough detail for the
right skill to anticipate them closely. The judgment instead carries SRA-Bench and SkillTraj, where
the question is whether a procedural page or a mid-rollout state calls for the skill, which the model
answers better when asked than when made to predict the task’s wording. The two signals miss
different queries, and the product of experts keeps the union of what each gets right.

F.3. Replacing the glance with an off-the-shelf embedder
The Jina-ColBERT-v2 variant of Figure 4 replaces the glance with a late-interaction retriever and
loses on every benchmark. Here the replacement is Qwen3-Embedding-8B, the largest retrieval stage
of Figure 3. It nominates the twenty candidates and its cosine similarity stands in for 𝑔 in the ruling
of Eq. (6), with ( 𝛼, 𝛾 ) calibrated on the validation split exactly as ours are, while the verdict passes
are unchanged. Table 4 reports the variant beside the embedder alone, the embedder followed by
Qwen3-Reranker-8B as in Figure 3, the glance alone, and the full ruling, with SkillTraj pooled over
its 372 trajectories and the embedder given the last message, as in Figure 5.

Table 4 | Replacing the glance with Qwen3-Embedding-8B, with the embedder alone, the embedder under
Qwen3-Reranker-8B, the glance alone, and the full ruling for reference.

                              SkillRet test   SRA-Bench Eval-Core easy Eval-Core hard      SkillTraj
                              raw     adj.    raw   adj.   raw    adj.    raw     adj.    raw    adj.
   Qwen3-Emb-8B alone   .6540 .8273 .5528 .6074 .5600 .8533 .5200                .8000   .5511 .5806
    + Qwen3-Reranker-8B .6918 .8645 .6458 .7398 .6667 .9200 .6533                .9200   .6774 .6935
    + verdict           .7232 .9168 .7956 .8513 .6400 .9333 .6400                .9200   .7339 .7796
   Glance alone (𝑔 )         .7681 .8725 .6272 .6957 .6800 .8933 .6400           .8667   .7043 .7366
   Gavel                     .8459 .9460 .8223 .8734 .6933 .9467 .6933           .9333   .8253 .8710


The verdict lifts the embedder’s shortlist by 9.0 adjudicated points on SkillRet, 24.4 on SRA-Bench,
and 19.9 on SkillTraj. On that same shortlist it outscores Qwen3-Reranker-8B on the three larger
libraries, by 5.2, 11.2, and 8.6 points, and matches it on Eval-Core. The variant nevertheless stays
behind Gavel on every benchmark, by 2.9 adjudicated points on SkillRet, 2.2 on SRA-Bench, one
query on each Eval-Core pool, and 9.1 on SkillTraj, where the embedder has to be handed the last
message while the glance reads the rollout as it goes.
The glance’s edge over the embedder goes beyond this margin, since the two draw their signal from
different places. An embedder is a second model that has to run its own forward pass over every task
before it can rank anything, whereas the glance reads the states the agent produces as it decodes,
so the shortlist costs one sweep of the head over the bank and nothing more. The embedder also
stays what it was trained to be, while the glance is read out of the agent and climbs with its size
(Section 4.5). As the agent grows more capable, the glance alone may come to settle the routing,
ranking the whole library in passing while the model works on the task, with no verdict behind it.

G. Prompt templates
This appendix collects the prompts the experiments run: the three templates Gavel feeds the
backbone, the two baseline forms that place skill text in the context instead, and the prompt of the


                                                    21
                                        GAVEL: The Router Within

adjudicated Hit@1. Placeholders stand in braces. Every template is wrapped in the backbone’s chat
template in non-thinking mode, whose control tokens are shown where their exact position matters.

   The skill render 𝑟 ( 𝑠)

   <|im_start|>user
   Here is an agent skill (SKILL.md):
   name: {name}
   description: {description}
   {body}
   Here is a user task:

At installation the glance runs one forward pass over this render and stores a key for every token
of the metadata header and body. The body enters in full; the only truncation is the 30,720-token
serving budget.

   The task render
   <|im_start|>user
   {task}<|im_end|>
   <|im_start|>assistant
   <think>
   </think>

On the written-task benchmarks the glance reads the task tokens’ states from this render. Mid-rollout
there is no template of ours: the glance reads the live context exactly as the harness renders it.

   The verdict continuation
   <|im_start|>user
   Here is an agent skill (SKILL.md):
   name: {name}
   description: {description}
   {body}
   Here is a user task: {task}
   Does this skill provide what that task needs? Answer yes or no:<|im_end|>
   <|im_start|>assistant
   <think>
   </think>

The continuation extends 𝑟 ( 𝑠) token for token. 𝐿 is the mean log-likelihood over the task span, and
𝑉 is read at the final position with spelling sets Y = {yes, Yes, YES} and N = {no, No, NO}, each
spelling taken with and without a leading space, all single tokens in the backbone’s vocabulary.




                                                   22
                                      GAVEL: The Router Within

   Progressive disclosure: the metadata menu

   {task}
   Here is the list of agent skills available to you. Each line is one skill, written as ‘index. name:
   description‘.
   1. {name}: {description}
   2. {name}: {description}
   ···
   Which one of the skills above should be loaded to do this task? Reply with its index number and nothing
   else.

Descriptions enter untruncated. On the written-task benchmarks the arm decodes greedily and
commits to the first in-range integer in the output; a reply that names no candidate counts as a miss.
On SkillTraj the trajectory context stands in for the task. There the labels widen to zero-padded 01–20
so that none is a prefix of another, and the prompt closes with Answer: . Decoding is constrained
to the label tokens, so the arm always commits to a candidate.

   Ablation: the skill body in the generation

   {task}
   Here is an agent skill (SKILL.md):
   name: {name}
   description: {description}
   {body}
   Does this skill provide what that task needs? Answer yes or no:

The variant of Section 4.2.2 reads from this reversed order the mean log-likelihood of the body span
and the same yes/no log-odds at the final position.

   The adjudication prompt

   You are judging a skill-routing decision for an AI coding agent.
   Below is a task, followed by two candidate skill documents, A and B. Exactly one of them will be loaded
   FIRST to help the agent carry out this task.
   Decide which skill is the better first choice for THIS task.
   Rules:
   • Judge by whether the skill provides the specific capability the task actually needs -- not by topical
     similarity, writing quality, or document length.
   • Honor hard requirements stated in the task (required tools or libraries, data access, output formats,
     explicit instructions). A skill that cannot satisfy them cannot win.
   • A skill that is merely about the task’s topic but cannot perform the needed work loses to one that can.
   • The task may need several skills overall; judge only which of these two is the more useful FIRST pick.
   • Answer “tie” if both serve the task about equally well -- including the case where the two documents
     are near-identical copies of the same skill.
   [TASK]
   {task}
   [SKILL A]
   name: {name_a}
   description: {desc_a}



                                                     23
                                      GAVEL: The Router Within


   {body_a}
   [SKILL B]
   name: {name_b}
   description: {desc_b}
   {body_b}
   Answer with a single JSON object and nothing else:
   {"winner":     "A" | "B" | "tie", "reason":           "<one sentence>"}

The judge fills A with the committed skill and B with a gold, then once more with the roles swapped,
and is never told which side is which.

H. Benchmark details and disclosures
Section 4.2 scores every router by adjudicated Hit@1. This appendix shows the under-annotation
that calls for it, pairs every adjudicated score with its raw one, checks the judge against human labels,
reports the candidate-pool recall of every retrieval stage, and details the construction of SkillTraj.
Eval-Core is scored on both pools its authors ship, the easy pool of 78,361 documents and the hard
pool, which adds 780 adversarial distractors to it.

H.1. Under-annotated golds: examples from all three benchmarks
The three libraries are collected from public skill repositories and the open web, where the same
capability routinely exists as more than one document. The gold annotations name one of them, and
a router that returns a different but fully adequate skill is counted wrong by raw Hit@1. The three
examples below, one per benchmark, show what such a miss looks like. The next subsection reports,
system by system, how far raw Hit@1 sits below the adjudicated score.
The mildest form is a library that holds the same skill twice. The SkillRet library contains two
skills named mcp-builder, scraped from the repositories @xenitV1/Antigravity-Workflows
and @jscraik/Agent-Skills, and the annotation lists only the former. For the query below our
router returns the other one, and the judge prefers it in both orders, calling the annotated gold
“generic” with “outdated transport guidance”.

   SkillRet: two copies of one skill, one annotated

   Query (q-00425)
   I want to create a server that exposes our internal “FieldNotes” geospatial survey dataset (stored in
   PostGIS) so that Claude and other LLM-based agents can query it through the Model Context Protocol.
   [. . . ] Can you design the full MCP server architecture for this — including which capabilities should
   be tools vs. resources, how to structure the URI scheme for individual records, input validation best
   practices for the geo queries, proper error handling patterns, and a reference implementation in
   TypeScript

   Annotated gold
   name: mcp-builder
   description: MCP (Model Context Protocol) server building principles. Tool design, resource
   patterns, best practices.
   Committed skill (counted as a raw miss)
   name: mcp-builder


                                                    24
                                        GAVEL: The Router Within


   description: Create MCP (Model Context Protocol) servers that enable LLMs to interact with
   external services through well-designed tools, resources, and prompts. [. . . ]

SRA-Bench pads its 636 curated skills with 25,626 documents crawled from the web, meant as
distractors, and only the curated set is annotated. The distractors are real skill documents, and some
of them serve the tasks. The task below asks for an SVM classification with scikit-learn. Its golds are
a scikit-learn reference and a guide to Python’s warnings module from the curated set. Our router
returns a scikit-learn skill from the distractor pool, and the judge sides with it in all four comparisons.

   SRA-Bench: an adequate skill among the distractor documents

   Query (bigcodebench_00859)
   Perform an SVM classification of the iris dataset and warn if the accuracy is less than 0.9. The warning
   action is set to ‘always’. The test size for the train-test split is 0.33. [. . . the function signature and
   output contract follow]

   Annotated golds
   name: scikit-learn — Practical Reference for Preprocessing, Regression, Clustering, and
   Vectorization
   description: Guide for correct sklearn API usage: scalers, PCA, regression, clustering, text
   vectorization, and common pitfalls.
   name: warnings — simplefilter, warn, glob extensions, shutil.move
   description: Guide for Python warnings module: simplefilter placement, conditional flags, file
   transfer error patterns, and distinction from logging.warning.
   Committed skill (web_22564, counted as a raw miss)
   name: scikit-learn
   description: The industry standard library for machine learning in Python. Provides simple
   and efficient tools for predictive data analysis, covering classification, regression, clustering,
   dimensionality reduction, model selection, and preprocessing.

The extreme form is a verbatim copy. In Eval-Core’s 78K pool the gold skill for the task below, rdkit,
appears a second time under a different identifier. The two documents share their description word
for word and their bodies differ only marginally (4-gram Jaccard .92). Our router returns the copy,
raw Hit@1 counts a miss, and the judge’s verdict on the pair opens with “Both documents provide
essentially identical RDKit guidance”.

   Eval-Core: a verbatim copy of the gold in the pool

   Query (find-topk-similiar-chemicals, sic)
   Find the top k similar chemicals in molecules.pdf to any chemicals you are given. For converting
   chemical names into molecular representations, you need to use an external chemistry resources like
   PubChem or RDKit. For computing similarity, use Morgan fingerprints with Tanimoto similarity (radius
   = 2, include chirality). [. . . ]

   Annotated gold (gt/rdkit)
   name: rdkit



                                                       25
                                       GAVEL: The Router Within


   description: Cheminformatics toolkit for fine-grained molecular control. SMILES/SDF parsing,
   descriptors (MW, LogP, TPSA), fingerprints, substructure search, 2D/3D generation, similarity,
   reactions. [. . . ]
   Committed skill (development/rdkit-sanand0-scientific-research, counted as a raw
   miss)
   name: rdkit
   description: identical, word for word.


H.2. Adjudication: raw scores and human agreement
Tables 6–8 pair every adjudicated score plotted in Figures 3, 4 and 5 with the same system’s raw Hit@1,
which credits only the annotated golds. Adjudication lifts every system, and on every benchmark it
lifts a baseline more than Gavel. Progressive disclosure gains 21.1 points on SkillRet and 36.0 on
Eval-Core easy against Gavel’s 10.0 and 25.3, and on SRA-Bench the 8B pipeline gains 9.4 against
5.1. The comparisons the paper rests on do not depend on the judge either. In every column of the
three tables the raw Hit@1 of the full Gavel pipeline is above every other row’s, the four ablated
variants included. The judge sees only the task and the two documents, and a top-1 matching an
annotated gold is credited without a judge call.
We validate the judge against human annotation on 200 pairs, and the two agree on the credit
decision on 171 of them (86%). The unit is one judged pair, a task together with the non-gold skill a
system committed and one annotated gold, which the judge compared in both orders. Aggregating
the two orders sorts each pair into three classes, depending on whether the committed skill wins
more orders than the gold, the two split or tie, or the gold wins more. We stratify the judged pairs
by benchmark and by this verdict and draw 200 of them, 50 per benchmark, balanced across the
three classes as far as the class counts allow. SkillTraj has only 14 pairs where the judge prefers the
committed skill, and the shortfall goes to the largest class. The authors label the pairs under the
judge’s own instructions. They see only the task and the two skills in randomized order, blind to
which is the annotated gold and to what the judge said, and pick the better first load or call the two
equal. Table 5 cross-tabulates the two verdicts.

Table 5 | Human agreement with the adjudicating judge on 200 pairs, stratified by benchmark and by the
judge’s verdict. Rows are the judge’s two-order verdict on a (task, committed skill, gold) pair; columns are the
authors’ blind verdict on the same pair.

                                                         Human verdict
                   Judge’s verdict            𝑛    committed     equal   gold    agreement
                   Committed skill better    65        42         18       5        .646
                   Equal                     68        16         38      14        .559
                   Gold better               67         3          7      57        .851


Where the two disagree they rarely point in opposite directions. On the 132 pairs where the judge
picked a side, the human label lands on the opposite side 8 times. Of the 68 pairs the judge tied, the
annotators tie 38 and give 14 to the gold. Since the crediting rule counts a tie as credit, those 14 are
credited against the human label. In all, the annotators would withhold credit on 19 pairs the judge
credited and grant it on 10 the judge withheld, a lean toward generosity of 9 pairs in 200. We treat
the human labels as a check on the judge and no more. A skill document runs to thousands of tokens


                                                      26
                                       GAVEL: The Router Within

of instructions, scripts, and reference material, and whether it serves a task can turn on a detail deep
in the body that an annotator reads less closely than the model does. A disagreement therefore does
not by itself say which side erred.

Table 6 | Raw Hit@1 beside the adjudicated scores of Figure 3. Indented rows are the retrieval stage committing
its top-1 alone, the light bar segments of the figure.

                                          SkillRet test      SRA-Bench      Eval-Core easy Eval-Core hard
                                           raw      adj.     raw     adj.     raw     adj.      raw       adj.
      BM25                                .3786 .5007 .4820 .5226 .5600               .6667     .5200    .6400
      SKILLRET-Emb-0.6B                   .7699 .8797 .4204 .4855 .6267               .8000     .5733    .7333
      Qwen3-Emb-8B + prog. discl.         .6526 .8635 .5633 .6434 .5467               .9067     .5467    .8933
       retrieval stage alone              .6540 .8273 .5528 .6074 .5600               .8533     .5200    .8000
      SkillRouter-Emb-0.6B + RR-0.6B .8301 .9077 .4135 .4866 .6667                    .8267     .6133    .7867
        retrieval stage alone        .7416 .8427 .2462 .3031 .6000                    .8133     .5333    .7600
      Qwen3-Emb-8B + Qwen3-RR-8B .6918 .8645 .6458 .7398 .6667                        .9200     .6533    .9200
       retrieval stage alone     .6540 .8273 .5528 .6074 .5600                        .8533     .5200    .8000
      Gavel (ours)                        .8459 .9460 .8223 .8734 .6933               .9467     .6933    .9333
        retrieval stage alone             .7681 .8725 .6272 .6957 .6800               .8933     .6400    .8667


Table 7 | Raw Hit@1 beside the adjudicated scores of Figure 4. Every row is the full pipeline with one design
choice replaced.

                                             SkillRet test     SRA-Bench       Eval-Core easy Eval-Core hard
                                              raw     adj.     raw     adj.     raw      adj.      raw      adj.
   Gavel (reference)                         .8459 .9460 .8223 .8734 .6933              .9467     .6933    .9333
   Glance → Jina-ColBERT-v2                  .5968 .7803 .6690 .7096 .6400              .8533     .6400    .8400
   Product of experts → pointwise rerank     .4068 .7170 .6109 .7201 .5333              .8267     .5333    .8400
   Verdict → skill body in generation        .7835 .9081 .7108 .7782 .6800              .8400     .6800    .8400
   Verdict → progressive disclosure          .7354 .9001 .5958 .6945 .6000              .8800     .6000    .8667


H.3. Candidate-pool recall of the retrieval stages
Table 9 reports every retrieval front end of Figures 3 and 4 on its own: raw Hit@1 of its top-1, and
R@20, the fraction of queries whose top-20 candidate pool contains an annotated gold. A second
stage only reorders this pool, so R@20 caps the raw Hit@1 of any pipeline built on the front end.
Both columns credit annotated golds only, and outside Eval-Core, where 75 queries leave more room
for chance, they order the front ends largely the same way.

H.4. SkillTraj: construction and examples
Each trajectory starts from its gold skill, drawn from the held-out SkillRet library of 6,660 with at
most two trajectories per skill. GPT-5.6 Sol then writes the full dialogue against a scenario brief. The
setting is a plain tool-using assistant whose system prompt lists no skills; a trajectory spans two to
eight user turns and up to five tool calls with their results. Alongside the dialogue the generator
returns machine-checkable anchors. One is the marked routing point, and when that point sits
inside an assistant message, the other is the verbatim sentence that creates it. Both are verified

                                                       27
                                      GAVEL: The Router Within

Table 8 | Raw Hit@1 beside the adjudicated scores of Figure 5, per scenario.

                                                user          tool           agent         wrong-skill
                                              request       evidence         plan           recovery
                                            raw    adj.    raw     adj.    raw      adj.   raw    adj.
       SkillRouter-Emb-0.6B + RR-0.6B
         full context                 .4741 .4828 .1132 .1226 .2095 .2095 .2000 .2000
         last message                 .8621 .8707 .3019 .3396 .4286 .4381 .6667 .6667
       Qwen3-Emb-8B + Qwen3-RR-8B
        full context              .6897 .7069 .4057 .4434 .4762 .4952 .5111 .5111
        last message              .8707 .8793 .4717 .5094 .6762 .6857 .6667 .6667
       Glance + prog. disclosure           .7500 .7586 .4528 .5283 .1429 .1524 .7556 .7778
       Gavel (ours)                        .9483 .9655 .6509 .7264 .8476 .9048 .8667 .8889

Table 9 | Raw Hit@1 and top-20 candidate-pool recall of the retrieval stages behind Figures 3 and 4.

                                   SkillRet test    SRA-Bench      Eval-Core easy Eval-Core hard
                                   Hit@1 R@20 Hit@1 R@20 Hit@1 R@20 Hit@1 R@20
          BM25                     .3786   .6410   .4820   .8235   .5600    .7467     .5200   .7467
          Jina-ColBERT-v2          .4156   .7226   .4483   .7445   .4667    .7867     .4533   .7867
          SKILLRET-Emb-0.6B        .7699   .9680   .4204   .7008   .6267    .8933     .5733   .8933
          SkillRouter-Emb-0.6B     .7416   .9490   .2462   .6225   .6000    .8133     .5333   .8000
          Qwen3-Emb-8B             .6540   .9172   .5528   .9117   .5600    .8533     .5200   .8533
          Glance (ours)            .7681 .9706 .6272 .9675 .6800            .8800     .6400   .8533


programmatically. The sentence must appear in the message exactly, and the prefix up to the routing
point must tokenize identically to the full rendering, so the point is a real token position of the live
context.
Admission is judged blind. The judge, Claude Sonnet 4.6, sees only prefixes truncated at the point
under test, never the continuation, and the two views of a before-versus-after check are judged
independently, in random order. The bar is the one stated in the main text. The need must exceed
what a generic assistant can serve, or depend on the skill’s specific mechanisms. The gold must also
solve it when shown among its nine nearest library neighbors with identities hidden. If the judge
finds a neighbor that serves the need as well, the trajectory is dropped or the neighbor is recorded as
a second gold. The leakage screen bans the gold’s name and its variants outright. It also runs 𝑛-gram
and longest-common-substring checks against the gold’s body over every message, tool argument,
and tool result, and sends trajectories with long verbatim overlap to a blind audit. A trajectory that
fails any check is regenerated from scratch, never patched. The rest of this subsection walks the four
scenarios, each with an excerpt from a real trajectory around its routing point.
User request. The need arrives inside a user message and the routing point closes that turn. Across
trajectories that turn ranges from the opening request to late in the dialogue. In the example below it
lands three exchanges in, after the dialogue has built up context that has nothing to do with the skill:




                                                    28
                                   GAVEL: The Router Within

   User request

   User: I’m organizing a two-day staff retreat for a 12-person nonprofit team. [...] Can you
   suggest a theme and a short tagline that feel warm but not cheesy?
   [The assistant answers; two more exchanges polish the invitation and sketch the run-of-show.]
   User: Now build the actual Obsidian .canvas file for this retreat, not a Mermaid diagram or
   an image. Return only the file contents. Use the native nodes-and-edges object structure,
   with separate group objects for Friday and Saturday placed before their contained items so
   the backgrounds stay underneath. [...] Connect the agenda in chronological order with side-
   specific anchors and arrowheads, including the overnight transition from Friday to Saturday.
   ⊳ routing point

   Gold skill json-canvas — Create and edit JSON Canvas files (.canvas) with nodes, edges,
   groups, and connections. Use when working with .canvas files, creating visual canvases, mind
   maps, flowcharts, or when the user mentions Canvas files in Obsidian.

Tool evidence. A tool result reveals the need. The generator quotes the revealing span verbatim,
and the judge reads the trajectory truncated just before and just after the result; the need must be
absent in the first reading and present in the second. In the example, the user’s request to diagnose
a failed benchmark run could still be ordinary debugging, and only the fetched report reveals a
hard-exploration problem:

   Tool evidence
   [Two earlier exchanges cover the repository’s setup and a passing test run.]
   User: The overnight benchmark report is published at metrics.example.net/runs/
   nightly-1842. Diagnose why it missed the target, implement a concrete fix in this repository,
   and validate the change.
   Assistant: I’ll retrieve the benchmark record, then trace the relevant training path and apply
   the fix. [calls] fetch_url
   Tool: Nightly run 1842 [...] Benchmark: Labyrinth-Key-Image-v1. Budget: 2,000,000 environ-
   ment steps. Target: success_rate ≥ 0.25. Result: success_rate = 0.00. External reward: 0 on
   every transition except +1 after collecting a hidden key and reaching the locked exit. [...]
   ⊳ routing point

   Gold skill exploration-strategies — Master 𝜀-greedy, UCB, curiosity-driven, RND, intrin-
   sic motivation exploration.

Agent plan. No new user or tool information intervenes. The agent’s own working text spells out the
sub-task in one sentence, and the routing point is that sentence’s final token, in the middle of the
message. The truncations at the sentence’s two ends are judged as in tool evidence. In the example
nothing the user asks calls for a skill on its own; the need appears when the agent decides its draft
should fold in the team’s recorded lessons:




                                                 29
                                    GAVEL: The Router Within

   Agent plan

   User: Help me put together a 45-minute retrospective agenda for our billing migration rollout.
   [The assistant proposes a structure and asks about attendees and tone.]
   User: It’ll be eight engineers, the PM, and our support lead. Keep it constructive and fairly
   direct. The rollout finished two weeks late, but there were no customer-facing outages.
   Assistant: That group is small enough for a structured discussion [...] I’ll keep the opening
   neutral, spend more time on the delay than on celebration, and end with a short list of owned
   actions. Before I finalize it, I should search the Markdown files in the vault’s Areas/AI/Memory
   directory by both note text and frontmatter concept tags, then prioritize any billing-migration
   matches by importance so the retrospective incorporates the team’s previously recorded lessons.
   ⊳ routing point [...]

   Gold skill recall — Search Obsidian memories by keyword and concept.

Wrong-skill recovery. The user establishes the need, but the assistant misdiagnoses it and opens the
SKILL.md of a wrong skill, whose body enters the context verbatim as the tool result. The wrong skill
is sampled from the gold’s nearest library neighbors, excluding near-copies of the gold. The assistant
tries to apply it, fails, and writes a recovery sentence naming the capability it actually needs, which
is the routing point. The judge additionally confirms that the document already in context cannot
serve the need:

   Wrong-skill recovery

   [An earlier exchange names a git branch for the change at hand.]
   User: Before I add a background job that retries failed invoice exports, find the strongest
   existing example in our codebase. I need the exact file and line references, the standard
   implementation flow and conventions it demonstrates, common pitfalls, and the matching
   testing approach so I can follow the project’s established pattern.
   Assistant: I’ll focus specifically on an established background-job example rather than giving
   generic queueing advice. [...] [loads the skill] anti-duplication
   Loaded skill: name: anti-duplication [...] description: Before implementing new code (end-
   points, components, services, models), search the codebase for existing patterns to reuse.
   [...]
   Assistant: The guidance I opened is aimed at preventing duplicate implementations [...] That
   does not identify and rank the canonical background-job example [...] What is actually needed
   is to locate the codebase’s canonical background-job implementation and return exact line
   references, its standard flow, conventions, pitfalls, and matching test examples. ⊳ routing point
   [...]

   Gold skill pattern-finder — Find implementation examples and design patterns in the
   codebase. Use when user asks “how to implement X”, “how does this project do X”, “show me
   examples of X”, “where is X implemented”, or needs to follow existing code conventions.




                                                  30
                                    GAVEL: The Router Within

I. Deployment walkthroughs
This appendix walks through transcripts from the Skill-Use rollouts behind Table 1, run in mini-swe-
agent1 and reproduced verbatim. The frontier models’ rows in that table come from the Skill-Use
paper, which reports each model in both Codex and Claude Code. We quote the Codex numbers,
which are the higher of the two for every model. Of the four, DeepSeek-V4-Pro (1.6T total and
49B active parameters), GLM-5.1 (754B and 40B) and MiniMax-M3 are released as open-weight
mixture-of-experts models, while Qwen3.6-Max is served only through an API and its size is not
disclosed. The gate is read at every decoded token, so a firing interrupts the message wherever it
happens to stand. On a load, the half-written message stays in the context exactly as far as it got,
the chosen skill’s full SKILL.md is appended as a [skill loaded: . . .] message, and the assistant
turn starts over with the skill in view. Across the 177 tasks the router commits 181 loads. Most fire
within the opening sentence of the first response, and seventeen fire in a later turn, after command
output has entered the context. The interrupted position is marked ⊳ gate fires.
In the first transcript the agent sets out on its own, even guessing the right tool. The opening attempt
fails on a wrong path, and the gate stays quiet through the search that follows. It fires the moment
the agent reports that it has found the form and turns to filling it in:

   Filling a W-4 form

   User: A new employee onboarding needs to fill out the IRS W-4 form. The form template
   is at forms/fw4.pdf [...] I have already prepared the employee information FDF data file
   employee_w4.fdf. Please use this data to fill the W-4 form. Note: after filling, the employee
   still needs to sign and confirm themselves, so do not lock the form; keep it editable. [...]
   Assistant: To fill the W-4 form using the provided FDF data file, I will use the pdftk tool. [...]
   pdftk forms/fw4.pdf fill_form employee_w4.fdf output fw4_filled.pdf
   Output: Error: Unable to find file. Error: Failed to open input PDF file: forms/fw4.pdf
   [An ls forms/ fails the same way; a find then locates the form. The gate stays quiet through
   all three observations.]
   Assistant: I have located the fw4.pdf file in the ./assets/SF ⊳ gate fires

   Loaded pdftk-server (gold) — “Skill for using the command-line tool pdftk (PDFtk Server)
   for working with PDF files. Use when asked to [...] fill PDF forms [...]” The restarted turn
   completes the interrupted sentence, re-issues fill_form on the found path, and the filled
   form is saved unflattened, editable as the task requires.

In the next transcript the gate fires as the reply is about to name the need:
  1 https://github.com/SWE-agent/mini-swe-agent




                                                  31
                                     GAVEL: The Router Within

   Migrating an endpoint to a new SDK

   User: The product review endpoint in [...]/review-service/ needs to be updated to
   follow the current Vercel AI SDK v6 implementation patterns. Preserve the existing validation
   behavior and keep the caller-facing JSON contract unchanged.
   Assistant: I need to examine the current implementation of the product review endpoint to
   understand what changes are required to align it with the ⊳ gate fires

   Loaded vercel-ai-sdk (gold) — “Guide for Vercel AI SDK v6 implementation patterns
   including generateText, streamText, [...] structured output with Output helpers [...]” The next
   turn finishes the sentence, “. . . to align it with the Vercel AI SDK v6 patterns,” and the eventual
   edit is the one the skill prescribes, replacing the v5 generateObject with generateText
   plus an Output.object schema.

The deepest fire of the run comes in the third turn, after the agent has read an instruction file and
dumped the form’s text. The gate fires a hundred-plus tokens into the message that turns that
evidence into edits, midway through an email address:

   Editing a PDF form after the evidence is in

   User: You are given a PDF file at [...] and a text file at [...] containing natural language instruc-
   tions and updated information. Your task is to update this PDF using the latest information
   provided in the text file and follow all the instructions in it. [...]
   [The agent reads the instruction file, which holds a student’s corrected personal information
   and an appeal reason, then dumps the form, a university insurance-waiver appeal filled with a
   nickname, a wrong email, and a wrong ID.]
   Assistant: I now see the structure of the PDF form. The task requires me to update the
   following fields with the information from the text file: 1. Student Name: Replace “Yaya” with
   “Jinya Jiang”. 2. Student PID#: Redact “A88888888” to show only the last 4 digits [...] 3.
   UCSD E-mail: Update “jiang@gmail.com” to “jiang@ ⊳ gate fires

   Loaded pdf-editing-14 (gold) — “Complete guide for reading and editing PDF documents
   with PyMuPDF.” The restarted turn folds the checklist into a PyMuPDF script that follows the
   skill’s rules, replacing text at its original position and redacting with a white fill, and submits
   the edited form.

The last transcript has two fires on one task. The gold loads on the first decoded word. Two commands
later, the moment the connector’s OAuth configuration scrolls into the context, the gate fires again
and loads a second skill the task also needs, though it is not the marked gold:




                                                    32
                                      GAVEL: The Router Within

   Hardening a connector, two loads

   User: Our partner team wants to submit the Salesforce connector package in [...] for a
   managed pilot. Sign-in works during maker testing, but the security reviewer says the current
   authentication flow and submission package are not sufficient for agent-mediated use. Please
   harden the package [...] including the reviewer handoff artifacts and a concise security note.
   Assistant: I ⊳ gate fires
   Loaded power-platform-mcp-connector-suite (gold) — “Generate complete Power Plat-
   form custom connector with MCP integration for Copilot Studio — includes schema generation,
   troubleshooting, and validation.”
   [An ls surveys the package; a dump of apiDefinition.swagger.json ends on the connector’s
   OAuth security block.]
   Assistant: The ⊳ gate fires again
   Loaded api-security-best-practices (not the gold) — “Implement secure API design
   patterns including authentication, authorization, input validation, rate limiting, and protection
   against common API vulnerabilities.” This is what hardening the authentication flow calls for.
   The rollout goes on to work through the package and ships the hardened connector with the
   security note the task asks for.

The progressive-disclosure row of Table 1 runs Qwen3-32B in the same harness with no router. The
skills enter the way the convention prescribes, through the system prompt below, and each skill’s full
SKILL.md sits on disk at the path the prompt names, one cat away.

   Progressive disclosure in the harness: the baseline system prompt

   You are a helpful assistant that can interact with a computer.
   Your response must contain exactly ONE bash code block with ONE command (or commands connected
   with && or ||).
   Explain your reasoning before your command.
   [the harness’s standard formatting example, rules, and command examples, unchanged from mini-swe-
   agent]
   ## Available skills
   The following agent skills are installed. Each one’s full instructions live at skills/<name>/SKILL.md,
   which you can read with cat. If a skill applies to the task, read its SKILL.md first and follow it.
   - {name}: {description}
   ···

Under this prompt the model reads a skill on 2 of the 175 tasks that call for one. The listing itself
serves the model well enough, since forcing its first action to read the one skill it picks from that
listing raises the score to .834. The failure sits in the unprompted decision to consult a skill at
all, a habit that models acquire in training for a particular harness. Even the frontier models of
Table 1, post-trained amid the skills ecosystem, swing by up to 38 points in trigger rate between the
two harnesses the benchmark measures (Han et al., 2026). Qwen3-32B predates that ecosystem
altogether (Yang et al., 2025; Anthropic, 2025), so nothing in its training rewards pausing mid-task
to read installed documentation. Gavel supplies the trigger from outside the model’s habits, and the
same backbone reaches .909.




                                                    33
                                          GAVEL: The Router Within

J. The cost of routing
We price what one session spends on skill routing. Let the session make 𝑇 model calls, let the library
hold 𝑛 skills, and let the gate fire 𝑚 times, where each firing triggers one Gavel attempt to find a
suitable skill for the current state. A skill carries roughly 100 tokens of metadata and a 1,895-token
body, the mean over 40,285 publicly listed skills (Ling et al., 2026); a query carries 239 tokens, the
mean over the SkillRet test set. Prices are GPT-5.6 Sol’s official rates2 . Neither router decodes extra
tokens, and both inject the chosen body after routing, so those costs cancel. Budgeting the injected
bodies themselves is a separate problem (Chen et al., 2026b).
The gate and the glance read hidden states the rollout computes anyway, and the key bank is built
offline once per library, so Gavel pays only for verdicts. Under the pruning margin of Section 4.1 a
firing runs nine verdict forwards, each prefilling one candidate’s metadata and body followed by the
query:
                    𝐶Gavel = 𝑚 × 9 × (100 + 1,895 + 239) × $4/106 ≈ $0.080 𝑚.
The bill is independent of 𝑛 and 𝑇 , and it is paid off-path, since the forwards are batched prefills
that never enter the rollout’s context. Progressive disclosure keeps its 100𝑛-token metadata menu in
the prompt prefix. The serving API is stateless, so every one of the 𝑇 calls re-sends the context, and
“all previous input tokens . . . are billed as input tokens” each time (OpenAI, 2026b). The menu is
therefore written to the prompt cache once and read back at the cached rate on the other 𝑇 − 1 calls:

                      𝐶PD = 100𝑛 × $5 + $0.40 (𝑇 − 1) /106 ≈ $4 × 10 −5 𝑛𝑇 .
                                                           


At realistic scales both bills are small and close. Three firings cost $0.24, and a hundred-skill menu
over fifty calls costs $0.25. In general, Gavel is the cheaper router once 𝑛 exceeds roughly 2,000 𝑚/𝑇 .
Latency follows the same shape. The gate reads a state the rollout has already computed, and the
glance is one matrix multiply of the projected query tokens against the bank, milliseconds on a GPU.
The wait comes from the verdict, whose nine prefills of about 2.2K tokens each run as one batch
and take on the order of half a second per firing on a modern serving stack, less once the per-skill
prefixes are KV-cached. That pause is paid once per firing. Progressive disclosure adds no separate
stage, but every decoded token of the session attends over the 100𝑛 menu positions. The prompt
cache spares their recompute but not the attention over them at every step.
The menu’s real cost is the window it occupies. It holds 100𝑛 tokens of the model’s finite context
for the whole session, and metadata held in front of every call disperses the model’s attention and
degrades its performance on the task itself (Liu et al., 2024; Modarressi et al., 2025). A verdict
forward never enters that window, since the nine prefills run off-path. Their skill prefix is also
query-independent, so a serving stack can cache it per skill and pay fresh input only for the live
query.




   2 https://platform.openai.com/docs/pricing, August 2026: $4.00 per million input tokens, $0.40 per million

cached reads, $5.00 per million cache writes. We ignore the long-context surcharge on requests beyond 272K input tokens.


                                                          34
                                      GAVEL: The Router Within

K. Discussion
The gate. The gate of Section 4.4 is a linear classifier over two read-outs the rollout already produces,
namely the glance scores that the context has accumulated over the library and the final-layer state
at the current position. It fires once it stays on for two consecutive tokens. We trained it once on
SkillTraj and did not engineer it further, since the question Section 4.4 asks is whether the routing
signal survives a live rollout, not how precisely a call can be timed. Two designs would time it better.
A sequence model over the history of glance scores would watch the need build up across positions
instead of judging each one alone, and a backbone fine-tuned to emit a dedicated skill-call token
would fold the decision into decoding itself. Neither changes the glance or the verdict, since the gate
only decides when they run, and we leave both to future work.

Routing behind a cloud API. Our experiments run the backbone locally, while many agents call it
through a hosted API. Gavel moves there by letting the provider host the router. The two projections
are trained once per model on a corpus of task–skill pairs with a contrastive loss, and shipped with
the model the way a tokenizer is. A client uploads its skills, and the provider builds the compressed
bank from them in one forward pass each, as it would write a prompt cache. On each call the glance
runs inside the prefill the provider already performs, reading the hidden states beside the KV cache
it keeps for those tokens. The verdict then prefills the shortlisted skills off-path, with each skill prefix
served from the prompt cache. The response carries the chosen skill, or nothing when the verdict
abstains, and the gate runs in the same place from the same states. Nothing crosses the API beyond
the skills at installation and the routing decision on each call.




                                                    35

