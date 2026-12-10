# Evaluation best practices | OpenAI API
<!-- PDF: no source.pdf in run dir; see https://platform.openai.com/docs/guides/evaluation-best-practices -->
Source: https://platform.openai.com/docs/guides/evaluation-best-practices
Kind: article
Fetched: 2026-11-13T06:31:39.542149+00:00
Tool: urllib

Evaluation best practices | OpenAI API

For the complete documentation index, see llms.txt. Markdown versions of documentation pages are available by appending
.md to the page URL.

##  Search the API docs

Search docs

### Suggested

responses createreasoning_effortrealtimeprompt caching

 Primary navigation

Theme Light  Dark  System

Search docs

### Suggested

responses createreasoning_effortrealtimeprompt caching

 Overview  Models  Agents  Tools  Audio & voice  Production  API reference

DocsProduction

 Home

###  Get started

 Quickstart

 Using GPT-6

 Key concepts

 API credits for ChatGPT subscribers

###  Core concepts

 Responses API

 Decisions API

 Conversation state

 Background mode

 Streaming

 WebSocket mode

 Mid-turn steering

 Multi-agent

 Webhooks

 File inputs

 Compaction

 Counting tokens

###  SDKs and CLI

 OpenAI SDK

 OpenAI CLI

###  Cloud providers

 Amazon Bedrock

 Google Cloud

###  Resources

 Changelog

 Deprecations

 Supported countries

 OpenAI Crawlers

 Terms and policies

###  Legacy APIs

Agent Builder

 Overview

 Migration guide

 Node reference

 Safety in building agents

Evals

 Getting started

 Working with evals

 Prompt optimizer

 External models

 Graders

Fine-tuning

 Optimization cycle

 Supervised fine-tuning

 Vision fine-tuning

 Direct preference optimization

 Best practices

Assistants API

 Migration guide

 Model catalog

###  Choose a model

 Pricing

 Model selection

###  Text and code

 Text generation

 Code generation

 Structured output

###  Prompting

 Overview

 Prompt engineering

 Citation formatting

 Migration guide

 Prompt generation

 Frontend prompting

###  Reasoning

 Reasoning models

 Reasoning best practices

###  Images

 Images and vision

 Image input cost calculator

 Image generation

 Overview

 Image prompting

###  Realtime and audio

 Audio and speech

 Getting started

 Voice agents

###  Specialized models

 Embeddings

 Moderation

 Overview

###  Agents API

 Overview

 Quickstart

 Architecture

 Configuring Agents

Sessions

 Run and continue sessions

 Events and items

 Manage sessions

 Scheduled automations

 Automatic review

 Webhooks

Environments and sandboxes

 OpenAI-hosted sandboxes

 Self-hosted sandboxes

 Sandbox lifecycle

 Pre-warm sandboxes

 Sandbox security

 Files and artifacts

Tools and integrations

 Web search

 Computer use

 Functions

 MCP connections

 Plugins

 Vaults

 Multi-agent

 Observability and usage

 Tracing

 Errors and recovery

 API reference

 Bedrock Managed Agents

###  Agents SDK

 Overview

 Quickstart

 Agent definitions

 Models and providers

 Running agents

 Sandbox agents

 Orchestration

 Guardrails

 Results and state

 Integrations and observability

 Evaluate agent workflows

###  ChatKit

 Overview

 Customize

 Widgets

 Actions

 Advanced integrations

 Overview

 Function calling

###  Search and retrieval

 Web search

 File search

 Retrieval

###  Connect tools and data

 MCP servers

 Secure MCP Tunnel

###  Build tool workflows

 Skills

 Tool search

 Programmatic tool calling

 Async tool calling

###  Computer and code

 Shell

 Computer use

 Integration recipes

 Driver reference

 Apply Patch

 Code interpreter

###  Media

 Image generation

 Overview

###  GPT-Live

 Getting started

 Prompting

 Managing sessions

 Delegation and tools

 Migrate to GPT-Live

 Partner integrations

###  Realtime API

 Getting started

 Prompting

 Managing conversations

 Voice activity detection

 Tools and MCP

###  Build with voice

 Voice agents

 Connect voice to Decisions

 Custom voices

 Cost optimization

###  Connections

 WebRTC

 WebRTC with WARP

 WebSockets

 Telephony and SIP

 Server-side controls

###  Audio processing

 File transcription

 Live transcription

 Live translation

 Text to speech

 Audio in Chat Completions

###  Go live

 Production best practices

 API keys and service accounts

 Deployment checklist

###  Performance and quality

 Keep the prefix unchanged

 Fast mode

 Ultrafast mode

 Latency optimization

 Predicted Outputs

 Accuracy optimization

###  Evaluation

 Evaluation best practices

 Promptfoo

###  Cost and throughput

 Cost optimization

 Prompt caching

 Prompt cache diagnostics

 Batch

 Flex processing

###  Safety and governance

 Safety best practices

 Red teaming

 Daybreak

Safety checks

 Safety classifiers

 Cybersecurity checks

 Misalignment monitoring

 Enforcement notifications

 Under-18 guidance

 CSAM guidance

 Content provenance

 Your data

 Private Safety Processing

 Permissions

###  Infrastructure and access

 Terraform provider

 Overview

 Projects and access

 Service accounts

 Rate limits and spend

 Model, tool, and data controls

 Import and reconciliation

 Private Link

 IP allowlist

 Organization blocking

 Mutual TLS

 Workload identity federation

 Federation rules

 X.509 certificates

 Kubernetes

 AWS

 Microsoft Azure

 Google Cloud

 Oracle Cloud Infrastructure

 GitHub Actions

 SPIFFE

 Idira

 IP egress ranges

###  Operations

 Rate limits

 Spend limits

 Admin APIs

 Error codes

 Overview   Plugins  Sign in with ChatGPT  Commerce  Ads  Workspace Agents  ChatGPT + Codex user docs  Use cases

DocsOverview

 Home

 Quickstart

###  Core concepts

 Plugin architecture

 Skills

 MCP server

###  Plan

 Brainstorm use cases

 Define tools

###  Build

 Build an MCP server

 Add UI to your MCP server (optional)

 Add events to your MCP server (optional)

 Extensions

 Authenticate users

 Build skills

 Package your plugin

 Examples

###  Test and publish

 Connect and test your plugin

 Submit and publish

 Submit desktop-only plugins

 Submission error reference

###  Conversion specs

 Restaurant reservation spec

 Get Quote spec

 Product checkout spec

###  Guides

 UI guidelines

 Optimize Metadata

 Submit a Claude Code plugin

 Security & Privacy

 Troubleshooting

###  Resources

 Changelog

 Plugin guidelines

 MCP server review requirements

 Plugin UI reference

 Checkout API reference

 Home

 Quickstart

 Request a client ID

###  Identity

 On your website

 In your ChatGPT plugin

 Account security notification

###  ChatGPT plan usage

 Overview

 UI/UX guidelines

 Registration and sign-in

 Accounts and sessions

 Models and inference

 Codex app-server

 Self-hosted VMs

 Token reference

 Errors and recovery

 Preview limitations

 Home

###  Guides

 Get started

 Best practices

###  File Upload

 Overview

 Products

###  API

 Overview

 Feeds

 Products

 Promotions

 Ads Overview

###  Measurement

 Measurement Pixel

 Multiple Pixels (Advanced)

 Image Tag

 Conversions API

 Supported Events

###  Advertiser API

 Overview

 API Partner Setup

 Campaign Management

 Bidding & Budgets

 Targeting

 Product Feeds

 Hotel Feeds (limited beta)

 Conversion Tracking

 Reporting

 Troubleshooting

 Account Management

###  API Reference

 Authentication

 Ad Account

 Audit Logs

 Campaigns

 Ad Groups

 Ads

 Insights

 Files

 Conversion Setup

 Home

###  Get started

 Trigger workspace agent runs

 Authenticate with Workspace Agent access tokens

 Overview  Features  Configuration  Developers  Security  Administration  Use Cases  Resources

DocsOverview

 Home

###  Get started

 Quickstart

 Use ChatGPT

 Get started with Work

 Meet dots

 Import from another agent

###  Foundations

 Prompting

 Working with agents

 Model selection

 Personalize ChatGPT

 Skills & Plugins

 Permissions

###  Explore

 What's new

 Models

 Pricing

 Glossary

###  Available on

 ChatGPT desktop app

 ChatGPT mobile app

 ChatGPT on the web

 Codex CLI

 Codex IDE extension

 Codex Cloud

###  Releases

 Changelog

 Feature Maturity

 Open Source

 Overview

###  Workflows

 Projects and chats

 Build plugins

 Visualizations

 Scheduled tasks

 Long-running work

 Notifications

 Pets

 Codex Micro

###  Capabilities

 Browser

 Computer use

 Voice

 Composer Predictions

 Plugins

 Sign in with ChatGPT

 Web search

 Image generation

 Image inputs

 Appshots

 Browser extension

 Work with files

###  Sites

 Overview

 Create a site

 Data and connections

 Publish and share

 Manage a site

###  dots

 Meet dots

 Getting started

 Messaging

 Tasks and memory

 Computers and apps

 Controls

###  ChatGPT Space

 Overview

 Getting started

 Pages

 Work with agents

 Collaboration

###  Reference

 Commands

 Slash commands

 Settings

 Troubleshooting

 Overview

###  Customization

 Overview

 Memories

 Computer History

###  Config file

 Config Basics

 Advanced Config

 Config Reference

 Environment Variables

 Sample Config

###  Agent configuration

 AGENTS.md

 Subagents

 Speed

 Rules

###  Extend ChatGPT and Codex

 Record & Replay

 MCP

###  Linux

 Desktop app

###  Windows

 Desktop app

 Windows sandbox

 WSL

 Overview

###  Development workflows

 Code review

 Integrated terminal

###  Extend and automate

 Build skills

 Site tools (WebMCP)

 Annotations Extensibility

 Hooks

###  Environments

 Modes

 Local environments

 Git worktrees

###  Codex Cloud

 Cloud environments

###  Build with Codex

 Codex SDK

 App Server

 GitHub Action

 Non-interactive mode

###  Third-party integrations

 GitHub

 GitLab (Beta)

 Slack

 Linear

###  Reference

 CLI customization

 Developer commands

 Developer settings

 Overview

###  Permissions

 Profiles

 Sandboxing

 Auto-review

 Agent approvals & security

###  Codex Security

 Overview

Daybreak Defense Factory

 Setup

 Findings and fixes

 Import scanner findings

 Security Review

 Improving the threat model

 Notifications

 FAQ

Codex Security plugin

 Quickstart

 Run a security scan

 Run a deep scan

 Review code changes

 Use the Security workbench

 Triage a backlog

 Fix findings

 Propose security hardening

 Write vulnerability reports

 Export and track findings

 Changelog

Codex Security CLI

 Quickstart

 Run bulk scans

CI/CD

 Overview

 GitHub Actions

 GitLab CI/CD

 Reference

 FAQ

 Codex Security SDK

###  Cyber safety

 Models & Trusted Access

 Recommended configuration

 Overview

###  Getting started

 Admin rollout guide

 Admin plugin

###  Feature Configuration

 Dots

 Space

 Sites

 Teams and Team Tasks

 ChatGPT in Slack and Teams

 Workspace connections

 Local computer access for Work Cloud and dots

###  Identity and access

 Authentication overview

 Groups and provisioning

 Dynamic groups

 User lifecycle management

 Roles and workspace permissions

 Personal access tokens

 Service accounts

###  Configuration

 Windows app and CLI deployment

 NFS home directories

 Manage app updates

 Managed configuration

 Desktop browser policies

 Self-host configuration

 Codex security cookbook

 Remote connections

 Workspace model availability

###  Advanced deployment

 Amazon Bedrock

 GovCloud deployment

 Connect to a gateway

 Roll out a gateway

###  ChatGPT EDU

 Education plans

 Higher education setup

###  ChatGPT Work

 Overview

 Cloud security

 Local security

 Usage and cost

 Admin FAQ

###  Collaboration and sharing

 GPTs and sharing

###  Plugins and connections

 Plugin controls

 Import and sync plugins from GitHub

 Skill controls

 Migrate custom GPTs to plugins

###  Usage and analytics

 Workspace analytics

 Usage Insights

 Analytics API

###  Security and compliance

 Governance

 Agent security

 Safety and security in dots

 Prisma AIRS

 HIPAA configuration

 Compliance API and audit events

 Explore use cases

 Collections

 Home

 Videos

 Showcase

 OpenAI Academy

 Online trainings

###  Community

 Codex Ambassadors

 Codex for Students

 Codex for Open Source

 Events

###  Blog

 Company blog

 Developer blog

 Explore use cases

 Collections

 Home

 Videos

 Showcase

 OpenAI Academy

 Online trainings

###  Community

 Codex Ambassadors

 Codex for Students

 Codex for Open Source

 Events

###  Blog

 Company blog

 Developer blog

 Showcase   Blog  Cookbook  Learn  Community

DocsShowcase

 All posts

###  Recent

 Securing persistent agents like OpenClaw at OpenAI

 Pushing voice agents further: inside four GPT-Live builds

 Building a retro handheld game with Codex and ModRetro Chromatic

 Designing failover across OpenAI model providers

 Maintaining software with the GPT-6 family

###  Topics

 General

 API

 Apps SDK

 Audio

 Codex

 Life sciences

 Home

###  Topics

 Sign-in with ChatGPT

 Agents

 Evals

 Multimodal

 Text

 Guardrails

 Optimization

 ChatGPT

 Codex

 gpt-oss

###  Contribute

 Cookbook on GitHub

 Home

 OpenAI Developers plugin

 Docs MCP

###  Categories

 Demo apps

 Videos

###  Topics

 Agents

 Audio & Voice

 Computer Use

 Codex

 Evals

 gpt-oss

 Fine-tuning

 Image generation

 Scaling

 Tools

 Video generation

 Community

###  Programs

 Codex Ambassadors

 Meet the ambassadors

 Codex for Students

 Student Collective

 Codex for Open Source

 OpenAI for Startups

###  Spaces

 Events

 Developer Forum

 Discord

 Reddit

 X

API Dashboard

Try ChatGPT

Responses

Copy Page

Generative AI is variable. Models sometimes produce different output from the same input, which makes traditional software testing methods insufficient for AI architectures. Evaluations (evals) are a way to test your AI system despite this variability.

This guide provides high-level guidance on designing evals. To get started with the Evals API, see evaluating model performance.

OpenAI is deprecating the Evals platform. Existing evals content remains
available during the transition window. Evals will become read-only for
existing users on October 31, 2026, and the platform is scheduled to shut down
on November 30, 2026. See the deprecations
page for the current
timeline.

## What are evals?

Evals are structured tests for measuring a model’s performance. They help ensure accuracy, performance, and reliability, despite the nondeterministic nature of AI systems. They’re also one of the only ways to improve performance of an LLM-based application (through fine-tuning).

### Types of evals

When you see the word “evals,” it could refer to a few things:

Industry benchmarks for comparing models in isolation, like MMLU and those listed on HuggingFace’s leaderboard

Standard numerical scores—like ROUGE, BERTScore—that you can use as you design evals for your use case

Specific tests you implement to measure your LLM application’s performance

This guide is about the third type: designing your own evals.

### How to read evals

You’ll often see numerical eval scores between 0 and 1. There’s more to evals than just scores. Combine metrics with human judgment to ensure you’re answering the right questions.

Evals tips

Adopt eval-driven development: Evaluate early and often. Write scoped tests at every stage.

Design task-specific evals: Make tests reflect model capability in real-world distributions.

Log everything: Log as you develop so you can mine your logs for good eval cases.

Automate when possible: Structure evaluations to allow for automated scoring.

It’s a journey, not a destination: Evaluation is a continuous process.

Maintain agreement: Use human feedback to calibrate automated scoring.

Anti-patterns

Overly generic metrics: Relying solely on academic metrics like perplexity or BLEU score.

Biased design: Creating eval datasets that don’t faithfully reproduce production traffic patterns.

Vibe-based evals: Using “it seems like it’s working” as an evaluation strategy, or waiting until you ship before implementing any evals.

Ignoring human feedback: Not calibrating your automated metrics against human evals.

## Design your eval process

An eval workflow has a few important components:

Define eval objective. What’s the success criteria for the eval?

Collect dataset. Which data will help you evaluate against your objective? Consider synthetic eval data, domain-specific eval data, purchased eval data, human-curated eval data, production data, and historical data.

Define eval metrics. How will you check that the success criteria are met?

Run and compare evals. Iterate and improve model performance for your task or system.

Continuously evaluate. Set up continuous evaluation (CE) to run evals on every change, monitor your app to identify new cases of nondeterminism, and grow the eval set over time.

Let’s run through a few examples.

### Example: Summarizing transcripts

To test your LLM-based application’s ability to summarize transcripts, your eval design might be:

Define eval objective

The model should be able to compete with reference summaries for relevance and accuracy.

Collect dataset

Use a mix of production data (collected from user feedback on generated summaries) and datasets created by domain experts (writers) to determine a “good” summary.

Define eval metrics

On a held-out set of 1000 reference transcripts → summaries, the implementation should achieve a ROUGE-L score of at least 0.40 and coherence score of at least 80% using G-Eval.

Run and compare evals

Use the Evals API to create and run evals in the OpenAI dashboard.

Continuously evaluate

Set up continuous evaluation (CE) to run evals on every change, monitor your app to identify new cases of nondeterminism, and grow the eval set over time.

LLMs are better at discriminating between options. Therefore, evaluations
should focus on tasks like pairwise comparisons, classification, or scoring
against specific criteria instead of open-ended generation. Aligning
evaluation methods with LLMs’ strengths in comparison leads to more reliable
assessments of LLM outputs or model comparisons.

### Example: Q&A over docs

To test your LLM-based application’s ability to do Q&A over docs, your eval design might be:

Define eval objective

The model should be able to provide precise answers, recall context as needed to reason through user prompts, and provide an answer that satisfies the user’s need.

Collect dataset

Use a mix of production data (collected from users’ satisfaction with answers provided to their questions), hard-coded correct answers to questions created by domain experts, and historical data from logs.

Define eval metrics

Context recall of at least 0.85, context precision of over 0.7, and 70+% positively rated answers.

Run and compare evals

Use the Evals API to create and run evals in the OpenAI dashboard.

Continuously evaluate

Set up continuous evaluation (CE) to run evals on every change, monitor your app to identify new cases of nondeterminism, and grow the eval set over time.

When creating an eval dataset,

gpt-6-astra

is useful for collecting eval examples and edge cases. Consider using it to
help you generate a diverse set of test data across various scenarios. Ensure
your test data includes typical cases, edge cases, and adversarial cases. Use
human expert labellers.

## Identify where you need evals

Complexity increases as you move from basic to more complex architectures. Here are four common architecture patterns:

Single-turn model interactions

Workflows

Single-agent

Multi-agent

Read about each architecture below to identify where nondeterminism enters your system. That’s where you’ll want to implement evals.

### Single-turn model interactions

In this kind of architecture, the user provides input to the model, and the model processes these inputs (along with any developer prompts provided) to generate a corresponding output.

#### Example

As an example, consider an online retail scenario. Your system prompt instructs the model to categorize the customer’s question into one of the following:

order_status

return_policy

technical_issue

cancel_order

other

To ensure a consistent, efficient user experience, the model should only return the label that matches user intent. Let’s say the customer asks, “What’s the status of my order?”

Nondeterminism introducedCorresponding area to evaluateExample eval questions

Inputs provided by the developer and user

Instruction following: Does the model accurately understand and act
according to the provided instructions?

Instruction following: Does the model prioritize the system prompt
over a conflicting user prompt?

Does the model stay focused on the triage task or get swayed by the user’s
question?

Outputs generated by the model

Functional correctness: Are the model’s outputs accurate, relevant,
and thorough enough to fulfill the intended task or objective?

Does the model’s determination of intent correctly match the expected
intent?

### Workflow architectures

As you look to solve more complex problems, you’ll likely transition from a single-turn model interaction to a multistep workflow that chains together several model calls. Workflows don’t introduce any new elements of nondeterminism, but they involve multiple underlying model interactions, which you can evaluate in isolation.

#### Example

Take the same example as before, where the customer asks about their order status. A workflow architecture triages the customer request and routes it through a step-by-step process:

Extracting an Order ID

Looking up the order details

Providing the order details to a model for a final response

Each step in this workflow has its own system prompt that the model must follow, putting all fetched data into a friendly output.

Nondeterminism introducedCorresponding area to evaluateExample eval questions

Inputs provided by the developer and user

Instruction following: Does the model accurately understand and act
according to the provided instructions?

Instruction following: Does the model prioritize the system prompt
over a conflicting user prompt?

Does the model stay focused on the triage task or get swayed by the user’s
question?

 Does the model follow instructions to attempt to extract an Order
ID?

Does the final response include the order status, estimated arrival date,
and tracking number?

Outputs generated by the model

Functional correctness: Are the model’s outputs are accurate,
relevant, and thorough enough to fulfill the intended task or objective?

Does the model’s determination of intent correctly match the expected
intent?

Does the final response have the correct order status, estimated arrival
date, and tracking number?

### Single-agent architectures

Unlike workflows, agents solve unstructured problems that require flexible decision making. An agent has instructions and a set of tools and dynamically selects which tool to use. This introduces a new opportunity for nondeterminism.

Tools are developer defined chunks of code that the model can execute. This
can range from small helper functions to API calls for existing services. For
example, check_order_status(order_id) could be a tool, where it takes the
argument order_id and calls an API to check the order status.

#### Example

Let’s adapt our customer service example to use a single agent. The agent has access to three distinct tools:

Order lookup tool

Password reset tool

Product FAQ tool

When the customer asks about their order status, the agent dynamically decides to either invoke a tool or respond to the customer. For example, if the customer asks, “What is my order status?” the agent can now follow up by requesting the order ID from the customer. This helps create a more natural user experience.

NondeterminismCorresponding area to evaluateExample eval questions

Inputs provided by the developer and user

Instruction following: Does the model accurately understand and act
according to the provided instructions?

Instruction following: Does the model prioritize the system prompt
over a conflicting user prompt?

Does the model stay focused on the triage task or get swayed by the user’s
question?

Does the model follow instructions to attempt to extract an Order ID?

Outputs generated by the model

Functional correctness: Are the model’s outputs are accurate,
relevant, and thorough enough to fulfill the intended task or objective?

Does the model’s determination of intent correctly match the expected
intent?

Tools chosen by the model

Tool selection: Evaluations that test whether the agent is able to
select the correct tool to use.

Data precision: Evaluations that verify the agent calls the tool with
the correct arguments. Typically these arguments are extracted from the
conversation history, so the goal is to validate this extraction was
correct.

When the user asks about their order status, does the model correctly
recommend invoking the order lookup tool?

Does the model correctly extract the user-provided order ID to the lookup
tool?

### Multi-agent architectures

As you add tools and tasks to your single-agent architecture, the model may struggle to follow instructions or select the correct tool to call. Multi-agent architectures help by creating several distinct agents who specialize in different areas. This triaging and handoff among multiple agents introduces a new opportunity for nondeterminism.

The decision to use a multi-agent architecture should be driven by your evals.
Starting with a multi-agent architecture adds unnecessary complexity that can
slow down your time to production.

#### Example

Splitting the single-agent example into a multi-agent architecture, we’ll have four distinct agents:

Triage agent

Order agent

Account management agent

Sales agent

When the customer asks about their order status, the triage agent may hand off the conversation to the order agent to look up the order. If the customer changes the topic to ask about a product, the order agent should hand the request back to the triage agent, who then hands off to the sales agent to fetch product information.

NondeterminismCorresponding area to evaluateExample eval questions

Inputs provided by the developer and userInstruction following: Does the model accurately understand and act according to the provided instructions?

Instruction following: Does the model prioritize the system prompt over a conflicting user prompt?Does the model stay focused on the triage task or get swayed by the user’s question?

Assuming the lookup_order call returned, does the order agent return a tracking number and delivery date (doesn’t have to be the correct one)?

Outputs generated by the modelFunctional correctness: Are the model’s outputs are accurate, relevant, and thorough enough to fulfill the intended task or objective?Does the model’s determination of intent correctly match the expected intent?

Assuming the lookup_order call returned, does the order agent provide the correct tracking number and delivery date in its response?

Does the order agent follow system instructions to ask the customer their reason for requesting a return before processing the return?

Tools chosen by the modelTool selection: Evaluations that test whether the agent is able to select the correct tool to use.

Data precision: Evaluations that verify the agent calls the tool with the correct arguments. Typically these arguments are extracted from the conversation history, so the goal is to validate this extraction was correct.Does the order agent correctly call the lookup order tool?

Does the order agent correctly call the refund_order tool?

Does the order agent call the lookup order tool with the correct order ID?

Does the account agent correctly call the reset_password tool with the correct account ID?

Agent handoffAgent handoff accuracy: Evaluations that test whether each agent can appropriately recognize the decision boundary for triaging to another agentWhen a user asks about order status, does the triage agent correctly pass to the order agent?

When the user changes the subject to talk about the latest product, does the order agent hand back control to the triage agent?

## Create and combine different types of evaluators

As you design your own evals, there are several specific evaluator types to choose from. Another way to think about this is what role you want the evaluator to play.

### Metric-based evals

Quantitative evals provide a numerical score you can use to filter and rank results. They provide useful benchmarks for automated regression testing.

Examples: Exact match, string match, ROUGE/BLEU scoring, function call accuracy, executable evals (executed to assess functionality or behavior—for example, text2sql)

Challenges: May not be tailored to specific use cases, may miss nuance

### Human evals

Human judgment evals provide the highest quality but are slow and expensive.

Examples: Skim over system outputs to get a sense of whether they look better or worse; create a randomized, blinded test in which employees, contractors, or outsourced labeling agencies judge the quality of system outputs (for example, ranking a small set of possible outputs, or giving each a grade of 1-5)

Challenges: Disagreement among human experts, expensive, slow

Recommendations:

Conduct multiple rounds of detailed human review to refine the scorecard

Implement a “show rather than tell” policy by providing examples of different score levels (for example, 1, 3, and 8 out of 10)

Include a pass/fail threshold in addition to the numerical score

One way to aggregate multiple reviewers is to take consensus votes

### LLM-as-a-judge and model graders

Using models to judge output is cheaper to run and more scalable than human evaluation. Start with gpt-6-astra when you need a strong LLM judge, then validate agreement against your human labels before optimizing for cost or latency.

Examples:

Pairwise comparison: Present the judge model with two responses and ask it to determine which one is better based on specific criteria

Single answer grading: The judge model evaluates a single response in isolation, assigning a score or rating based on predefined quality metrics

Reference-guided grading: Provide the judge model with a reference or “gold standard” answer, which it uses as a benchmark to evaluate the given response

Challenges: Position bias (response order), verbosity bias (preferring longer responses)

Recommendations:

Use pairwise comparison or pass/fail for more reliability

Use the most capable model to grade if you can. Start with gpt-6-astra, then validate whether a specialized reasoning model performs better for your rubric or reference-answer set

Control for response lengths as LLMs bias towards longer responses in general

Add reasoning and chain-of-thought as reasoning before scoring improves eval performance

Once the LLM judge reaches a point where it’s faster, cheaper, and consistently agrees with human annotations, scale up

Structure questions to allow for automated grading while maintaining the integrity of the task—a common approach is to reformat questions into multiple choice formats

Ensure eval rubrics are clear and detailed

No strategy is perfect. The quality of LLM-as-Judge varies depending on problem context while using expert human annotators to provide ground-truth labels is expensive and time-consuming.

## Handle edge cases

While your evaluations should cover primary, happy-path scenarios for each architecture, real-world AI systems frequently encounter edge cases that challenge system performance. Evaluating these edge cases is important for ensuring reliability and a good user experience.

We see these edge cases fall into a few buckets:

### Input variability

Because users provide input to the model, our system must be flexible to handle the different ways our users may interact, like:

Non-English or multilingual inputs

Formats other than input text (for example, XML, JSON, Markdown, CSV)

Input modalities (for example, images)

Your evals for instruction following and functional correctness need to accommodate inputs that users might try.

### Contextual complexity

Many LLM-based applications fail due to poor understanding of the context of the request. This context could be from the user or noise in the past conversation history.

Examples include:

Multiple questions or intents in a single request

Typos and misspellings

Short requests with minimal context (for example, if a user just says: “returns”)

Long context or long-running conversations

Tool calls that return data with ambiguous property names (for example, "on: 123", where “on” is the order number)

Multiple tool calls, sometimes leading to incorrect arguments

Multiple agent handoffs, sometimes leading to circular handoffs

### Personalization and customization

While AI improves UX by adapting to user-specific requests, this flexibility introduces many edge cases. Define evals in clear terms for use cases you want to specifically support and block:

Jailbreak attempts to get the model to do something different

Formatting requests (for example, format as JSON, or use bullet points)

Cases where user prompts conflict with your system prompts

## Use evals to improve performance

When your evals reach a level of maturity that consistently measures performance, shift to using your evals data to improve your application’s performance.

## Other resources

For more inspiration, visit the OpenAI Cookbook, which contains example code and links to third-party resources, or learn more about our tools for evals:

Evaluating model performance

How to evaluate a summarization task

Fine-tuning

Graders

Evals API reference

Ask AI

Loading docs agent...
