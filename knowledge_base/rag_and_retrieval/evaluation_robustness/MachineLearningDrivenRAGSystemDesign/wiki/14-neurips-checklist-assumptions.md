[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# NeurIPS Checklist — Assumptions, Resources, Ethics and Assets
**In one sentence:** The chunk records the paper's NeurIPS checklist answers on statistical assumptions/error bars, compute resources (Yes, Table 4), ethics (Yes), broader impacts (N/A), safeguards (N/A), licenses (Yes — Optuna, SHAP-IQ), new assets (Yes — RAG framework and experimental code repos), human subjects/IRB (N/A), and LLM usage (N/A).
## Key points
- Error-bar assumptions must be stated (e.g., "Normally distributed errors") and authors must say whether bars are standard deviation or standard error of the mean.
- 1-sigma error bars are acceptable only if stated; authors should prefer a 2-sigma bar over claiming a 96% CI when Normality of errors is unverified.
- For asymmetric distributions, authors must not plot symmetric error bars that would imply out-of-range values (e.g., negative error rates).
- If error bars appear in tables or plots, the text must explain how they were calculated and reference the corresponding figures/tables.
- Compute resources (Q8): Answer [Yes], justified by Table 4, with guidelines to report CPU/GPU type, cluster/cloud, memory/storage, per-run and total compute, plus undisclosed preliminary/failed runs.
- Ethics (Q9): Answer [Yes] — research conforms in every respect with the NeurIPS Code of Ethics; broader impacts (Q10): [N/A] — methodological RAG-optimization framework with impact limited to reduced compute cost; safeguards (Q11): [N/A] — no high-risk data/models released.
- Licenses (Q12): [Yes] — cites Optuna and SHAP-IQ; new assets (Q13): [Yes] — comprehensive docs for RAG framework and experimental code in repositories; crowdsourcing/IRB/LLM-use (Q14–16 plus declaration): all [N/A] — no human subjects and no important/original/non-standard LLM component in core methods.
---
## Statistical reporting assumptions
**Covers:** p. 37 guidelines (items starting "The assumptions made should")

- "The assumptions made should be given (e.g., Normally distributed errors)."
- "It should be clear whether the error bar is the standard deviation or the standard error of the mean."
- "It is OK to report 1-sigma error bars, but one should state it. The authors should preferably report a 2-sigma error bar than state that they have a 96% CI, if the hypothesis of Normality of errors is not verified."
- "For asymmetric distributions, the authors should be careful not to show in tables or figures symmetric error bars that would yield results that are out of range (e.g., negative error rates)."
- "If error bars are reported in tables or plots, the authors should explain in the text how they were calculated and reference the corresponding figures or tables in the text."

## Experiments compute resources (Q8)
**Covers:** Q8, p. 38

Question: "For each experiment, does the paper provide sufficient information on the computer resources (type of compute workers, memory, time of execution) needed to reproduce the experiments?"

| Field | Value in chunk |
|---|---|
| Answer | [Yes] |
| Justification | "We provide the information on the computer resources in Table 4." |

Guidelines reproduced: [N/A] means no experiments; report CPU or GPU, internal cluster or cloud provider with memory and storage; give per-run plus total compute; disclose whether the full project used more compute than reported (e.g., preliminary or failed experiments).

## Code of ethics (Q9)
**Covers:** Q9, p. 38

| Field | Value in chunk |
|---|---|
| Answer | [Yes] |
| Justification | "The research conducted in the paper conforms, in every respect, with the NeurIPS Code of Ethics." |

Guidelines: [N/A] means authors have not reviewed the Code; [No] requires explaining special circumstances; preserve anonymity (e.g., jurisdiction-specific considerations).

## Broader impacts (Q10)
**Covers:** Q10, pp. 38–39

| Field | Value in chunk |
|---|---|
| Answer | [N/A] |
| Justification | "This work presents a methodological framework for RAG system optimization and does not introduce new capabilities that could directly cause harm. The societal impact is expected to be limited to reduced computational cost of RAG system development, which has positive implications for research efficiency and accessibility." |

Guidelines reproduced: [N/A] means no societal impact; [N/A]/[No] must explain why; examples of negative impacts include disinformation, fake profiles, surveillance, fairness, privacy, security; foundational work need not speculate, but direct paths to harm (e.g., generative-model improvements enabling Deepfakes) should be noted; consider harms from correct use, incorrect results, and misuse; mitigation may include gated release, defenses, misuse monitoring, and efficiency/accessibility improvements.

## Safeguards (Q11)
**Covers:** Q11, p. 39

| Field | Value in chunk |
|---|---|
| Answer | [N/A] |
| Justification | "The paper does not produce data or models that have a high risk for misuse." |

Guidelines: [N/A] means no such risks; high-risk models should ship with safeguards (usage guidelines/restrictions, safety filters); scraped datasets should describe avoidance of unsafe images.

## Licenses for existing assets (Q12)
**Covers:** Q12, p. 39

| Field | Value in chunk |
|---|---|
| Answer | [Yes] |
| Justification | "The paper cites the authors of the used packages (Optuna, SHAP-IQ)." |

Guidelines: [N/A] means no existing assets used; cite original paper; state version and URL if possible; include license name (e.g., CC-BY 4.0); give copyright/terms for scraped sources; released assets need license/copyright/terms (paperswithcode.com/datasets curates some); re-packaged datasets need both original and derived licenses; contact creators if info is unavailable online.

## New assets (Q13)
**Covers:** Q13, pp. 39–40

| Field | Value in chunk |
|---|---|
| Answer | [Yes] |
| Justification | "We provide comprehensive documentation for RAG framework and experimental code in our repositories." |

Guidelines: [N/A] means no new assets released; document dataset/code/model via structured templates (training, license, limitations); discuss consent where applicable; anonymize assets at submission (anonymized URL or zip).

## Crowdsourcing and human subjects (Q14) and IRB approvals (Q15)
**Covers:** Q14–Q15, pp. 40–41

Q14 — Question: "For crowdsourcing experiments and research with human subjects, does the paper include the full text of instructions given to participants and screenshots, if applicable, as well as details about compensation (if any)?" Answer: [N/A]. Justification: "The paper does not involve crowdsourcing nor research with human subjects."

Q15 — Question: "Does the paper describe potential risks incurred by study participants, whether such risks were disclosed to the subjects, and whether Institutional Review Board (IRB) approvals (or an equivalent approval/review based on the requirements of your country or institution) were obtained?" Answer: [N/A]. Justification: "The paper does not involve crowdsourcing nor research with human subjects."

Guidelines: [N/A] means no crowdsourcing/human subjects; supplemental detail is fine but main-paper detail required when human subjects are the main contribution; workers should be paid at least the minimum wage in the collector's country; IRB approval should be stated when obtained; omit anonymity-breaking review details at initial submission.

## Declaration of LLM usage (Q16)
**Covers:** Q16, p. 41

Question: "Does the paper describe the usage of LLMs if it is an important, original, or non-standard component of the core methods in this research? Note that if the LLM is used only for writing, editing, or formatting purposes and does not impact the core methodology, scientific rigor, or originality of the research, declaration is not required."

| Field | Value in chunk |
|---|---|
| Answer | [N/A] |
| Justification | "The core method development in this research does not involve LLMs as any important, original, or non-standard components." |

Guideline: [N/A] means core method development does not involve LLMs as important/original/non-standard components; refer to NeurIPS handbook LLM policy.
**Covers:** NeurIPS Paper Checklist statistical-assumptions guidelines through Q8–Q16 (declaration of LLM usage), chunk pp. 37–41
