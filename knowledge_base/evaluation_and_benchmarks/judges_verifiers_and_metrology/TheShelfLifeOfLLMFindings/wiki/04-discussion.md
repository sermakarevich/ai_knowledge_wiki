> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5 Discussion

**In one sentence:** Many empirical LLM findings disappear as capabilities increase — capability failures fade while preference tendencies persist — so claims should be reported as time- and model-specific observations with model, version, date, prompts, and analysis code, not as general truths about LLMs.

## Key points
- Many findings about LLMs, even famous ones, disappear as LLM capabilities increase over time, yet claims in the empirical literature are often implicitly assumed to be general truths rather than static observations of existing systems.
- Those perceptions can work their way into policies without consideration of how subsequent LLM generations might affect the claims [41], and lags in perception of LLM behavior influence AI trust and how often people use AI in their work [42].
- A finding is an observation about particular models at a particular time, not a fixed property of LLMs generally, so authors should report the model, version and date with each result and include exact provenance including prompts and analysis code for reproducibility on future LLMs.
- Work citing such findings should carry these limitations and acknowledge that the claims might not hold up on newer models, and revisiting claims can better shape expectations for LLM failure modes and behaviors.
- Most tested claims about what models _cannot_ do, e.g. claims about specific reasoning capabilities, have weakened or expired, possibly because such failures have a ground-truth answer developers can measure and train against, including via reinforcement learning with verifiable rewards (RLVR) [43].
- Claims about what LLMs prefer have lasted longer because they are tendencies rather than errors on a test with one right answer, so developers may find them harder to notice and train away, and more work is needed to attribute these effects to training or development techniques.
- The study is limited to a limited number of sampled claims and a subset of available LLMs as its model panel, and its tests reuse previous authors' published experiments, which do not test the full spectrum of behavior for the claims in the original papers.

---
## Claims about LLMs have a shelf life

> "Claims about LLMs have a shelf life."

The authors argue that many findings about LLMs, even famous ones, disappear as LLM capabilities increase over time. Many claims in empirical LLM literature are often implicitly assumed as general truths about LLMs rather than static observations of existing systems, and they often take root as perceptions the community has about LLMs. As with fabricated citations, these perceptions often work their way into policies without consideration of how subsequent generations of LLMs might affect these claims [41]. Similarly, lags in perception of LLM behavior influence AI trust and how often people use AI in their work [42]. By revisiting claims, expectations for the failure modes and behaviors of LLMs can be more adequately shaped.

Empirical LLM claims should therefore be presented in the context of current models rather than as general truths about LLMs:

> "A finding is an observation about particular models at a particular time, not a fixed property of LLMs generally."

Recommendations stated in the chunk:

- Authors report the model, version and date with each result.
- Work that cites such findings should carry these limitations and acknowledge that these claims might not hold up on newer models.
- Papers should include their exact provenance for reproducibility, including prompts and analysis code, in order to repeat these claims on future LLMs.

This work also reveals surprising failure cases in recently released models and shows the benefit of re-evaluating claims against LLMs over time. Through revisiting old claims, insights on persistent problems can potentially be derived to help inform benchmark design or evaluation strategies for new model releases. For instance, the set of weakened claims in this work might be a good target for testing future model releases to track capabilities on tractable claims that have not been solved in current models.

## Capability failures fade while preferences stay

> "Capability failures fade while preferences stay."

Most claims tested about what models _cannot_ do, e.g. claims about specific reasoning capabilities, have weakened or expired. One hypothesis offered is that these failures have a ground truth answer that model developers can measure and train against, accelerating progress against these effects. These types of claims might be easier to target in post-training pipelines through methods such as reinforcement learning with verifiable rewards (RLVR) [43].

However, claims about what LLMs prefer have lasted longer. These are tendencies rather than errors on a test with one right answer, so model developers may find them harder to notice and train away. More substantial work is needed to attribute these effects to training or development techniques.

## Limitations

> "**Limitations.** This work has a number of limitations that should be noted when interpreting results."

1. The work should not be seen as a universal test of LLM capabilities; it tests a limited number of claims from a sample across the literature.
2. While the authors attempted to sample a representative model panel, the model panels are a subset of available LLMs, and alternative choices of model panels may have yielded different conclusions.
3. The tests are of previous authors' published experiments used to test certain capabilities; these experiments do not test the full spectrum of behavior for the claims made by the original papers.

## Conclusion

> "In conclusion, LLM claims have a shelf life, and no empirical claim made about LLMs should be assumed to persist in future model generations."

The authors open-source the work and invite others to test previously published claims about LLMs in order to derive a broader landscape of empirical LLM claim persistence. The work provides not only a framework to facilitate this reproduction but also a concrete set of claims and their current status that can be used to shape both future LLM research and policies and practices for end users of AI systems.

## AI Disclosure Statement

The chunk closes with a disclosure that research agents were used to search the literature, extract candidate findings, and implement paper-specific evaluations, and that some source protocols also use a language model as a judge. The authors state they checked implementations against source prompts and scoring rules, inspected responses and controls, and compared reproduced effects with their references (Appendices B and C), and used a coding and writing assistant to draft and revise manuscript text and figure code.

**Covers:** Section 5 Discussion, including its Limitations and concluding paragraphs and the AI Disclosure Statement that follows it.
