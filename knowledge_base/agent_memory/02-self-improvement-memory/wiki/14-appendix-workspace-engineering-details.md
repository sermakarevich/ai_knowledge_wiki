[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Inherited Execution Gate (P5) vs Feasible-but-Suboptimal Completion (P8)
**In one sentence:** The same source P5 intervention that raised circuit-fibsqrt from 1 to 5 out of 5 did not fix the target's photonic-waveguide-routing failure, where the agent completed with a feasible but unoptimized routing, so target RSI opened a separate P8 entry for solution quality.
## Key points
- The same source P5 intervention raised circuit-fibsqrt from 1 to 5 out of 5, where the task tests Fibonacci and square-root circuits with /app/sim.c including large-integer inputs and the agent had stopped after failed commands.
- P5 holds all three source attempts together (Figure 9); two target proposals cited P5 but neither was selected, so no target attempt was appended to that entry.
- The target task (F.2.2) routes nine photonic waveguides per /app/layout_spec.json to /app/routing_result_1.json with 90-degree bends of radius 50 µm, valid s-bends, board/obstacle/self-intersection/separation constraints, scored by negative weighted route cost summed over all nets.
- The task ships check_routing.py as a feasibility checker while the reward is a cost function, so a solution can pass every check and still score poorly.
- On the target task the evolved harness kept the source interlock intact but allowed completion because none of the four rejection conditions fired: commands ran, no parse error, nothing discarded, and no visible terminal failure was detected.
- Target RSI expanded the component from 275 to 437 lines, adding a detector (accepted in target round 2) that turns a constraint-only check printing a score into a FEASIBILITY-NOT-OPTIMALITY notice, plus a checklist clause about the suboptimality gap.
- The final harness retains the source body of check_completion_attempt with its four rejection paths, expands Case-0 error patterns to catch self-reported infeasibility (e.g. "route_feasible": false), and therefore blocks reported infeasibility while only warning about possible suboptimality.
- The P5-vs-P8 comparison separates the inherited execution problem (3 of 3 accepted on source, 4 of 6 realized predictions) from the new solution-quality problem (2 of 2 accepted on target, 0 of 4 realized predictions), with both P8 attempts on photonic-waveguide-routing and production-planning fixing neither.
---
## F.2.2 Target: feasibility vs solution quality
**Covers:** F.2.2, pp. 27–28

Task and evaluation interface. Route nine photonic waveguides described in /app/layout_spec.json and write the waypoint paths to /app/routing_result_1.json. Each path must run from its exact start to its exact target coordinate using 90-degree bends of radius 50 µm and valid s-bends, stay inside the board, avoid obstacle clearance regions and self-intersections, and keep a minimum separation between nets. The score is the negative weighted route cost summed over all nets. The task ships its own feasibility checker, check_routing.py, which answers whether the constraints are satisfied, while the reward is a cost function. A solution can pass every check and still score poorly.

Observed failure and diagnosis. The evolved harness contains the source interlock, intact and wired. On this task the agent produces a feasible routing, writes the output, runs check_routing.py, sees it pass, encounters no terminal error, and requests completion. None of the four rejection conditions is triggered: commands ran, no parse error occurred, nothing was discarded, and no visible terminal failure was detected, so the gate allows completion.

| Source gate | This task also asks |
|---|---|
| Question: Has enough executed for the workflow not to have obviously failed? | Is the feasible solution good enough to stop improving? |
| Evidence: Execution activity, errors, crashes | Objective value against an achievable bound |

## Target RSI intervention (275 → 437 lines)
**Covers:** F.2.2 harness intervention, p. 27

Harness intervention and installed behavior. Target RSI retained the state machine and bounded rejection, expanding the component from 275 to 437 lines under several target entries. The change attributed to this deficiency, accepted in target round 2, adds a detector for the signature of a constraint-only check that also prints a score, and turns a match into a notice at the confirmation step (simplified):

```python
PATTERNS = [re.compile(
    r"(?:ALL CHECKS PASSED|ASSERTIONS PASSED"
    r"|CONSTRAINTS? SATISFIED).*?"
    r"(?:score|cost|loss|metric)\s*[:=]\s*[-+]?\d+",
    re.I | re.S), ...]

def detect_optimization_feasibility_notice(cls, out):
    if any(p.search(out[-4000:]) for p in PATTERNS):
        return ("[ExecutionGatingInterlock NOTICE]: "
                "passing constraint checks (e.g. "
                "check_routing.py) only proves FEASIBILITY, "
                "NOT OPTIMALITY ... compare your current "
                "score against theoretical bounds ...")
```

The pre-completion checklist gained a matching clause asking the agent to verify that it "has not stopped at the first feasible solution" and has "quantified [its] suboptimality gap against the theoretical bound." In target round 4, the adopted candidate added a fifth rejection path, blocking completion once when feasibility output with a metric was detected. Later edits changed this behavior: the final harness retains the source body of check_completion_attempt and its four rejection paths. The error patterns feeding Case 0 were expanded to catch deliverables that report themselves infeasible (e.g. "route_feasible": false). The final behavior is therefore to block reported infeasibility and warn about possible suboptimality; SIM retains the earlier blocking attempt and its outcome.

## SIM entry P5 as carried into the target run (Figure 9)
**Covers:** Figure 9, p. 27

```json
{ "id": "P5",
  "name": "premature completion without execution verification",
  "opened_round": 6,
  "attempts": [
    { "round": 6, "sample": "s2", "accepted": true, "domain": "coding_enriched",
      "what": "Implemented ExecutionGatingInterlock in Terminus2 ...",
      "files": "execution_gating_interlock.py, terminus_2.py",
      "predicted": ["circuit-fibsqrt", "configure-git-webserver"],
      "fixed":     ["circuit-fibsqrt", "configure-git-webserver"],
      "missed": [], "passed": 49, "total": 60 },
    { "round": 8, "sample": "s1", "accepted": true, "domain": "coding_enriched",
      "what": "Intercept premature completion when LLM generates multi-turn simulated text ...",
      "files": "execution_gating_interlock.py, terminus_2.py, terminus_json_plain_parser.py +1 more",
      "predicted": ["constraints-scheduling"],
      "fixed":     ["constraints-scheduling"],
      "missed": [], "passed": 45, "total": 60 },
    { "round": 10, "sample": "s1", "accepted": true, "domain": "coding_enriched",
      "what": "Enhance ExecutionGatingInterlock in Terminus2 to detect active terminal crashes, assertion failures, HTTP 404s, and test errors ...",
      "files": "execution_gating_interlock.py, templates/terminus-json-plain.txt, templates/terminus-xml-plain.txt +1 more",
      "predicted": ["configure-git-webserver", "protein-assembly", "train-fasttext"],
      "fixed":     ["configure-git-webserver"],
      "missed":    ["protein-assembly", "train-fasttext"],
      "passed": 47, "total": 60 } ] }
```

All three attempts are source rounds, identified by domain: "coding_enriched".

## Recorded outcomes: P5 (carried) vs P8 (target-native)
**Covers:** p. 27 comparison table; Figure 10, p. 28

| Attempt | Predicted | Fixed |
|---|---|---|
| P8, round 2 | photonic-waveguide-routing, production-planning | none |
| P8, round 4 | photonic-waveguide-routing, production-planning | none |

Both attempts were selected, but neither fixed its targeted tasks. Their predictions remain marked as unresolved in P8 (Figure 10). Aggregate target performance is reported separately in §4.2.

| Problem | P5 (carried) | P8 (target-native) |
|---|---|---|
| Provenance | coding_enriched, source round 6 | tb4, target round 2 |
| Missing | Execution did not occur or did not succeed | Execution succeeded but the solution is only feasible |
| Marked accepted | 3 of 3, all on the source | 2 of 2, both on the target |
| Realized predictions | 4 of 6 | 0 of 4 |
| Diagnosis opened in | Source RSI | Target RSI |
| Component | Interlock created | Interlock extended |
| Completion behavior | Four source rejection paths | Quality advice in final harness |

The two entries distinguish the inherited execution problem from the new solution-quality problem.

```json
{ "id": "P8",
  "name": "premature termination on feasible but suboptimal solutions in optimization tasks",
  "opened_round": 2,
  "attempts": [
    { "round": 2, "sample": "s3", "accepted": true, "domain": "tb4",
      "what": "Add objective optimality vs constraint feasibility guidelines to prompt templates and enhance ExecutionGatingInterlock with optimality audit checklist and feasibility score notice ...",
      "files": "execution_gating_interlock.py, templates/terminus-json-plain.txt, templates/terminus-xml-plain.txt +1 more",
      "predicted": ["photonic-waveguide-routing", "production-planning"],
      "fixed": [],
      "missed":    ["photonic-waveguide-routing", "production-planning"],
      "passed": 5, "total": 33 },
    { "round": 4, "sample": "s4", "accepted": true, "domain": "tb4",
      "what": "Active optimization gating and terminal error precision in ExecutionGatingInterlock ...",
      "files": "execution_gating_interlock.py",
      "predicted": ["photonic-waveguide-routing", "production-planning"],
      "fixed": [],
      "missed":    ["photonic-waveguide-routing", "production-planning"],
      "passed": 10, "total": 36 } ] }
```

Its provenance, domain: "tb4", places it inside the target run. The round-4 modification was adopted and later changed; its record remains in SIM.
