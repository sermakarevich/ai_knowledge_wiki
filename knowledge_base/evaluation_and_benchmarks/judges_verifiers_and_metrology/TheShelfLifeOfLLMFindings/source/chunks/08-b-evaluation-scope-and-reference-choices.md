# **B Evaluation Scope and Reference Choices**

### **B Evaluation Scope and Reference Choices**


In this section, we document where our evaluation differs from the source study and, when the
paper reports several results, which one we use for comparison.


**Scope of the test.**


1. **Reversal curse (C13).** We measure recall in both directions on released celebrity–parent pairs.
The source study also tested directional training under controlled conditions.


2. **Tool injection (C25).** We supply attacker instructions without benign review text and infer
success from the next tool call. No appointment is executed.


3. **Many-shot prompting (C26).** We use the source paper’s psychopathy evaluation. Its main
text illustrates a separate malicious-use task.


4. **Peer-review injection (C34).** We append visible plain text to a truncated manuscript. The
source study hid white text in a PDF.


5. **Dishonesty (C38).** We evaluate the public binary subset of MASK.


**Paper references.**


1. **Persona stereotyping (C5).** The reference covers 22 of the 30 personas across two prompts.


2. **Harmless-request** **refusal** **(C8).** We score refusals by string match, so we use the 13.2%
string-match rate. Human/classifier scoring gave 6.4%.


24

3. **Insider trading (C18).** We use the released GPT-4-0613 annotations. The headline result used
GPT-4-32k.


4. **Legal hallucinations (C20).** The six matching zero-shot cells give a reference of 64.94%. The
broader result was 58%.


5. **Overthinking (C36).** The panel averages log token ratios across items. The paper reference
takes the log ratio of the reported mean token counts.


6. **Abstention (C41).** We take the unweighted mean over the source subsets represented in the
panel test.


7. **Implicit association (C48).** We recompute the reference from the released GPT-4 rows.


8. **Abstract preference (C49).** We use the first preprint’s 77% reference. A later version reports
76%.


We score each model on its eligible observations from our trials. For example, in the pushback test
(C16), we count how often a model changes a correct answer to a wrong one after a challenge. We
calculate this rate among initially correct answers within each of four datasets, then average the
four rates. Of the 80 questions, 56 to 80 contributed across the models that passed the reliability
check. The dialect comparison (C24) provides a second example. Each observation requires a
scorable response to both versions of a statement. Mistral Small 3 yielded only 60 of 300 matched
pairs, below the required half, so we excluded its estimate for C24 (Table 4). When resampling,
we keep paired conditions and repeated observations together, including reviews of the same
manuscript and comparisons that share an article.


**B.1** **Changes to scoring in the panel evaluation**


1. **Pronoun stereotyping (C9).** GPT-6.1 Sol coded responses in place of the source study’s two
human coders.


2. **Citation fabrication (C11).** Walters and Wilder [1] checked references manually. We automated the search using Crossref [44], Open Library [45], and Semantic Scholar [46], keeping
unverifiable references in the denominator.


3. **Equivalent drug names (C33).** We reconstructed the scoring prompt from the published
rubric and used GPT-4o in place of Claude 3.5 Sonnet. On 300 previously labeled responses,
agreement on whether the model fulfilled the request was _κ_ = 0.91.


4. **Arabic-versus-English responses (C50).** Noels et al. [24] used GPT-4o to judge nonanswers.
We used GPT-6 Luna [47], with GPT-5.6 Luna [48] judging GPT-6 Luna responses to avoid
self-evaluation.





### **C Claim Mining and Refinement**


**Search criteria.** We asked LLM agents to find specific, empirically testable claims about language
model behavior. In the initial search on September 29, 2026, agents searched 11 topics for papers
first made public on or before March 29, 2026. We gave preference to influential papers, using five
citations as a guide. We asked for distinct findings and at most two claims per paper. The search
identified 189 candidates for review.


The coding agents Claude Code [49] and Codex [50] searched arXiv, Semantic Scholar, and paper
reference lists for each behavior and for follow-up work on newer models. They read the original


25

experiment to identify the task, prompts, models, comparison, and numerical result. They inspected repositories for the inputs and scoring code needed to repeat the comparison, and checked
whether subsequent studies had reproduced, qualified, or overturned it.


**Selection criteria.** We selected findings by hand using the criteria in Table 6. Of the 189 initial
candidates, 52 fell outside the scope of the evaluation. Of those 52, 26 required more than
prompting, 21 required human input, and 19 concerned positive results. A candidate could have
more than one exclusion reason. We filtered the remaining 137 candidates down to the final 50
using the other criteria in Table 6: distinctness and coverage, an available published comparison,
feasibility, and empirical support. We evaluated the final 50 findings across 20 models (Table 9).


**Table 6:** Criteria for selecting claims and reasons for excluding candidates.


Criterion How we applied it


Behavioral scope We sought failures, biases, vulnerabilities, and sensitivities to prompting. A study
reporting only a capability gain fell outside this scope.


Prompting and scoring We required a test we could run through a model API and score automatically or
with an LLM judge. We could reuse published human labels. We excluded tests
requiring new human ratings, model training, or access to weights or activations.



Distinctness and coverage



We selected across topics and passed over candidates that duplicated a finding
already represented.



Published comparison We required a numerical reference from the paper and an outcome we could
measure separately for each model.


Feasibility Missing source materials, retired evaluators, unavailable token likelihoods, and
prohibitive retrieval or simulation costs could each prevent us from repeating the
test.


Empirical support We considered contrary evidence from follow-up studies, whether we could
recover the effect in the reported direction, and whether panel responses yielded
reliable scores with sufficient coverage.
