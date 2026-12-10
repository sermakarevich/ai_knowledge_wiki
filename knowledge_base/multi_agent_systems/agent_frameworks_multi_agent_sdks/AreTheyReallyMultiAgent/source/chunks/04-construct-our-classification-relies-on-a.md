# **Construct.** Our classification relies on a

**Construct.** Our classification relies on a control-based definition of an agent; alternative definitions based on prompted
roles or LLM calls could yield different architectures. Topology is the least reliable label (main-block _κ_ = _._ 68), particularly at the boundary between a coordinating agent and
a dispatching step. For RQ2, we map agentic claims that
do not specify multiplicity to the one-agent level, although
these claims do not explicitly state an agent count; likewise,
the codebook records any use of “agent” as a singular noun
naming the system as a single-agent claim, which need not
be a deliberate statement about multiplicity.

**Internal.** Architecture labels were independently coded in
the pilot and the 10% main-block overlap. One annotator coded each remaining repository and most divergence
cases. We report agreement before reconciliation. Annotators may have consulted LLMs during coding, potentially
introducing shared biases. Both annotators independently
coded README claims in the pilot and validation sets, followed by a blind re-check of 30 repositories and joint review of low-confidence labels. High-confidence errors may
remain undetected. Several deployment and capability indicators come from static extraction and may miss runtime
behaviour. Our estimate of unisolated model-code execution
is a lower bound, while that of remotely deployed agents is an
upper bound. Temporal trends use repository creation dates,
and some repositories may be copies of the same project.
**External.** Our corpus is limited to public Python-based
LangGraph repositories with at least six stars and deployment
artifacts. The systems are relatively young (median age 2.7
months), and our analysis captures shipped configurations
rather than observed production deployments. Findings may
therefore not generalize to private, less popular, or other
agent-framework systems.

**7** **Conclusion**
We empirically studied 443 open-source LangGraph systems to understand how agents are implemented, described,
and deployed. Our findings challenge common assumptions
about multi-agent software: most systems are workflows
or single-agent applications, architectural claims frequently
overstate the number of agents, and multiple agents are typically packaged within the same application container. Moreover, agents are often hidden beyond the outer graph, while
multi-agent architectures are associated with greater use of
model-generated code, frequently without isolation.

These results provide an empirical foundation for researchers to develop more representative agent benchmarks
and datasets, practitioners to evaluate agent architectures beyond repository claims, and tool developers to improve architecture analysis and deployment support. More broadly, our
study highlights the importance of examining source-level
execution control and deployment configurations to understand how agentic systems are built and shipped in practice.

**References**
Anthropic. 2024. Building Effective Agents. https://www.
anthropic.com/engineering/building-effective-agents.
Asgari, A.; Panichella, A.; Derakhshanfar, P.; and Olsthoorn,
M. 2025. What Challenges Do Developers Face in AI Agent
Systems? An Empirical Study on Stack Overflow and GitHub
Issues. arXiv:2510.25423.
Cemri, M.; Pan, M. Z.; Yang, S.; Agrawal, L. A.; Chopra,
B.; Tiwari, R.; Keutzer, K.; Parameswaran, A.; Klein, D.;
Ramchandran, K.; Zaharia, M.; Gonzalez, J. E.; and Stoica, I.
2025. Why Do Multi-Agent LLM Systems Fail? In _NeurIPS_
_Datasets and Benchmarks Track_ .
Galster, M.; Mohsenimofidi, S.; Lulla, J. L.; Abubakar,
M. A.; Treude, C.; and Baltes, S. 2026. Configuring Agentic
AI Coding Tools: An Exploratory Study. In _AIware_ .

Gorla, A.; Tavecchia, I.; Gross, F.; and Zeller, A. 2014.
Checking App Behavior Against App Descriptions. In _ICSE_ .

Guo, T.; Chen, X.; Wang, Y.; Chang, R.; Pei, S.; Chawla,
N. V.; Wiest, O.; and Zhang, X. 2024. Large Language Model
Based Multi-Agents: A Survey of Progress and Challenges.
In _IJCAI_ .

Hong, S.; Zhuge, M.; Chen, J.; Zheng, X.; Cheng, Y.; Zhang,
C.; Wang, J.; Wang, Z.; Yau, S. K. S.; Lin, Z.; et al. 2024.
MetaGPT: Meta Programming for a Multi-Agent Collaborative Framework. In _ICLR_ .

LangChain. 2024. LangGraph. https://github.com/
langchain-ai/langgraph.

LangChain. 2026a. Interact with a Deployment Using
RemoteGraph. https://docs.langchain.com/langsmith/useremote-graph.

LangChain. 2026b. Workflows and Agents. https://docs.
langchain.com/oss/python/langgraph/workflows-agents.

Liesenfeld, A.; and Dingemanse, M. 2024. Rethinking Open
Source Generative AI: Open-Washing and the EU AI Act. In
_FAccT_ .

LinuxFoundation.2026. Agent2Agent(A2A)ProtocolSpecification. https://a2a-protocol.org/latest/specification/.

Mastouri, M.; Ksontini, E.; and Barrak, A. 2026. Replication
Package for “Are They Really Multi-Agent? Architectures,
Claims, and Containers in LangGraph Systems”. Zenodo,
https://doi.org/10.5281/zenodo.24770819.

Mei, K.; Zhu, X.; Xu, W.; Hua, W.; Jin, M.; Li, Z.; Xu, S.;
Ye, R.; Ge, Y.; and Zhang, Y. 2025. AIOS: LLM Agent
Operating System. In _COLM_ .

Microsoft. 2026. Multiple-Agent Workflow Automation with
Microsoft Agent Framework. Azure Architecture Center.

Nickerson, R. C.; Varshney, U.; and Muntermann, J. 2013.
A Method for Taxonomy Development and Its Application
in Information Systems. _European_ _Journal_ _of_ _Information_
_Systems_ .

Pan, M.; et al. 2026. Measuring Agents in Production. In
_ICML_ .

Prana, G. A. A.; Treude, C.; Thung, F.; Atapattu, T.; and Lo,
D. 2019. Categorizing the Content of GitHub README
Files. _Empirical Software Engineering_ .

Rombaut, B. 2026. Inside the Scaffold: A Source-Code Taxonomy of Coding Agent Architectures. arXiv:2604.03515.

Sumers, T. R.; Yao, S.; Narasimhan, K.; and Griffiths, T. L.
2024. Cognitive Architectures for Language Agents. _TMLR_ .

Sun, L. 2026. Is a Pod the Right Deployment Unit for an AI
Agent? CNCF Blog.

Wu, Q.; Bansal, G.; Zhang, J.; Wu, Y.; Li, B.; Zhu, E.; Jiang,
L.; Zhang, X.; Zhang, S.; Liu, J.; Awadallah, A.; White,
R. W.; Burger, D.; and Wang, C. 2024. AutoGen: Enabling
Next-Gen LLM Applications via Multi-Agent Conversation.
In _COLM_ .

Xi, Z.; Chen, W.; Guo, X.; He, W.; Ding, Y.; Hong, B.; Zhang,
M.; Wang, J.; Jin, S.; Zhou, E.; et al. 2025. The Rise and
Potential of Large Language Model Based Agents: A Survey.
_Science China Information Sciences_ .
