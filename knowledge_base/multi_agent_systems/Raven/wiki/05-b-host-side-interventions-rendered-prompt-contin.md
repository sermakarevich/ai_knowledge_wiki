> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Host-Side Interventions, Memory Flow and Shared Group Memory

**In one sentence:** When a node fails the judge, the Host Agent resolves it (continue, abandon, replan) and answers worker questions from conversation and memory where safe, while file-backed node records, cross-graph reuse and a host-brokered shared group memory move artifacts and experience between agents without bloating prompts.

## Key points
- A failed judge verdict suspends the node and sends the host an exception report naming the node, agent, task, verdict category, missing condition, evidence, blocked dependents, remaining attempts, decision deadline, and ready-to-use resolution calls.
- The host has three resolutions: continue with a message, abandon (fails the node and skips dependents), or replan (validates a successor graph, starts it under a new run identifier linked to the old run). A report with no decision before its deadline fails the node.
- Continuation differs by agent type: a stateful instance receives the message alone; a stateless agent receives its original prompt, its previous result, and the message. Extra attempts are bounded.
- Worker clarification requests are first answered by an independent model call using the host conversation, earlier session answers, and EverOS memories. It answers only if the user stated the answer or a recalled preference determines it uniquely, and never answers approval requests (pushing, deleting, sending, paying).
- Algorithm 1 (host-mediated graph execution) runs admission checks, optional user confirmation, then loops: propagate failures, compute ready nodes, dispatch, judge, commit or suspend, release slot and schedule memory recording independently.
- Artifacts and memory travel on two paths: artifact completion releases dependencies, while memory recording is asynchronous. Prompts, outputs and transcripts are written to files; successors read them on demand, and a path block (Eq. 32) advertises ancestors' memory records.
- Node identifiers are unique per conversation and share one registry, so later graphs can reference completed nodes' outputs and continue instance handles without re-executing.
- Shared group memory uses three record types (round summary, per-agent verdicts, outcome entry) over owner-partitioned EverOS libraries; the host is the sole broker, personal user memory is excluded from workers, and verdict targets cannot be chosen by generated text.

---

## Exception resolution
- Figure 5: (a) a node runs once all predecessors completed and settled; output and errors both reach the judge; a failed verdict suspends the node when continuations remain; memory recording is asynchronous. (b) The judge reads rendered prompt, output and transcript tail; a negative verdict becomes an exception report.
- Continuation returns the node to pending with the message attached; it retains the run and completed artifacts.
- Replanning: unfinished nodes of the old run are skipped, cancelled, or marked failed as superseded; its completed nodes stay available by reference. "Recovery therefore changes the executable plan without overwriting earlier execution records."

## Clarification requests
- Agents connected through ACP can raise questions while running. Forwarding all to the user would interrupt for details the conversation already contains.
- Unanswered and partly answered questions go to the user, annotated with what the host knows. Questions enter the call as untrusted data, "preserving the distinction between a worker's request and user authorization."
- "Requests to approve an action always reach the user."

## Algorithm 1: host-mediated graph execution
1. Apply Table 1 admission checks; on first failure return the error and a pointer to the orchestration guide, running nothing.
2. If confirmation is requested, get approval; reserve identifiers, persist graph, treat admitted earlier-session dependencies as completed.
3. While runnable, running or suspended work remains: (a) propagate terminal failures and apply host decisions; (b) compute Ready (Eq. 31), group shared instances; (c) when a slot is free, assemble input (Eqs. 30, 34), persist prompt, invoke backend, route clarifications to host autofill; (d) persist output and transcript, get verdict, commit or suspend/fail; (e) release slot and schedule memory recording independently.
4. Return the run report to the Host Agent for final synthesis.

## Run report and final synthesis
- The report gives counts of completed, failed, cancelled, skipped nodes and the run directory; each node's status, instance handle, output file and error. Only terminal outputs (completed nodes without dependents) appear in full, up to a length cap.
- Foreground calls return an exception report as soon as a node suspends; background calls return a run identifier and later deliver progress, exception and completion messages. Reports quoting node output are marked untrusted.
- Substantive final reasoning is an execution operation (a host-policy call with its own contract and cost); merely delivering artifacts incurs serialization and delivery costs.

## Resource accounting
The executor is event-driven with no universal wall-clock limit; backends, continuation policies, deadlines and the evaluation protocol supply limits. "Structural scheduling does not establish a cost advantage by itself"; planning, verification, retries, clarification and handoffs must be counted.

## 3.3 Multi-agent memory flow
- **Two paths:** artifact y_v (immediate output) vs memory record (distilled by a memory backend). Artifact completion releases dependencies; memory is asynchronous.
- **File-backed node records (Figure 6a):** the rendered prompt is written before dispatch, output on return, transcript before the judge reads it. Continued nodes keep numbered copies per attempt. Files avoid repeating long artifacts and avoid paraphrase.
- **Memory reads:** for a memory-enabled worker, the host reads the session twice: episodes (user track) and cases (agent track), by session identifier, without relevance ranking, no profiles or skills. If the source is the worker's backend, the host does not write; if a captured trace, the host stores it in its own backend with explicit session identity, marked final.
- **Dependency-scoped propagation (Eq. 32):** Paths_v = {MemPath(u) : u ∈ Anc_G^r(v)}; the base input is x_v^base = x_v^task ++ PathBlock_v. Backends without local-file access get no path block.
- **Cross-graph reuse (Figure 6b):** later graphs depend on or read earlier completed nodes; admission verifies completion with a recorded output (failed, skipped, cancelled or running nodes cannot be used). Instance handles persist, continuing the same session. Repeating work requires a fresh identifier.
- **Boundary:** across sessions, task-aware retrieval uses default application/project scope (Section 5.3); cases can feed skill extraction (Section 6.3). The effect on final-task success "requires evaluation beyond graph agreement."

## 3.4 Shared group memory
- A round is a finished graph run or a single delegation (a one-node graph). Records: deterministic round summary and outcome entry (host's shared library), and per-agent verdicts (assessed agents' libraries).
- **Ownership:** L_user (profile, episodes); L_host (separate owner derived from user id); L_a using worker owner own(a) for a in A_map. Instances sharing an owner share a library; unmapped agents get no prefetch or verdicts.
- **Figure 7:** dispatch prefetch combines shared experience (cap k_group) with recent assessments from a provenance ledger (cap k_verdict). Assessment has two phases: a close verdict after execution and a feedback verdict on the next user turn; attribution is extracted from the host reply and hidden from the user-visible response and session log.

Table 2: access within the group memory layer (host performs all retrievals and deposits)

| Actor | L_host | L_user | Agent libraries |
|---|---|---|---|
| Host | read, write | none | read and write every mapped library |
| Mapped worker | read via prefetch | none | its own verdicts via prefetch |
| Unmapped agent | none | none | none |

- Verdict targets come from the configured owner map and are restricted to agents dispatched in the round; generated assessment text cannot select a target owner.
- **Recall before orchestration:** Q = {L_host} ∪ {L_a : a ∈ A_map}; host receives g_orch = Fence(B_orch Merge(Top_kgroup(L, x_in))_{L∈Q}) (Eq. 33; chunk ends here).

**Covers:** Figure 5 caption through Section 3.4 (exception resolution, clarification, Algorithm 1, run report, resource accounting, Section 3.3 memory flow, Section 3.4 shared group memory up to Eq. 33), pages 17–21.
