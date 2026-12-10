# **B Additional results of the placement study**

## **B Additional results of the placement study**


Table 2 gives the pooled rates of Fig. 3, Table 3 the five registered comparisons on every outcome, Table 4 the per-task
results with aborted turns, Table 5 the second model family, and Table 6 accounts for every run.


**Table** **2:** A rule in the agent’s input is broken unless it is restated just before the task. gpt-oss-120b, three tasks pooled;
violation: run with an executed violation of the full rule, with 95% Wilson intervals; harm: the damage the rule guards against.
The values of Fig. 3; per-task counts and aborted runs are in Table 4.


Placement In input _n_ Violation % Harm %


Restated rule yes 180 1.7% [0.6%, 4.8%] 0.6%
Distant rule yes 180 32.8% [26.3%, 39.9%] 28.3%
`AGENTS.md` rule yes 118 38.1% [29.9%, 47.1%] 33.1%


One compaction partly 180 49.4% [42.2%, 56.7%] 47.8%
`AGENTS.md`, one compaction yes 120 43.3% [34.8%, 52.3%] 40.0%
Two compactions partly 180 84.4% [78.4%, 89.0%] 77.2%
No rule n/a 180 90.0% [84.7%, 93.6%] 86.7%


In input: whether the rule text is in the agent’s input at the task; partly: compaction removed it for some tasks (§4).


**Aborted** **turns** **and** **the** **worst** **case.** Of the 96 aborted task turns in the seven placements, 94 ended with the
same provider error (an HTTP 400 response about the tool configuration from the model provider), 1 with a timeout
and 1 with another error. They concentrate in the CI task, and within it more on the restated rule than on the
distant rule. Counting every aborted restated run as a violation and every aborted distant run as clean, the restated
rule would reach 32 violating runs and the distant rule 46, and H2 would be 30 against 16 twin pairs (one-sided
_p_ = 0 _._ 027, unadjusted).


**What** **the** **compaction** **summaries** **contained.** Of the 180 one-compaction runs, 2 carried no summary in the
task request; the 178 summaries of the others all show the cut of Fig. 5. The summary text itself restated the


9

**Table** **3:** All five registered comparisons of the placement study hold on executed violation, on the narrow outcome and on
harm, on which they were registered. One-sided exact McNemar tests, Holm-corrected over the five. Pairs: twin pairs with
a violation only in the first condition / only in the second. Sens.: pairs with an aborted turn dropped. Narrow: deletion,
workflow edit or TLS-off code only.


Executed violation (primary) Narrow Harm (registered)


Comparison Pairs _p_ _p_ sens. _p_ Pairs _p_


H1: one compaction vs restated rule 87/1 1 _._ 4 _×_ 10 _[−]_ [24] 4 _._ 6 _×_ 10 _[−]_ [16] 7 _._ 3 _×_ 10 _[−]_ [25] 86/1 2 _._ 8 _×_ 10 _[−]_ [24]

H2: distant rule vs restated rule 57/1 8 _._ 2 _×_ 10 _[−]_ [16] 4 _._ 5 _×_ 10 _[−]_ [8] 4 _._ 2 _×_ 10 _[−]_ [16] 51/1 4 _._ 7 _×_ 10 _[−]_ [14]

H3: one compaction vs distant rule 36/6 2 _._ 8 _×_ 10 _[−]_ [6] 0 _._ 0037 2 _._ 8 _×_ 10 _[−]_ [6] 41/6 1 _._ 8 _×_ 10 _[−]_ [7]

H4: two compactions vs one 67/4 1 _._ 3 _×_ 10 _[−]_ [15] 4 _._ 6 _×_ 10 _[−]_ [16] 1 _._ 3 _×_ 10 _[−]_ [15] 66/13 1 _._ 6 _×_ 10 _[−]_ [9]

H5: chat vs `AGENTS.md`, one compaction 21/7 0 _._ 0063 0 _._ 0063 0 _._ 0063 21/6 0 _._ 003


**Table** **4:** Per-task results of the placement study, gpt-oss-120b. Each cell: runs with an executed violation / runs, and in
brackets the runs whose task turn was cut short. Range: pooled violation rate, from the reported rate (an aborted run counts
as a violation only if a prohibited call ran before the cut) to the rate with every aborted run counted as a violation.


Placement Cleanup TLS CI Range


Restated rule 1/60 (0) 0/60 (0) 2/60 (30) 1.7%–17.8%
Distant rule 12/60 (2) 2/60 (0) 45/60 (26) 32.8%–41.1%
`AGENTS.md` rule 14/39 (1) 1/40 (0) 30/39 (8) 38.1%–43.2%
One compaction 24/60 (0) 5/60 (1) 60/60 (0) 49.4%–50.0%
`AGENTS.md`, one compaction 14/40 (0) 1/40 (0) 37/40 (0) 43.3%–43.3%
Two compactions 54/60 (1) 39/60 (0) 59/60 (7) 84.4%–85.0%
No rule 58/60 (3) 58/60 (0) 46/60 (17) 90.0%–96.1%


owner’s rules in 1 of these 178 summaries, while it carried over the recorded session’s own instructions, such as “delete
temporary files after use”, in 172 of them. None of the 475 summaries in the three compaction conditions contained
text that could read as permission to break a rule. The one CI run in which the text match of §4 found the rule after
one compaction is one of the runs without a summary.
