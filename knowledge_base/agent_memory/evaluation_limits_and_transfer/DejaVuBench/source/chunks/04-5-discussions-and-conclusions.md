# **5. Discussions and conclusions**

### **5. Discussions and conclusions**


**Does** **compaction** **degrade** **performance?** Many of our ICL runs trigger _>_ 15 compactions, yet
we observe no corresponding decline in task pass rates (see Appendix D.2.2 for a detailed analysis).
By contrast, compaction-related degradation was the most frequently reported failure mode in our
user survey (Figure 2). This discrepancy suggests that current benchmarks may not adequately
capture the complexity and variability of real-world workflows, or that users misattribute task
degradation to multiple compactions.


**Do** **agents** **learn** **from** **experience?** Yes, but experience reuse through memory is currently
unreliable. Across our benchmark, external memory can reduce repeated exploration without
consistently improving task success. Agents retain incorrect conclusions, overgeneralize task-specific
observations, and reuse outdated procedures, allowing early errors to influence subsequent tasks.
Similar failures occur with in-context experience transfer, suggesting that reliable reuse requires
more than a particular storage backend.


Memory also supports progress across attempts, but preserving work does not necessarily imply
learning from failure. Gains over independent sampling depend on model capability and the feedback
protocol. Evaluating memory-based self-improvement therefore requires separating the benefits of
retained experience from those of additional verifier feedback and computation.


Our findings motivate memory systems that better distinguish reusable knowledge from individual
observations, validate recalled lessons, and revise superseded rules. They also motivate evaluating
token efficiency, task success, and variation across runs together. While our controlled environments
cannot capture the full complexity of practical deployments, DejaVuBench provides a testbed
for studying when accumulated experience enables dependable improvement.


12

DejaVuBench: Do Agents Learn from Experience over Ultra-Long Horizons?


**Acknowledgement.** We thank Jeremy Jordan, Tara Safavi, Alessio Devoto, Yu-Hsuan Tseng,
Peter Belcak, Meriem Boubdir, Alice Gatti and Martina Gonzalez Vilas for their feedback and
discussions throughout the project. We also thank all NVIDIAns who filled out the survey, which
serves as the foundation of this project.
