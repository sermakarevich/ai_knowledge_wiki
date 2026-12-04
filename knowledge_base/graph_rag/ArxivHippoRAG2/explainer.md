> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# From RAG to Memory: Non-Parametric Continual Learning for Large Language Models — In Plain Language
Think of this paper as an answer to one question: how can an AI assistant
keep learning new things without forgetting old ones, the way human memory does?
## What is this about?
Large language models learn by baking knowledge into their weights.
That is called parametric knowledge. Adding new facts this way is expensive,
incomplete, and it can wipe out older knowledge (catastrophic forgetting).
The common workaround is RAG (retrieval-augmented generation): store documents
outside the model and fetch the relevant ones at question time. Nothing inside
the model changes, so new knowledge is available immediately.
The paper argues that plain RAG is still a poor copy of human long-term memory.
Human memory does three things well: it remembers simple facts ("What is the
capital of France?"), makes sense of long messy stories (a whole novel), and
connects distant clues across documents ("A was born in B, and B is in county C").
Plain RAG, which matches a question to passages by embedding similarity alone,
is good at the first job but weak at the other two.
Earlier fixes added structure — summaries or knowledge graphs — to help with
stories and multi-hop links. But those fixes made simple factual recall worse,
often well below plain RAG. So no method was good at all three at once.
The paper proposes HippoRAG 2, meant to be good at all three: facts, stories,
and connections. It builds on HippoRAG's graph plus Personalized PageRank (PPR),
adding deeper passage integration and smarter language-model use during search.
The headline claim is about a 7% gain on connection-heavy (associative) tasks
over a strong embedding model, with no loss on the rest.
## Why does it matter?
Retraining a big model every time the world changes is slow and costly. Editing
a few weights by hand is cheap but too local — related facts do not get updated
with it. For real assistants (lawyers tracking new laws, researchers tracking
new results, support bots tracking new docs), RAG is already the practical way
to stay current. So improving RAG means improving continual learning itself.
What matters here is robustness. The paper's message is: do not judge a memory
system on one kind of question only. A method that shines on novels but fails on
simple facts is not a general memory, and one that cannot chain two clues will
fail exactly where assistants are most useful.
The evaluation therefore tests all three abilities side by side: simple QA
(NaturalQuestions, PopQA) for factual memory, multi-hop QA (MuSiQue,
2WikiMultihopQA, HotpotQA, LV-Eval) for associativity, and novel-length QA
(NarrativeQA) for sense-making. HippoRAG 2 is presented as the first
structure-based method here that beats the strongest plain-embedding baseline
(NV-Embed-v2) on average instead of trading one ability for another.
## How does it work?
There are two phases: build the memory once (offline), then search it per
question (online). Picture a library with both an index-card catalog and the
full books on the shelves.
**Step 1 — Build an open knowledge graph (offline).** For each passage, a
language model extracts simple facts as triples, like ("Erik Hort", "born in",
"Montebello"). This is OpenIE: no fixed list of allowed relations. Subjects and
objects become phrase nodes, relations become edges. An embedding model compares
phrases and links near-duplicates with synonym edges, so "NY" and "New York"
connect across documents. Crucially, HippoRAG 2 also keeps every passage as a
passage node, linked with a "contains" edge to each phrase from it. The result
holds both short concepts (easy to match) and full context (rich but bulky).
**Step 2 — Search with the whole question, then filter (online).** Older
HippoRAG pulled just named entities from the question ("Erik Hort") and matched
those to the graph — concept-only, throwing away the rest of the question. HippoRAG 2
instead matches the entire question against whole triples (query-to-triple),
because a triple keeps the relationship, not just the name. Then the language
model acts as recognition memory: it keeps at most a few candidate triples that
truly matter and drops the rest. Survivors (up to 5 phrase nodes plus passage
nodes) become starting points (seed nodes) for the graph walk.
**Step 3 — Spread activation with Personalized PageRank.** PPR walks the graph
from the seeds along relation, synonym, and passage edges, giving more weight to
neighborhoods near the seeds. Passages are ranked by landed weight; the top 5 go
to the answer reader. If no triples survive, the system falls back to plain
embedding retrieval. Example: "What county is Erik Hort's birthplace part of?"
surfaces Montebello in the triple step, then ranks the Montebello passage
(Rockland County) at the top.
Reported results: best average QA score, about +9.5% F1 on 2Wiki and +3.1% on
LV-Eval over NV-Embed-v2, plus retrieval gains like +5.0% Recall@5 on MuSiQue
and +13.9% on 2Wiki. Gains hold across retrievers and readers, and indexing
stays far cheaper than heavier graph systems like GraphRAG and LightRAG.
## Where can this be used?
- Evergreen assistants: company docs, legal codes, or guidelines that change
  often — just add documents, no retraining needed.
- Research helpers: chain methods and results across many papers without
  hand-built schemas, since OpenIE accepts any relation.
- Long-document QA: manuals, contracts, or novels needing a whole-chapter
  picture rather than one paragraph.
- Multi-hop support bots: two-step "which county / policy applies given this
  birthplace / version" questions.
- Production RAG upgrades: reuses standard retrievers and readers tested here
  (Llama-3.3-70B-Instruct, NV-Embed-v2, GPT-4o-mini), so teams swap retrieval
  without changing everything. Note the operations lesson: as knowledge grows,
  simple-question accuracy holds up while multi-hop accuracy degrades for all
  methods — benchmark both.
## Conclusions & takeaways
- RAG wins as continual learning: new knowledge without touching weights,
  avoiding retraining cost and much forgetting.
- Plain vector RAG is a good fact-finder but a weak thinker: it struggles to
  connect distant clues or summarize long narratives.
- Prior structured RAG fixed one weakness by creating another: summarizers add
  noise hurting factual QA; entity-only graphs lose question context.
- HippoRAG 2's fix has three parts: keep passages alongside phrases, match the
  full question to triples, and let the model veto irrelevant triples first.
- Payoff claimed: top scores on factual, sense-making, and associative tests,
  robust to retriever/reader choice, at a fraction of GraphRAG-style cost.
- Honest weak spots: triple filtering and graph search still cause most errors,
  e.g. filtering empties the list or the right phrase is found yet its passage
  misses the top 5.
- Big picture: use the graph as a map that guides retrieval (not extra text to
  summarize), and RAG starts to look a little more like memory.
## Jargon decoder
| Term | What it means in plain language |
|---|---|
| RAG | Answering by first fetching helpful documents, then letting the model read them |
| Parametric vs. non-parametric | Built-in model weights vs. outside documents looked up at run time |
| Catastrophic forgetting | Learning new things wipes out old things in the same weights |
| OpenIE triple | Free-form mini-fact like (Erik Hort, born in, Montebello), no fixed schema |
| Phrase / passage node | Short concept card vs. full paragraph, both kept in the graph |
| Synonym edge | Link saying two phrases mean nearly the same thing across documents |
| Personalized PageRank (PPR) | Graph walk spreading weight from good starting points to related passages |
| Recognition memory | The model's second check: which candidates are truly relevant? |
| Recall@5 / F1 | Good passage in top 5? / answer overlap with the truth? |
| Continual learning | Staying correct as knowledge grows, without retraining from scratch |
