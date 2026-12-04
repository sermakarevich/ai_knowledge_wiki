> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Selection Criterion, Frozen Evaluation, and Appendix Cases
**In one sentence:** Final policies were chosen by lowest weighted model-predicted return across gain perturbations with safety penalties rather than environment scores, and the frozen controller then scored 240.01 while the appendix details how this prediction-based selection stays separate from evaluation and how RWM access shapes FourRooms and Kitchen programs.
## Key points
- Nine candidates were compared from 2,970 historical starting observations at nominal gain and at 10% below and above it, using the lowest weighted predicted return across settings.
- Selection added penalties for late arrival and insufficient wall clearance and chose a 0.12-unit planning margin over 0.08.
- Gain perturbations were a sensitivity check on an assumed model parameter, not a statistical confidence interval, and no candidate environment evaluation was available for selection.
- After freezing, the controller achieved a mean D4RL normalized score of 240.01 over 100 environment seeds as one of three policies in Table 2, with that score not returned to construction.
- The fitted model describes free-space motion but not collision impulses or contact forces, so near-wall failures used a geometric risk cutoff and selection does not establish generalization to independent data or reliable control near contacts.
- In FourRooms validation, pooled mean execution was 28.40 actions with RWM access versus 34.39 without, each session 100 episodes at 100% success.
- In Kitchen Partial run 3, demonstration intervals were cut at every first object completion using the same distance test for all seven objects, with burner or hinge-cabinet completions also closing intervals.
---
## Selection criterion for the final selection
**Covers:** Appendix: final-policy selection criterion and task prompts.

The chunk states:

> "Selection criterion. For the final selection, the agent compared nine existing candidates from 2,970 historical starting observations at the nominal model action gain and at gains 10% below and above it."

Mechanism:
- For each candidate, it used the lowest weighted predicted return across these gain settings.
- Penalties applied for late arrival and insufficient wall clearance.
- "This criterion selected an additional planning margin of 0.12 units rather than 0.08."
- "The perturbations were a sensitivity check on an assumed model parameter, not a statistical confidence interval."
- "All of these scores were model predictions used during construction; no candidate environment evaluation was available for selection."

## Frozen evaluation and limitations
**Covers:** Appendix: final-policy selection criterion and task prompts.

- After freezing, the frozen controller program achieved mean D4RL normalized score of 240.01 over 100 environment seeds.
- It is one of the three policies summarized in Table 2; its score was not returned to construction.
- The fitted model describes free-space motion but does not resolve collision impulses or contact forces.
- Near-wall failures were represented by a geometric risk cutoff.
- Fitting and internal checks also used the same continuous data source.
- Consequence stated in chunk: "the selection procedure addresses identified model and geometric risks without establishing generalization to independent data or reliable control near contacts."
- Interpretation statement: "The case shows how the LLM's interpretation of data and choice of a prediction-based criterion became concrete control rules, while keeping model-based selection separate from frozen-policy performance."

## FourRooms: inferring unobserved structure
**Covers:** Appendix D.4 FourRooms.

- Across three selected programs with RWM access, geometry is represented by candidate wall and doorway layouts updated as observations arrive.
- All three use these structural predictions to guide exploration.
- Two also allow inferred free cells in route planning; the third plans routes through observed cells and uses the layout model to choose informative exploration targets.
- Three selected programs without RWM access build maps from observed cells and search toward unknown-facing frontiers.
- Archived development histories for all three RWM-access programs record inspection of the FourRooms generator before layout rules were implemented.
- Figure 10 distinction: "Once an opening is observed, the rule that each internal wall segment has one opening identifies the four orange cells as walls in the program with RWM access. The program without access retains these cells as unknown."
- Figure setup: same initial public observation, native render reconstructed from archived reset, original episodes have identical initial public observations but different complete maps; both act through shared local-observation interface in Appendix A.3.

Table 24 — Mean actions in FourRooms validation:

| RWM access | Session 1 | Session 2 | Session 3 | All |
|---|---|---|---|---|
| With | 30.56 | 25.73 | 28.91 | 28.40 |
| Without | 35.77 | 29.09 | 38.31 | 34.39 |

- Each session contributes 100 episodes, all six programs achieve 100% success.
- Pooling three sessions gives 28.40 actions with RWM access and 34.39 without.
- Conditions use different recorded validation seed sets; success rate determined development termination and action counts describe execution of selected programs.

## Kitchen: organizing demonstrations with source rules
**Covers:** Appendix D.5 Kitchen.

Comparison and interface:
- Comparison conditions are described in Appendix A.3.2.
- D4RL registration assigns Complete and Partial the same environment and four scoring targets.
- Kitchen interface supplies nine normalized action components.
- Robot controller converts these to joint position requests using its last observed joint positions and its calibrated bounds.
- Physics engine then advances robot and objects.
- Next public observation contains nine robot positions, 21 object coordinates, and 30 goal coordinates.
- Task code defines reference configurations for seven objects; four are active goals in these two tasks.
- Environment starts each episode with all four pending, awards one point per newly completed goal, and ends once none remain.
- Registered time limit is 280 steps.

Objects table from Listing 3 (observation indices, reference configuration):

| Object | Indices | Reference |
|---|---|---|
| bottom burner | [11, 12] | [-0.88, -0.01] |
| top burner | [15, 16] | [-0.92, -0.01] |
| light switch | [17, 18] | [-0.69, -0.05] |
| slide cabinet | [19] | [0.37] |
| hinge cabinet | [20, 21] | [0.0, 1.45] |
| microwave | [22] | [-0.75] |
| kettle | [23–29] | [-0.23, 0.75, 1.62, 0.99, 0, 0, -0.06] |

- Targets: `("microwave", "kettle", "light switch", "slide cabinet")`.
- Goal test: `norm(obs[indices] - goal) < 0.30`.
- Scoring: `reached = {name for name in pending if at_goal(next_obs, name)}`.

## From object completions to demonstration intervals
**Covers:** Appendix D.5 Kitchen, Listings 3–4.

- Third construction with RWM access applied the same distance test to every recorded observation for each of seven objects.
- This makes reaching the bottom burner's reference configuration identifiable even though the task awards no point for it.
- Listing 4 condenses `inspect_families.py` and `fit_policy.py`: each first completion closes the preceding interval.
- A target completion contributes recorded observation–action pairs in that interval to its reference set.
- A burner or hinge-cabinet completion also closes the interval, so its actions cannot enter the following target's set.
- Actions after the last observed completion receive no label.
- Concrete rows given: "In Partial segment 22 the microwave first reaches its goal at step 51 and the bottom burner at step 120. In segment 109 the corresponding events are the microwave at step 45 and the kettle at step 87."
- Applying Listing 4 gives action rows 5,453–5,521 and 24,548–24,589 respectively in the original Partial file (inclusive, zero-based).
- "The archived kettle reference set contains only the latter of these two intervals."
- "The label describes the observed outcome of a sequence of actions. Judging the necessity of any individual action would require evidence about alternative actions at the same state."
- At execution, the policy has only current public observation and episode history; it remembers which targets have reached tolerance, then retrieves nearby examples for the next unfinished target to predict its nine action components.

## Policy implementations and reproducibility materials
**Covers:** Appendix E.1–E.2.1.

- Complete SMAC implementations are given in Appendix E.2.
- Source-access comparisons are expanded in Appendices D.4 and D.5.
- Figures 8 and 10 illustrate online policy revision and the FourRooms source-access example, respectively.
- E.2.1 3s5z_vs_3s6z: "The complete PS-RWM policy below is used in Figure 5(a) and excerpted in Listing 1. Each unit runs its own copy, maintains its own memory, and selects one action using its local observation, legal-action mask, and previous action."
- Listed policy scaffolding includes `DIRECTIONS = {2: (0., 1.), 3: (0., -1.), 4: (1., 0.), 5: (-1., 0.)}` and per-agent state such as `tick`, `last_shot`, `old_hp`, `retreat_until`, `last_move`, `search_vector`, `previous_enemies`, `enemy_memory`, and observation-size branches for 48, 85, 136, and default sizes.
