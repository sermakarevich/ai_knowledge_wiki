# LLM and Agent Evaluation | MLflow AI Platform
PDF: https://mlflow.org/docs/latest/genai/eval-monitor/ (no source.pdf in run dir; online location pinned)
Source: https://mlflow.org/docs/latest/genai/eval-monitor/
Kind: article
Fetched: 2026-11-13T06:31:48.204776+00:00
Tool: urllib

LLM and Agent Evaluation | MLflow AI Platform

Skip to main content

On this page

MLflow's evaluation and monitoring capabilities help you systematically measure, improve, and maintain the quality of your LLM applications and AI agents throughout their lifecycle from development through production.

Try the MLflow LLMs and Agents Demo

The quickest way to learn about MLflow for LLMs and AI Agents is to try the demo. Click to launch the demo ↓

#### Public Demo​

Visit demo.mlflow.org to explore a publicly hosted MLflow instance pre-loaded with sample data.

#### Starting from UI​

To start the demo, click on the "Start Demo" button on the top page of the MLflow UI.

#### Starting from CLI​

Alternatively, you can start the demo from the command line using the mlflow demo command. This option does
not require you to have a running MLflow server.

bash

uvx mlflow demo

A core tenet of MLflow's evaluation capabilities is Evaluation-Driven Development. This is an emerging practice to tackle the challenge of building high-quality LLM/Agentic applications. MLflow is an open source AI engineering platform that is designed to support this practice and help you quickly build production-quality AI agents and LLM applications.

## Key Capabilities​

Dataset Management

Human Feedback

LLM-as-a-Judge

Systematic Evaluation

Production Monitoring

#### Create and maintain a High-Quality Dataset​

Before you can evaluate your LLM application or AI agent, you need test data. Evaluation Datasets provide a centralized repository for managing test cases, ground truth expectations, and evaluation data at scale.

Think of Evaluation Datasets as your "test database" - a single source of truth for all the data needed to evaluate your AI systems. They transform ad-hoc testing into systematic quality assurance.

Learn more →

#### Track Annotation and Human Feedbacks​

Human feedback is essential for building high-quality LLM applications and AI agents that meet user expectations. MLflow supports collecting, managing, and utilizing feedback from end-users and domain experts.

Feedbacks are attached to traces and recorded with metadata, including user, timestamp, revisions, etc.

Learn more →

#### Scale Quality Assessment with Automation​

Quality assessment is a critical part of building high-quality LLM applications and AI agents, however, it is often time-consuming and requires human expertise. LLMs are powerful tools to automate quality assessment.

MLflow offers various built-in LLM-as-a-Judge scorers to help automate the process, as well as a flexible toolset to build your own LLM judges with ease.

Learn more →

#### Evaluate and Enhance quality​

Systematically assessing and improving the quality of LLM applications and AI agents is a challenge. MLflow provides a comprehensive set of tools to help you evaluate and enhance the quality of your applications.

Being the industry's most-trusted open source AI engineering platform for agents and LLM applications, MLflow provides a strong foundation for tracking your evaluation results and effectively collaborating with your team.

Learn more →

#### Monitor Applications in Production​

Understanding and optimizing LLM application and AI agent performance is crucial for efficient operations. MLflow Tracing captures key metrics like latency and token usage at each step, as well as various quality metrics, helping you identify bottlenecks, monitor efficiency, and find optimization opportunities.

Learn more →

## Running an Evaluation​

Each evaluation is defined by three components:

ComponentExample

Dataset

Inputs & expectations (and optionally pre-generated outputs and traces)

[

  {"inputs": {"question": "2+2"}, "expectations": {"answer": "4"}},

  {"inputs": {"question": "2+3"}, "expectations": {"answer": "5"}}

]

Scorer

Evaluation criteria

@scorer

def exact_match(expectations, outputs):

    return expectations == outputs

Predict Function

Generates outputs for the dataset

def predict_fn(question: str) -> str:

    response = client.chat.completions.create(

        model="gpt-4o-mini",

        messages=[{"role": "user", "content": question}]

    )

    return response.choices[0].message.content

The following example shows a simple evaluation of a dataset of questions and expected answers.

python

import os

import openai

import mlflow

from mlflow.genai.scorers import Correctness, Guidelines

client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# 1. Define a simple QA dataset

dataset =[

{

"inputs":{"question":"Can MLflow manage prompts?"},

"expectations":{"expected_response":"Yes!"},

},

{

"inputs":{"question":"Can MLflow create a taco for my lunch?"},

"expectations":{"expected_response":"No, unfortunately, MLflow is not a taco maker."},

},

]

# 2. Define a prediction function to generate responses

defpredict_fn(question:str)->str:

    response = client.chat.completions.create(

        model="gpt-4o-mini", messages=[{"role":"user","content": question}]

)

return response.choices[0].message.content

# 3.Run the evaluation

results = mlflow.genai.evaluate(

    data=dataset,

    predict_fn=predict_fn,

    scorers=[

# Built-in LLM judge

        Correctness(),

# Custom criteria using LLM judge

        Guidelines(name="is_english", guidelines="The answer must be in English"),

],

)

## Review the results​

Open the MLflow UI to review the evaluation results. You can use the following command to start the UI:

bash

mlflow server --port5000

You should see a new evaluation run is created under the "Runs" tab. Click on the run name to view the evaluation results.

## Next Steps​

### Quickstart

Learn MLflow's evaluation workflow in action.

Start evaluating →

### Evaluate Agents

Evaluate AI agents with specialized techniques and custom scorers.

Evaluate agents →

### Building Scorers

Get started with MLflow's powerful scorers for evaluating qualities.

Learn about scorers →

Key Capabilities

Running an Evaluation

Review the results

Next Steps
