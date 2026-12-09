> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Frequently asked questions
**In one sentence:** Spec-driven development differs from test-driven development and one-off prompts by maintaining a reviewed, versioned behavior description that agents derive plans, tasks, and code from, with tests binding code to spec.
## Key points
- Spec-driven development is not test-driven development: TDD writes a failing test for a small unit then code to pass it, while SDD describes whole intended behavior from which agents derive plans, tasks, and code.
- Tests are one of the best ways to bind generated code to the spec, with behavior-driven development sitting between TDD and SDD.
- A spec for AI coding must include the problem and who it is for, main user journeys, acceptance criteria for each, always-hold rules (limits, permissions, money handling), explicit out-of-scope items, and concrete examples.
- Technical choices such as frameworks and architecture belong in a separate plan; Spec Kit splits the work into a specify step and a separate plan step.
- GitHub released Spec Kit as an open source toolkit in September 2025, providing a command-line tool and commands guiding an agent through specify, plan, tasks, and implement phases, with announced support for GitHub Copilot, Claude Code, and Gemini CLI — you still need access to one of those agents.
- SDD can work on an existing codebase but is harder than greenfield: the spec must describe what already exists or the agent may ignore and recreate it, as when Birgitta Böckeler saw an agent duplicate classes despite notes describing them.
- The recommended adoption path is to start by speccing new features, record the existing constraints they touch, and expand coverage gradually rather than specifying the whole system at once.
- A prompt is a one-off instruction consumed in a single session, while a spec is reviewed, versioned, and kept after the work so later changes start from it; if nobody maintains it after the task, it is a prompt however long it is.
---
## Is spec-driven development the same as test-driven development?
**Covers:** Is spec-driven development the same as test-driven development?

No. Test-driven development writes a failing test for a small unit of code, then the code to pass it. Spec-driven development writes a description of the whole intended behavior, and AI agents derive plans, tasks and code from it. Tests are one of the best ways to bind generated code to the spec, and behavior-driven development sits between the two.

## What should a spec include for AI coding?
**Covers:** What should a spec include for AI coding?

The problem and who it is for, the main user journeys, acceptance criteria for each, the rules that must always hold (limits, permissions, money handling), what is explicitly out of scope, and a few concrete examples. Keep technical choices such as frameworks and architecture in a separate plan. Spec Kit, for example, splits the work into a specify step and a separate plan step.

## Is GitHub Spec Kit free to use?
**Covers:** Is GitHub Spec Kit free to use?

GitHub released Spec Kit as an open source toolkit in September 2025. It provides a command-line tool and a set of commands that guide an AI coding agent through specify, plan, tasks and implement phases, and GitHub's announcement lists support for agents including GitHub Copilot, Claude Code and Gemini CLI. You still need access to one of those agents to do the generation.

## Does spec-driven development work on an existing codebase?
**Covers:** Does spec-driven development work on an existing codebase?

It can, but it is harder than on a new project. The spec has to describe what already exists, or the agent may ignore existing code and recreate it; Birgitta Böckeler saw an agent duplicate classes despite notes describing them. Start by writing specs for new features, record the existing constraints they touch, and expand coverage gradually rather than specifying the whole system at once.

## What is the difference between a spec and a prompt?
**Covers:** What is the difference between a spec and a prompt?

A prompt is a one-off instruction consumed in a single session. A spec is a document that is reviewed, versioned and kept after the work is done, so later changes start from it. The distinction matters because the word spec is increasingly used loosely for any detailed prompt; if nobody maintains it after the task, it is a prompt, however long it is.

## Will spec-driven development replace reading code?
**Covers:** Will spec-driven development replace reading code?

Not soon. Even in a spec-as-source workflow, someone has to read the generated code when it fails to match the spec, and judge whether the spec or the generator is at fault. What changes is the default: reading code becomes a diagnostic activity triggered by failing tests or surprising behavior, while day-to-day review shifts to the spec and the behavior it describes.
