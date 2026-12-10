> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Archived Source State (St) and Memory Formalism

**In one sentence:** SOMEM keeps immutable archived Source records in St plus agent-maintained Topic documents (Tt) and Core (Ct), formalizes each paragraph as an addressable memory unit with evidence annotations, and derives Graph, Timeline, and Recent views plus read-only retrieval operations for answering.

## Key points

- St holds archived Source records that stay immutable at write time, while Tt is the agent-maintained Topic document collection and Core (Ct ∈ Tt) is a size-bounded Markdown file placed in the initial context of every query.
- Each paragraph is a memory unit `ui = (bi, ci, Ei, Li)` with stable id `bi`, text `ci`, evidence set `Ei`, and links `Li`; each annotation is `(sij, τij, Rij)` tying statement span `sij` to event time `τij` and Source references `Rij`.
- Event times preserve Source precision as year, month, or day, and Markdown rendering uses a footnote marker after the statement, a definition with time plus source links, and a trailing paragraph identifier.
- Organization edits are staged before acceptance: the runtime checks Source immutability, document structure, and resolution of evidence references and links, then installs accepted edits and rebuilds derived views while rejected edits preserve prior state.
- Derived views are `Gt = Graph(Tt)`, `Lt = Timeline(Tt)`, `Rt = RecentK(Tt)`: Graph parses references `bj ∈ Li` into outgoing/backlink Relations index, Timeline groups statements by `τij` into `timeline/YYYY.md`, `timeline/YYYY/MM.md`, `timeline/YYYY/MM/DD.md` files, and RecentK selects the K most recently created units.
- Retrieval is read-only `F = {Search, List, Read}` with BM25 or dense search plus optional path/date-range filters, file listing/reading with line ranges, and per-question memory `Mt = (St, Tt, Ct, Gt, Lt, Rt)` with answer `y = Agent(q; Mt, F)`.
- Evaluation setup compares full memory-method configurations on LoCoMo (SH/MH/OD/TR), LongMemEval-S (KU/MS/SSA/SSP/SSU/TR), and BEAM-100K (ten — cut off in chunk).

---

## Source, Topic, and Core organization

**Covers:** chunk secs.: St / Tt / Ct organization and organization pass

- St contains the archived Source records.
- Tt is the Topic document collection; Core, denoted `Ct ∈ Tt`, is a size-bounded Markdown file within this collection.
- The agent promotes long-term preferences, standing requirements, and frequently needed background from Topic documents into Core; Core is placed in the initial context of every query.
- The agent reads relevant Source records and existing documents to decide what to retain and where it belongs; it can create or revise paragraphs and documents, adjust headings, split broad topics, and regroup related information.
- The agent determines each Markdown document's topic and internal structure; within each document it uses headings for subtopics, groups related information into paragraphs, and links specific paragraphs across documents through references.
- Figure 2 (described in chunk) shows two employment events in a single Topic paragraph, each with its own time annotation and Source references, plus a link to a specific paragraph in the related project document.
- Edits are staged before acceptance; the runtime checks Source immutability, document structure, and resolution of evidence references and links, then installs accepted edits and rebuilds derived views; rejected edits preserve the prior memory state.
- Periodic organization revisits changed Topic files, plus an optional final pass reorganizes the complete Topic collection.

Verbatim:

> "Here, St contains the archived Source records"

> "Tt is the Topic document collection. Core, denoted by Ct ∈ Tt, is a size-bounded Markdown file within this collection."

> "Edits are staged before acceptance."

## Memory unit and evidence annotation (Eq. 2)

**Covers:** chunk eq. (2): `ui` / `Ei` formalism

Exact formalism:

```text
ui = (bi, ci, Ei, Li),   (2)
Ei = {(sij, τij, Rij)}ni_{j=1}.
```

- `bi` is a stable paragraph identifier, `ci` is the paragraph text, and `Li` contains the identifiers of referenced memory units.
- Each of the `ni` annotations associates a statement span `sij` in `ci` with an event time `τij` and supporting references `Rij` to Source records in St.
- In Markdown, a footnote marker follows the corresponding statement; its definition records the time and source links, and a trailing paragraph identifier makes the unit addressable from other documents.
- Event times preserve the temporal precision of the supporting Source records: year, month, or day.
- A paragraph is a memory unit.

## Automatic Memory View Derivation (Eq. 3)

**Covers:** chunk §2.2 with Eq. (3): Graph / Timeline / Recent

Exact formalism:

```text
Gt = Graph(Tt),
Lt = Timeline(Tt),   (3)
Rt = RecentK(Tt).
```

- Motivation stated: questions may access memory by relation, time, or recency, which a single topical organization does not directly support, but maintaining a separate representation per access pattern requires propagating every revision and increases update overhead.
- In SOMEM the runtime derives access views from agent-maintained Topic documents using paragraph references, event times, and creation order, without requiring the model to write each representation separately.
- Graph: each Topic memory unit is a node identified by `bi`; a reference `bj ∈ Li` defines a directed edge from unit `i` to unit `j`; the system parses these into a Relations index with outgoing links and backlinks; no separate relation-extraction step.
- Timeline: for each evidence annotation, the system groups statement `sij` into a Markdown file by event time `τij`, retaining Source references `Rij`; paths preserve precision (`timeline/YYYY.md`, `timeline/YYYY/MM.md`, `timeline/YYYY/MM/DD.md`); each file starts with a level-one heading for the time, then event entries each with statement, reference to original Topic paragraph, and supporting Source message references.
- Recent: the system records creation order of each memory unit; `RecentK` selects the K most recently created units from Topic, retaining paragraph content, Topic location, and source references; it updates automatically with writes and is included in the initial context of each query.

Verbatim:

> "Here, Gt, Lt, and Rt denote Graph, Timeline, and Recent, respectively."

> "These operations construct the views without requiring the model to write each representation separately."

> "Graph thus uses the existing Topic structure without a separate relation extraction step."

## Multi-View Memory Retrieval (Eq. 4)

**Covers:** chunk §2.3 with Eq. (4): `F` and `Mt` / answering

Exact formalism:

```text
F = {Search, List, Read}.
Mt = (St, Tt, Ct, Gt, Lt, Rt),   (4)
y = Agent(q; Mt, F).
```

- Rationale stated: relevant evidence depends on the question — a topic match may miss temporal constraints while a compact fact may omit needed context — and such evidence is often identified only after related memory has been read, so a single retrieval before answering may be insufficient.
- Content search: Topic and Source passages via BM25 lexical matching or dense semantic search, mode chosen per query; optional path and date-range filters; each result gives passage plus location for surrounding-context inspection.
- Document and view access: file-listing and reading locate documents and inspect contents including selected line ranges; agent can inspect Topic sections, read Timeline files for relevant dates, or consult Graph links and backlinks; Source references in Topic and Timeline allow checking statements against original interactions; operations can be combined per question with no prescribed retrieval sequence.
- Given question `q`, the agent receives Core, Recent, and a file inventory as initial memory context; the question date is also provided when available; it uses tools to retrieve relevant memory and generate an evidence-supported answer.
- `Mt` comprises the documents and views constructed above, `F` denotes available read-only access operations, and `y` is the generated answer; documents and views remain available for further inspection through the same tool interface.

## Experiments setup start

**Covers:** chunk §3–§3.1 opening (datasets line, cut off mid-sentence)

- §3 compares memory methods in full configurations on LoCoMo, BEAM-100K, and LongMemEval-S, then examines component ablations, cross-model memory reuse, and Reader effort.
- §3.1 datasets: LoCoMo tests single-hop (SH), multi-hop (MH), open-domain (OD), and temporal (TR) reasoning over multi-session histories; LongMemEval-S covers knowledge update (KU), multi-session reasoning (MS), single-session assistant (SSA), preference (SSP), and user (SSU) information, and temporal reasoning (TR); BEAM-100K covers ten — sentence truncated in chunk.

**Covers:** §2–§3.1 opening; plan Covers archived-source state formalism (St) for stored interactions
