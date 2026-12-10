[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Key Capabilities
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
---
## Create and maintain a High-Quality Dataset
**Covers:** "Create and maintain a High-Quality Dataset" subsection

Before evaluation, test data is needed. Per chunk:

> "Evaluation Datasets provide a centralized repository for managing test cases, ground truth expectations, and evaluation data at scale."

> "Think of Evaluation Datasets as your 'test database' - a single source of truth for all the data needed to evaluate your AI systems. They transform ad-hoc testing into systematic quality assurance."

## Track Annotation and Human Feedbacks
**Covers:** "Track Annotation and Human Feedbacks" subsection

> "Human feedback is essential for building high-quality LLM applications and AI agents that meet user expectations. MLflow supports collecting, managing, and utilizing feedback from end-users and domain experts."

> "Feedbacks are attached to traces and recorded with metadata, including user, timestamp, revisions, etc."

## Scale Quality Assessment with Automation
**Covers:** "Scale Quality Assessment with Automation" subsection

> "Quality assessment is a critical part of building high-quality LLM applications and AI agents, however, it is often time-consuming and requires human expertise. LLMs are powerful tools to automate quality assessment."

> "MLflow offers various built-in LLM-as-a-Judge scorers to help automate the process, as well as a flexible toolset to build your own LLM judges with ease."

## Evaluate and Enhance quality
**Covers:** "Evaluate and Enhance quality" subsection

> "Systematically assessing and improving the quality of LLM applications and AI agents is a challenge. MLflow provides a comprehensive set of tools to help you evaluate and enhance the quality of your applications."

> "Being the industry's most-trusted open source AI engineering platform for agents and LLM applications, MLflow provides a strong foundation for tracking your evaluation results and effectively collaborating with your team."

## Monitor Applications in Production
**Covers:** "Monitor Applications in Production" subsection

> "Understanding and optimizing LLM application and AI agent performance is crucial for efficient operations. MLflow Tracing captures key metrics like latency and token usage at each step, as well as various quality metrics, helping you identify bottlenecks, monitor efficiency, and find optimization opportunities."

## Running an Evaluation — three components
**Covers:** "Running an Evaluation" subsection

Each evaluation is defined by three components (Component / Example from chunk):

| Component | Example in chunk |
|---|---|
| Dataset | Inputs and expectations (and optionally pre-generated outputs and traces), e.g. `[{"inputs": {"question": "2+2"}, "expectations": {"answer": "4"}}, {"inputs": {"question": "2+3"}, "expectations": {"answer": "5"}}]` |
| Scorer | Evaluation criteria, e.g. `@scorer def exact_match(expectations, outputs): return expectations == outputs` |
| Predict Function | Generates outputs for the dataset, e.g. `def predict_fn(question: str) -> str` calling `client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "user", "content": question}])` |

Worked example in chunk:

- Dataset of two QA rows: `{"inputs": {"question": "Can MLflow manage prompts?"}, "expectations": {"expected_response": "Yes!"}}` and `{"inputs": {"question": "Can MLflow create a taco for my lunch?"}, "expectations": {"expected_response": "No, unfortunately, MLflow is not a taco maker."}}`.
- Prediction function uses `openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))` with `model="gpt-4o-mini"`.
- Evaluation call: `mlflow.genai.evaluate(data=dataset, predict_fn=predict_fn, scorers=[Correctness(), Guidelines(name="is_english", guidelines="The answer must be in English")])`, importing `from mlflow.genai.scorers import Correctness, Guidelines`.

Demo entry points in chunk:

- Public demo at `demo.mlflow.org`, "Start Demo" button in MLflow UI, or CLI `uvx mlflow demo` (no running server required).

## Review the results
**Covers:** "Review the results" subsection

> "Open the MLflow UI to review the evaluation results."

Command given: `mlflow server --port5000`. A new evaluation run appears under the "Runs" tab; clicking the run name shows results.

**Covers:** Covers MLflow's key evaluation and monitoring capabilities for LLM applications and AI agents across the development-to-production lifecycle.
