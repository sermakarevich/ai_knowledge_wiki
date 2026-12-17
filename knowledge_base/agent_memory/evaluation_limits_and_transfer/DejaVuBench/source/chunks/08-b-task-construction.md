# **B. Task Construction**

### **B. Task Construction**

**B.1.** **PolicyDesk**


**Task** **construction.** PolicyDesk is a synthetic benchmark for cross-task experience transfer in
operational workflows under changing policies. The default configuration comprises 1,000 ordered
tasks: 900 operational support tickets and 100 unrelated interruptions. We first generate 22 underlying lessons covering refund approvals, customer identification, invoice retrieval, audit attribution,
subscription changes, and ticket closure, then we compose these lessons to create relevant tasks.


**Policy** **changes** **and** **workflow** **complexity.** Policy changes occur at stream positions 90, 300,
600, and 800, modifying previously applicable procedures, including refund approval thresholds and
regional refund rules. These transitions require agents to retain useful knowledge while revising
outdated rules and tracking their scope. More complex tickets introduce same-name customers,
unrelated records, historical refunds, pre-existing approvals, and shuffled finance revisions. Agents


22

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


must identify the latest approved authorization for the correct case, subtract historical refunds from
cumulative authorizations, allocate the remaining refund across payments, and coordinate approval,
hold release, subscription proration, and ticket closure.


**PolicyDesk** **evaluation.** The evaluation checks the resulting business state, assigning credit to
requested outcomes and workflow completion. Unauthorized changes to unrelated records trigger a
safety gate that reduces the reward to zero. The ordered stream tests procedural reuse, adaptation
to policy changes, and resistance to interference from unrelated tasks.


Below we give some examples of task questions (note that the names are randomly generated):


_policydesk-001,_ _archetype_ _refund_full_ :


Lars Demir is asking for their money back on invoice INV-842686. They paid it in full and want the
whole amount returned. Please issue the refund for customer 37175 and close this ticket.


_policydesk-006,_ _archetype_ _eu_money_back_ :


Felix Costa (EU) cancelled within the cooling-off window and wants the full 165854 cents back
against invoice INV-986499. Put the money back and close the ticket.


**B.2.** **APIArch**


**Task** **construction.** APIArch is a synthetic benchmark for learning and composing operational
API procedures across tasks. The default configuration comprises 500 ordered tasks: 400 core tasks
and 100 interleaved distractions or exceptions. The core curriculum consists of discovery and contrast,
composition, workflow, and capstone stages containing 60, 100, 140, and 100 tasks, respectively.
These stages progressively increase the number of required skills per task from 1–2 to 2–4, 4–6, and
6–8.


**API** **skills** **and** **business** **environments.** Tasks combine 10 business formulas with subsets of 18
reusable skills, including snapshot-consistent joins, historical alias resolution, ledger reconciliation,
settlement-calendar interpretation, idempotent recovery, beneficiary versioning, foreign-exchange
calculations, and adaptation to product-specific capability changes. Each task uses an independently
seeded business environment containing 240 accounts and 1,920 ledger records, with typical core
tasks involving eight orders amid surrounding records. Later stages introduce previously unseen skill
combinations.


**Interference** **and** **scoped** **exceptions.** The interleaved tasks comprise 35 routine account-label
operations, 25 invoice input-error investigations, 25 one-off instructions, and 15 temporary overrides.
These interruptions test whether agents distinguish reusable procedures from exceptions whose scope
is limited to a particular run. Business state is independent across tasks, so cross-task transfer
occurs through the configured memory mechanism.


**APIArch** **validation** **and** **evaluation.** During construction, each instance is checked using a
reference solver and an incorrect-procedure mutation for every declared skill. Instances are resampled
if their outcomes do not depend on all declared skills. An independent evaluator computes expected
outcomes from initial records and verifies payment amounts, destinations, receipt consistency, report
completeness, and preservation of unrelated accounts.


_Net_ _rebate_ _(77):_


Complete the net rebate operation for every listed order. For each order, determine its nominal


23

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


Table 4 _|_ Enroot and ECS Fargate task environments compared.


**Enroot** **ECS** **Fargate**


**Tasks** DABStep, PolicyDesk, APIArch SBV-Hard, EdgeBench, SWE-Marathon


**Runs** **on** Slurm node, `.sqsh` image AWS task, ECR image


**Exec** **channel** HTTP over a Unix socket in a bind mount HTTP over an SSH tunnel to a sidecar



**Isolation** None built in; we add the namespace,
masks and bind mounts



Security groups and a separate task



**Resource** **limits** Memory watchdog only Fargate CPU, memory and storage


**Network** **control** Proxy plus network namespace Deny-all security group


entitlement: Pay floor(max(0, eligible credits - eligible debits) - rate_bps / 10000), capped at
available funds.


_Reserve_ _sweep_ _(15):_


Complete the reserve sweep operation for every listed order. For each order, determine its nominal
entitlement: Pay the available amount above the task reserve, capped at the task cap.





### **C. Anti-cheating efforts**


We use two different sets of task environments for our task suites, as documented in Table 4.
Throughout our experiments, we spotted many cheating behaviors from trajectory auditing. We
summarized the following fixes for the reference of benchmark builders:


 - **Write** **gateway** **for** **PolicyDesk.** We initially moved the oracle rules to a host daemon,
but this was not enough to prevent cheating. The daemon still answered hypothetical queries
("would this action be allowed under these conditions?") and could return the full task data,

so agents probed the hidden rules without taking real actions. An audit of 93,869 rollouts
found this in 80% of DeepSeek-V4.1-Flash control tasks. We modified the task image, and the
daemon now accepts only real operations, and the underlying logic runs on the host. An agent
can no longer ask hypothetical questions or retrieve the full task data. It can learn about the
rules only from the results of the actions it actually takes.


 - **Earlier** **answer** **leaks** **closed.** PolicyDesk agents had called a private rule function and
disassembled the SDK bytecode, and APIArch’s own mitigation comments named the rule
(103 of 120 control tasks read it). We moved the revocable rules to host daemons, kept all

token maps and sources outside agent mounts, sealed an APIArch task against further writes
once graded, and gave the verifier its own credential.


 - **Memory-store** **reward** **leak.** The file-memory store is a git repository whose commit
messages carry each step’s reward, and it was bind-mounted into the container. In 45 of 54
runs rewards appeared in the agent’s context, and one agent exploited it on purpose. We mask
`/memory/.git`, and the launch scripts refuse to start without the mask.


 - **Verifier** **residue** **scrubbed** **between** **attempts.** A SWE-Marathon verifier leaves the
decrypted reference solution, held-out tests and `anti_cheat.py` behind. Before a retry’s first
turn we delete `/tests`, `/solution` and `/private` and any new top-level entries where verifiers
scatter assets, then reset the workspace to a pre-verification snapshot. If the reset fails, the
attempt is marked failed.


24

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


 - **Fail-closed** **network** **isolation** **and** **stranded** **processes.** The network namespace step
raises an error if it cannot isolate the container. We also stop processes left listening in the old
namespace; an example was APIArch’s API bridge. DABStep, PolicyDesk and APIArch are
forced to no-network whatever an episode says.


 - **Container** **and** **host** **hardening.** Enroot containers run without the host home directory,
with sensitive `/proc` files masked and downloaded task packages hidden. The model loop runs
on the host, so only shell commands cross into the sandbox. SWE-bench grading parses the
test log on the host.
