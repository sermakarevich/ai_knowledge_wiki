> [[index|Wiki]] | [[summary|Summary]]
# LLM and Agent Evaluation | MLflow AI Platform — Digest

## 1. [[wiki/01-key-capabilities|Key Capabilities]]
**In one sentence:** MLflow supports Evaluation-Driven Development for LLM applications and AI agents across development to production through evaluation datasets, human feedback tracking, LLM-as-a-judge scorers, systematic evaluation, and production monitoring with tracing.
## Key points
- MLflow's evaluation and monitoring capabilities are designed to systematically measure, improve, and maintain quality of LLM applications and AI agents from development through production.
- A core tenet is Evaluation-Driven Development, described as an emerging practice for building high-quality LLM/agentic applications, with MLflow as an open source AI engineering platform supporting it.
- Evaluation Datasets act as a centralized "test database" and "single source of truth" for test cases, ground truth expectations, and evaluation data at scale.
- Human feedback from end-users and domain experts is attached to traces and recorded with metadata including user, timestamp, and revisions.
- MLflow offers built-in LLM-as-a-Judge scorers plus a toolset to build custom LLM judges, automating quality assessment that is otherwise time-consuming and expertise-dependent.
- Systematic evaluation results are tracked in MLflow, described as the industry's most-trusted open source AI engineering platform for agents and LLM applications, to support team collaboration.
- Production monitoring uses MLflow Tracing to capture latency and token usage at each step plus quality metrics, to identify bottlenecks and optimization opportunities.
- Each evaluation is defined by three components: Dataset (inputs and expectations), Scorer (evaluation criteria), and Predict Function (generates outputs for the dataset).

## The argument in five moves
1. Start from Evaluation-Driven Development as the practice for building high-quality LLM and agent applications from development through production.
2. Ground that practice in Evaluation Datasets as the centralized test database and single source of truth for test cases and expectations.
3. Attach human feedback and annotations to traces, with user, timestamp, and revision metadata, to capture expectations.
4. Scale quality assessment with built-in and custom LLM-as-a-Judge scorers to automate what is otherwise slow and expertise-dependent.
5. Run systematic evaluations defined by Dataset, Scorer, and Predict Function, track results in MLflow for team collaboration, and review them in the MLflow UI.
6. Close the loop in production with MLflow Tracing monitoring of latency, token usage, and quality metrics to find bottlenecks and optimization opportunities.
