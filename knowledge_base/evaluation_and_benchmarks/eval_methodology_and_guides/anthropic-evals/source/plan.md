# Plan — Demystifying evals for AI agents | Anthropic

Source: https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents (kind: article)
Research dir: /Users/sergii/ai/knowledge/media/2026-11-13-eval-driven-development/research/anthropic-evals

| # | Chunk slug | Chunk title | Planned wiki page | Covers |
|---|------------|-------------|-------------------|--------|
| 1 | 01-introduction | Introduction | 01-introduction.md | Covers why evals matter, eval structure and key terms (task, trial, grader, transcript, outcome, harness), and grader types (code, model, human) plus capability vs regression evals. |
| 2 | 02-evaluating-coding-agents | Evaluating coding agents | 02-evaluating-coding-agents.md | Covers eval techniques per agent type (coding, conversational, research, computer use) and non-determinism metrics (pass@k vs pass^k). |
| 3 | 03-collect-tasks-for-the-initial-eval-dataset | Collect tasks for the initial eval dataset | 03-zero-to-one-roadmap.md | Covers the zero-to-one roadmap: collecting tasks, building harness and graders, reading transcripts, and maintaining suites via eval-driven development. |
| 4 | 04-an-overview-of-approaches-for-understanding-ai-a | An overview of approaches for understanding AI agent performance | 04-evals-in-holistic-picture.md | Covers how automated evals combine with monitoring, A/B testing, feedback, transcript review, human studies, plus conclusion and eval-framework appendix. |
