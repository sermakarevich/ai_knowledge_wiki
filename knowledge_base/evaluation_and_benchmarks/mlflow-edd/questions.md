---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: LLM and Agent Evaluation | MLflow AI Platform

### Q1. What is Evaluation-Driven Development in MLflow, and what stages does it cover?

> [!tip]- Answer
> It is the practice of building high-quality LLM applications and AI agents by testing and measuring quality in a planned way instead of by hand. It covers the full loop from early development to live production, using shared test data, quality checks, and monitoring. See [[wiki/01-key-capabilities|Key Capabilities]].

### Q2. What are Evaluation Datasets, and why does MLflow call them a "test database"?

> [!tip]- Answer
> They are a central place to store test cases, expected answers, and other evaluation data at scale. They are called a "test database" and single source of truth because they turn one-off manual testing into repeated, organized quality checks. See [[wiki/01-key-capabilities|Key Capabilities]].

### Q3. How does MLflow record human feedback and annotations?

> [!tip]- Answer
> Feedback from end-users and domain experts is attached to traces so each comment stays linked to the run it describes. Each entry is saved with metadata such as user, timestamp, and revisions. See [[wiki/01-key-capabilities|Key Capabilities]].

### Q4. How do MLflow's built-in and custom LLM-as-a-Judge scorers help teams check quality?

> [!tip]- Answer
> Checking answers by hand is slow and needs expert time, so MLflow offers ready-made LLM judges to automate it. Teams can also build their own judges with MLflow's toolset to check rules that matter to them, such as correctness or writing in English. See [[wiki/01-key-capabilities|Key Capabilities]].

### Q5. What three components define each MLflow evaluation, with an example of each?

> [!tip]- Answer
> Each evaluation needs a Dataset with inputs and expectations, a Scorer with the quality rules, and a Predict Function that makes outputs for the dataset. For example, inputs like {"question": "2+2"} with expected "4", a scorer like exact_match, and a predict function calling gpt-4o-mini. See [[wiki/01-key-capabilities|Key Capabilities]].

### Q6. How does MLflow help teams run evaluations, track results, and review them?

> [!tip]- Answer
> Teams run an evaluation with a call like mlflow.genai.evaluate using their dataset, predict function, and scorers such as Correctness and Guidelines. Results are tracked in MLflow for team review, and a new run can be opened in the MLflow UI under the Runs tab. See [[wiki/01-key-capabilities|Key Capabilities]].

### Q7. How does MLflow Tracing help monitor LLM applications in production?

> [!tip]- Answer
> It captures key numbers at each step, such as latency and token usage, plus quality measures for the answers. Teams use these to spot slow steps, watch costs and efficiency, and find chances to improve. See [[wiki/01-key-capabilities|Key Capabilities]].

### Q8. A small team launching a support chatbot can only set up one thing first: a small evaluation dataset, custom LLM judges, or production tracing. What should they choose and why?

> [!tip]- Answer
> They should start with a small evaluation dataset of typical questions and expected answers, since it becomes the shared baseline every other check depends on. Custom judges and production tracing add value later, but without agreed test cases the team cannot compare changes fairly or know what "good" means. See [[wiki/01-key-capabilities|Key Capabilities]].
