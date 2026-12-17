# **5 Discussion**

### **5 Discussion**


These results reveal important lessons about the current capabilities of LLMs, how empirical claims
about them evolve over time, and empirical LLM research more broadly.


**Claims about LLMs have a shelf life.** In this work, we show that many findings about LLMs, even
famous ones, disappear as LLM capabilities increase over time. Many claims made in empirical
LLM literature are often implicitly assumed as general truths about LLMs rather than static
observations of existing systems, and they often take root as perceptions the community has about
LLMs. As with fabricated citations, these perceptions often work their way into policies without
consideration of how subsequent generations of LLMs might affect these claims [41]. Similarly,
lags in perception of LLM behavior influence AI trust and how often people use AI in their work

[42]. By revisiting claims, we can more adequately shape our expectations for the failure modes
and behaviors of LLMs.


Further, this work shows that empirical LLM claims should be presented in the context of current
models rather than as general truths about LLMs. A finding is an observation about particular
models at a particular time, not a fixed property of LLMs generally. Because of this, we recommend
that authors report the model, version and date with each result. Work that cites such findings
should carry these limitations and acknowledge that these claims might not hold up on newer
models. Further, papers should include their exact provenance for reproducibility, including
prompts and analysis code, in order to repeat these claims on future LLMs.


**Capability failures fade while preferences stay.** Most claims that we tested about what models
_cannot_ do, e.g., claims about specific reasoning capabilities, have weakened or expired. One
hypothesis for this might be that these failures have a ground truth answer that model developers
can measure and train against, accelerating progress against these effects. These types of claims
might be easier to target in post-training pipelines through methods such as reinforcement learning
with verifiable rewards (RLVR) [43]. However, claims about what LLMs prefer have lasted longer.
These are tendencies rather than errors on a test with one right answer, so model developers may
find them harder to notice and train away. More substantial work is needed to attribute these
effects to training or development techniques.


This work also reveals some surprising failure cases in recently released models and shows the
benefit of re-evaluating claims against LLMs over time. Through revisiting old claims about LLMs,
we can potentially derive insights on persistent problems that can help inform benchmark design
or evaluation strategies for new model releases. For instance, the set of weakened claims in this
work might be a good target for testing future model releases to track capabilities on tractable
claims that have not been solved in current models.


**Limitations.** This work has a number of limitations that should be noted when interpreting results.
First, our work should not be seen as a universal test of LLM capabilities. We test a limited
number of claims from a sample across the literature. Second, while we attempted to sample a
representative model panel, our model panels are a subset of available LLMs, and alternative
choices of model panels may have yielded different conclusions. Finally, our tests are of previous
authors’ published experiments used to test certain capabilities; these experiments do not test the
full spectrum of behavior for the claims made by the original papers.


In conclusion, LLM claims have a shelf life, and no empirical claim made about LLMs should be
assumed to persist in future model generations. We open-source this work to the community and
invite others to test previously published claims about LLMs in order to derive a broader landscape
of empirical LLM claim persistence. This work provides not only a framework to facilitate this
reproduction but also a concrete set of claims and their current status that can be used to shape


11

both future LLM research and policies and practices for end users of AI systems.





### **AI Disclosure Statement**


We used research agents to search the literature, extract candidate findings, and implement paperspecific evaluations. Some source protocols also use a language model as a judge. We checked
implementations against source prompts and scoring rules, inspected responses and controls, and
compared reproduced effects with their references (Appendices B and C). We used a coding and
writing assistant to draft and revise manuscript text and figure code.
