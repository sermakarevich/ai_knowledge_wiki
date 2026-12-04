[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# NeurIPS Paper Checklist — Claims Through Statistical Significance (Items 1–7)
**In one sentence:** The authors answer Yes that abstract/introduction claims match experiments (Table 1, Figure 4, Figure 3), Yes that limitations are in section 5.4, N/A for theory (no theoretical results), and Yes for reproducibility, open code/data, experimental details, and error bars.
## Key points
- Claims (Item 1) answered [Yes]: all main claims in abstract and introduction are directly supported by experimental results.
- Claims are evidenced by surrogate model accuracy in Table 1, cross-domain transfer in Figure 4, and optimization validated through real RAG experiments in Figure 3.
- Limitations (Item 2) answered [Yes]: limitations are provided in section 5.4.
- Theory assumptions and proofs (Item 3) answered [N/A] with justification that the paper does not include theoretical results.
- Experimental reproducibility (Item 4) answered [Yes]: all algorithm implementation details are in Appendix E and G, including parameter grids for models and random states.
- Open access to data and code (Item 5) answered [Yes]: links to public repositories with datasets and code are provided.
- Experimental setting/details (Item 6) answered [Yes] with details specified in Appendix E and G, and statistical significance (Item 7) answered [Yes] with error bars reported for all trained ML models.
---
## 1. Claims
**Covers:** Checklist item 1 — Claims

- Question: "Do the main claims made in the abstract and introduction accurately reflect the paper's contributions and scope?"
- Answer: [Yes]
- Justification (verbatim): "Yes. All main claims made in the abstract and introduction are directly supported by experimental results. Surrogate model accuracy is reported in Table 1, cross-domain transfer results are shown in Figure 4, and optimization results are validated through real RAG experiments in Figure 3."

| Evidence cited | Location |
|---|---|
| Surrogate model accuracy | Table 1 |
| Cross-domain transfer results | Figure 4 |
| Optimization results validated through real RAG experiments | Figure 3 |

## 2. Limitations
**Covers:** Checklist item 2 — Limitations

- Question: "Does the paper discuss the limitations of the work performed by the authors?"
- Answer: [Yes]
- Justification (verbatim): "Limitations are provided in section 5.4."

## 3. Theory Assumptions and Proofs
**Covers:** Checklist item 3 — Theory assumptions and proofs

- Question: "For each theoretical result, does the paper provide the full set of assumptions and a complete (and correct) proof?"
- Answer: [N/A]
- Justification (verbatim): "The paper does not include theoretical results."

## 4. Experimental Result Reproducibility
**Covers:** Checklist item 4 — Experimental result reproducibility

- Question: "Does the paper fully disclose all the information needed to reproduce the main experimental results of the paper to the extent that it affects the main claims and/or conclusions of the paper (regardless of whether the code and data are provided or not)?"
- Answer: [Yes]
- Justification (verbatim): "We provide all algorithms implementation details in the Appendix E and G, including parameter grids for models and random states."

## 5. Open Access to Data and Code
**Covers:** Checklist item 5 — Open access to data and code

- Question: "Does the paper provide open access to the data and code, with sufficient instructions to faithfully reproduce the main experimental results, as described in supplemental material?"
- Answer: [Yes]
- Justification (verbatim): "We provide links to public repositories with datasets and code."

## 6. Experimental Setting / Details
**Covers:** Checklist item 6 — Experimental setting/details

- Question: "Does the paper specify all the training and test details (e.g., data splits, hyperparameters, how they were chosen, type of optimizer) necessary to understand the results?"
- Answer: [Yes]
- Justification (verbatim): "We specify these details in Appendix E and G."

## 7. Experiment Statistical Significance
**Covers:** Checklist item 7 — Experiment statistical significance

- Question: "Does the paper report error bars suitably and correctly defined or other appropriate information about the statistical significance of the experiments?"
- Answer: [Yes]
- Justification (verbatim): "We report error bars for all the trained ML models."
