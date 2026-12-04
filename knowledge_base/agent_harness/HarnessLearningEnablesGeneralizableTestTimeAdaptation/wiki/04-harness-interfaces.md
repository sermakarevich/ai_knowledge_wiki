> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]

# Harness Interfaces, Repeated Revision, and Conclusion

**In one sentence:** Learned QA revisions preserve multi-hop retrieval while composition gains are blocked when helper algorithms fail at surrounding parsing/tool interfaces, yet single-step RL revision skills keep improving revised harnesses over rounds and lift mean Reasoning Gym scores from 0.32 to 0.62 on 21 unseen families.

## Key points
- In QA, RL preserves multi-hop retrieval while Base sometimes reduces the harness to a single solver call or removes the solver (Figure 6e).
- A common RL revision keeps summaries for guiding the next retrieval and passes retrieved passages directly to the answering call, separating the evidence needed to formulate a query from the evidence needed to answer (Figure 7).
- Other QA revisions add a third retrieval hop or search again when a draft answer is absent from the retrieved passages (Figure 12).
- In composition experiments, a correct helper algorithm may still fail to contribute through the surrounding parsing and tool interfaces, which is one obstacle to further gains on Reasoning Gym.
- On Reasoning Gym, single-step revisions commonly introduce interpreter loops, while the QA seed already contains a retrieval workflow whose depth, evidence access, and search triggers can each be refined in later rounds.
- In QA, Single-step RL trains on seed-harness inputs yet continues to improve revised harnesses at test time (Figure 5), suggesting revision skills extend to intermediate harnesses, execution reports beyond training, and unseen benchmarks.
- SFT followed by RL raises mean single-step revision scores from 0.32 with the base proposer to 0.62 on 21 unseen Reasoning Gym families, with the trained 4B proposer outperforming its 35B teacher on average.

---

## QA harness revisions

In QA, RL preserves multi-hop retrieval, while Base sometimes reduces the harness to a single solver call or removes the solver (Figure 6e).

> "A common RL revision keeps summaries for guiding the next retrieval and passes retrieved passages directly to the answering call (Figure 7), which separates the evidence needed to formulate a query from the evidence needed to answer."

Other revisions add a third retrieval hop or search again when a draft answer is absent from the retrieved passages (Figure 12).

> "In both settings, the trained proposers change how the harness organizes computation and information. Their transfer to unseen tasks suggests that they learn a reusable adaptation capability from execution outcomes."

Figure 7 caption in chunk:

> "Figure 7: A learned QA revision. The answering call reads retrieved passages directly (red), and first-hop summaries still guide retrieval."

## Repeated revision

> "The seed harness may explain why QA gains accumulate over more rounds than Reasoning Gym gains."

- On Reasoning Gym, single-step revisions commonly introduce interpreter loops.
- In the composition experiments, a correct helper algorithm may still fail to contribute through the surrounding parsing and tool interfaces — "contributes only when these interfaces also work" — which is one obstacle to further gains.
- The QA seed already contains a retrieval workflow whose depth, evidence access, and search triggers can each be refined in later rounds.
- Differences in training and selection procedures prevent attributing this contrast solely to the starting harness.

> "Repeated revision also tests whether a policy remains useful as its own edits change the adaptation context. In QA, Single-step RL trains on seed-harness inputs yet continues to improve revised harnesses at test time (Figure 5)."

This continued improvement suggests that the learned revision skills of Single-step RL extend to intermediate harnesses and execution reports beyond those encountered in training, as well as to unseen benchmarks.

## Figure 6: proposal reliability and harness structure

> "Figure 6: Proposal reliability and harness structure. (a) Failed or zero-scoring proposals in Reasoning Gym (15 canonical, 12 format-varied, and 5 unseen families). (b) Harness classes on five unseen families without a composition directive. (c) Composition under a helper-tool directive on four unseen families. Structural composition places helpers in the solver's tool loop, and functional composition also requires a helper to contribute to the answer. (d) Failed or zero-scoring proposals in QA (320 candidates per benchmark and method). (e) Structures of retained QA harnesses over ten rounds, pooled over three benchmarks (n = 120 per method), where Passages and Summaries denote multi-hop retrieval from passages or solver summaries. Counts are in Tables 10 and 17."

| Panel | What it shows |
|---|---|
| (a) Reliability | Failed or zero-scoring proposals in Reasoning Gym (15 canonical, 12 format-varied, 5 unseen families) |
| (b) Structure | Harness classes on five unseen families without a composition directive |
| (c) Composition | Composition under a helper-tool directive on four unseen families; Structural = helpers in solver's tool loop, Functional = helper also contributes to the answer |
| (d) Reliability | Failed or zero-scoring proposals in QA (320 candidates per benchmark and method) |
| (e) Structure | Structures of retained QA harnesses over ten rounds, pooled over three benchmarks (n = 120 per method); Passages and Summaries denote multi-hop retrieval from passages or solver summaries |

## Training with revision sequences

> "Our experiments on training with revision sequences change the parent harnesses and execution reports used for training and keep each reward local to a single revision (Section 4.3)."

Open questions stated in chunk:

- Whether training that assigns credit across rounds would make longer revision chains more effective.
- Supervised demonstrations of successive revisions, or different distributions of intermediate harnesses and feedback, could yield larger gains from multistep training.

## Conclusion

> "Harness learning trains a proposer to adapt a frozen solver's executable harness using execution feedback, with both models' parameters fixed at test time."

Exact numbers:

- On 21 unseen Reasoning Gym families, SFT followed by RL raises mean single-step revision scores from 0.32 with the base proposer to 0.62.
- The trained 4B proposer outperforms its 35B teacher on average.
- In multi-hop QA, a proposer trained with RL from the base proposer on HotpotQA transfers to unseen benchmarks.
- Policies trained on individual revisions also improve harnesses over multiple rounds, suggesting learned revision skills remain useful as the harness changes.

## Limitations and future work

Training uses prescribed revision prompts and a fixed solver, with one teacher for Reasoning Gym supervision. Future work stated in chunk:

- Explore stronger teachers or direct RL from models with prior knowledge of harness design.
- Train tool-using proposers to inspect and test designs.
- Jointly optimize proposer and solver following concurrent work (Ornith, 2026b;a).
- Emphasis on transfer to unseen tasks and longer tool-use trajectories (Appendix F).

## Acknowledgment

Work partially carried out at Advanced Research Computing at Hopkins (ARCH) core facility (Skipjack), supported by NSF grant OAC1920103; thanks to CMU FLAME center and CMU Babel Compute Cluster; used OLCF and ALCF (DOE Office of Science User Facility); supported by ASCR Leadership Computing Challenge (ALCC) project ERCAP0034861; part supported by NSF Grant CCF-2106778; YS supported by NSF AI Institute for Societal Decision Making AI-SDM grant IIS2229881; FT acknowledges Qualcomm Innovation Fellowship and Bosch Research and Technology Center.

**Covers:** chunk 04-contributes-only-when-these-interfaces-also; QA revisions and Figure 7 through Section 6.3 Repeated revision, Figure 6, revision-sequence training discussion, Section 7 Conclusion, Limitations and future work, and Acknowledgment
