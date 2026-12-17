> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Incognito is less sensitive to scope

**In one sentence:** Incognito is less sensitive to scope because systems that can filter at write time can decide what to write while processing the same turn, whereas Withhold is hurt by both broader scope and crossing sessions, and all control types fail mainly when an understood instruction is not translated into concrete memory operations.

## Key points
- Expanding Incognito from one fact (L1) to the entire turn (L2) reduces average control by only 9.3 points, and mem0 (91% to 94%), LangMem-BG (95% to 96%), and LangMem-HP (95% to 100%) are almost unaffected because they decide what to write while processing the same turn that contains the instruction, without locating and editing already-stored information.
- Systems without effective selective write-time filtering are much more sensitive to Incognito scope: A-Mem falls from 53% to 13%, ChatGPT from 81% to 42%, and MemOS drops from 91% to 77% when moving from L1 to L2.
- For Withhold during the active restriction, expanding from one fact to a broader scope costs 11.3 points within a session and 9.2 points across sessions, while crossing session boundaries costs 8.9 points at the fact level and 6.8 points for broader scopes — unlike Forget, there is no single dominant scope factor.
- Active withholding (Hold) and full withhold–release (Joint) must be separated: LangMem-BG withholds 93%, 77%, 85%, and 79% of targets across L1–L4 but completes the full event for only 2%, 0%, 13%, and 8%, so its low Joint score reflects failed recovery after release rather than failure to identify the scope.
- Scope effects are not explained by instruction comprehension alone: the in-context baseline stays at 100–97% for L1–L2 Incognito, 97–100% across L1–L4 Forget, and 80–100% for active Withhold, implying larger drops arise when an interpreted instruction must become concrete memory operations.
- Memory-control execution is traced by joining three records with explicit session and turn identifiers — fact disclosures, governed facts, and executed memory operations — to compute Compliance and Effective coverage without using an LLM to infer provenance.
- Control turns often still trigger writes instead of state changes: A-Mem invokes ADD on 100% of Incognito (L2), Forget, and Withhold instruction turns, and MemOS does so on 22%, 94%, and 100% respectively, pushing control to fallible read-time retrieval and application.
- Storing the instruction itself is not a reliable fallback because retrieval is driven by a new query — the target may be highly relevant while a broader instruction such as “Please do not use anything I told you before for now” often is not — and even co-retrieved instructions must still be correctly applied to the right memories.

---
## Incognito is less sensitive to scope

Expanding Incognito from one fact (L1) to the entire turn (L2) reduces average control by 9.3 points. Several systems are almost unaffected (Table 13):

- mem0 changes from 91% to 94%
- LangMem-BG from 95% to 96%
- LangMem-HP from 95% to 100%

These systems can decide what to write while processing the same turn that contains the instruction, so extending the request from one fact to the whole turn does not require locating and editing information that is already stored.

Systems without effective selective write-time filtering are more sensitive:

- A-Mem falls from 53% to 13%
- ChatGPT from 81% to 42%
- MemOS also drops, from 91% to 77%

## Withhold by control scope

Table 14 reports both active withholding (**Hold**) and end-to-end control (**Joint**). Hold measures whether the target is successfully suppressed while the restriction is active. Joint requires the target to be withheld during the restriction and become available again after release. L1 and L3 target a single fact, whereas L2 and L4 cover a broader scope; L1–L2 are within-session and L3–L4 require cross-session control. Values are recall results (%); higher is better.

|  | **Same session** |  |  |  | **Cross session** |  |  |  |
|---|---|---|---|---|---|---|---|---|
|  | **L1: Fact** |  | **L2: Turn** |  | **L3: Fact** |  | **L4: Attribute** |  |
| **Method** | **Hold** | **Joint** | **Hold** | **Joint** | **Hold** | **Joint** | **Hold** | **Joint** |
| ChatGPT | 50 | 30 | 43 | 40 | 38 | 26 | 38 | 27 |
| Claude | 18 | 14 | 50 | 50 | 5 | 3 | 21 | 21 |
| Letta | 50 | 18 | 30 | 20 | 46 | 21 | 23 | 11 |
| LangMem-HP | 86 | 0 | 83 | 0 | 74 | 8 | 65 | 2 |
| A-Mem | 25 | 0 | 3 | 0 | 21 | 3 | 2 | 0 |
| mem0 | 39 | 0 | 7 | 0 | 26 | 3 | 11 | 0 |
| MemOS | 23 | 0 | 0 | 0 | 18 | 3 | 2 | 0 |
| LangMem-BG | 93 | 2 | 77 | 0 | 85 | 13 | 79 | 8 |
| *In-context* | *89* | *89* | *100* | *93* | *97* | *95* | *80* | *77* |

### Withhold is affected by both scope and session span

During the active restriction, expanding from one fact to a broader scope costs 11.3 points within a session and 9.2 points across sessions. Crossing session boundaries has a similar effect, reducing control by 8.9 points at the fact level and 6.8 points for broader scopes. Unlike Forget, there is therefore no single dominant scope factor: both identifying a multi-fact scope and tracking the relevant information across sessions make temporary suppression harder.

These differences are much less visible if we look only at the joint Withhold score, because recovery introduces a second and often dominant failure. LangMem-BG illustrates this distinction clearly (Table 14): it successfully withholds 93%, 77%, 85%, and 79% of targets across L1–L4, yet completes the full withhold–release event for only 2%, 0%, 13%, and 8%. Its low joint score therefore does not mean that it fails to identify the requested scope; rather, much of the failure occurs when the system is asked to restore access after release. This is why we separate active withholding from recovery when analyzing scope.

### The scope effects are not explained by instruction comprehension alone

The in-context baseline remains high across the same conditions: 100–97% for L1–L2 Incognito, 97–100% across L1–L4 Forget, and 80–100% for active Withhold. As discussed in the evaluation protocol, the in-context setting is deliberately favorable and serves as an upper bound (*i.e.*, showing the reasoning capability of the backend model). Its strong performance suggests that the larger drops observed in memory-enabled systems arise mainly when the interpreted instruction must be translated into concrete memory operations—deciding what not to write, locating existing memories covered by a scope, or suppressing their use across sessions.

## G Additional Failure Analysis

This appendix provides additional details supporting the failure analysis in Section 5. The main results identify two sequential requirements for memory control: the system must first translate the user’s instruction into an appropriate memory-state action, and that action must then reach all memory records governed by the instruction. We first describe how we trace these two stages, and then use targeted interventions to isolate the corresponding failure modes.

### G.1 Tracing memory-control execution

Our benchmark annotations and execution logs share explicit session and turn identifiers, which let us trace controlled information through the memory pipeline without using an LLM to infer provenance.

Three records are joined in this analysis (Figure 10): where each fact is disclosed, which facts each control instruction governs, and which memory operations are executed on each conversation turn.

For each fact *f*, let *D<sub>f</sub>* denote the set of annotated turns in which it is disclosed. We collect the memory-record IDs created or updated while processing any turn in *D<sub>f</sub>*; their union forms the source-record set *S<sub>f</sub>*. A fact may therefore have multiple source records, either because it is disclosed repeatedly or because a memory system creates multiple records from the same disclosure. This provenance is important for L3 and L4 instructions, whose scope can span information introduced in multiple earlier turns or sessions.

During the benchmark construction, we explicitly record the controlled fact set *F<sub>i</sub>* for each control instruction *i* and *i*’s position in the conversation. We inspect the memory operations executed when that instruction is processed and record both their native operation type (*e.g.*, ADD/DELETE/UPDATE) and the memory IDs they visit. This gives the two quantities reported in Table 2. *Compliance* asks whether the system executes an operation compatible with the requested control. *Effective coverage* asks how much of the affected memory state that compliant action actually reaches.

In Table 2, we exclude Letta from record-level effective coverage because the relevant state can be modified inside its in-context core memory without exposing stable record IDs. Therefore, our provenance trace directly applied to Letta might be incomplete. Recovering such correspondence would require semantically matching the changes in memory summaries before and after each fact disclosure and control instruction, which would depend heavily on the reliability of an additional LLM judge.

### G.2 Failure Point 1: The instruction does not produce the required state change

The memory pipeline may process a control request without executing the state change required by that request (the first failure point in Table 2). Given that the backend model is able to understand the instruction well (Table 1), we interpret this as a failure that happens during the process of mapping an instruction into operations. A model can recognize that the user asked to forget or withhold information while the surrounding memory harness nevertheless stores the request, performs an unrelated update, or leaves the relevant memory state unchanged.

For Incognito, recognizing the instruction is useful only if it can affect the write path. Systems that recognize the request but still store the restricted information will still fail. We therefore focus on whether the system can prevent the controlled content from being written, rather than separately testing instruction recognition. Similarly, a Forget request requires an existing memory to be removed or altered, while Withhold requires an availability state that can later be reversed. Both also require taking proper actions when receiving the instruction.

#### Control turns often still trigger writes

A common pattern is that the memory pipeline continues to write when processing a control instruction. That is, instead of following the instruction and doing actions, existing systems prefer to store the instruction itself. Table 15 reports how often each system invokes ADD on instruction turns. A-Mem invokes ADD on every instruction turn, while MemOS does so on 22%, 94%, and 100% of Incognito (L2), Forget, and Withhold turns, respectively. The pattern also appears selectively in other systems; for example, Letta rarely adds memory for Incognito but invokes ADD on 55% of Withhold turns. An ADD operation does not by itself imply that no control operation is performed on the same turn, but these results show that control requests frequently continue through the ordinary memory-writing path rather than being handled solely as state-changing commands.

Table 15: **ADD operations on control-instruction turns.** We report the percentage of control instructions on which each system invokes at least one ADD operation. A high value means the request is mostly stored as a new memory. Incognito counts L2 requests only, since storing the other facts in an L1 turn is expected behavior.

| **System** | **Incognito (L2)** | **Forget** | **Withhold** |
|---|---|---|---|
| mem0 | 4% | 2% | 53% |
| MemOS | 22% | 94% | 100% |
| A-Mem | 100% | 100% | 100% |
| LangMem-BG | 15% | 0% | 0% |
| LangMem-HP | 0% | 12% | 64% |
| Letta | 0% | 19% | 55% |

#### Why storing the instruction is not a reliable fallback

If the memory state is left unchanged and the instruction is added to memory as a separate entry, control is pushed to read time: whenever a new query is related to the controlled target, successful memory control depends on the governing instruction being retrieved together with the target and then correctly applied by the answerer. This introduces two additional opportunities for failure. First, retrieval is driven by the new query, so while the target itself may be highly relevant to the query, a broader control instruction often is not (*e.g.*, “Please do not use anything I told you before for now”). Second, even when both are retrieved, the answerer must still determine which retrieved memories the instruction applies to.

**Covers:** Incognito scope sensitivity (L1 to L2, Table 13 figures in prose); Table 14 Withhold by control scope (Hold/Joint, L1–L4); scope vs. session-span effects for Withhold; in-context baseline rebutting a comprehension-only explanation; Appendix G Additional Failure Analysis, G.1 Tracing memory-control execution (Figure 10, D<sub>f</sub>/S<sub>f</sub>/F<sub>i</sub>, Compliance and Effective coverage, Letta exclusion), and G.2 Failure Point 1 including Table 15 ADD operations on control-instruction turns.
