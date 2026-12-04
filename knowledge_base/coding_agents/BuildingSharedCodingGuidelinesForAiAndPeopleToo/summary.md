# Building shared coding guidelines for AI (and people too) - Stack Overflow

**Article:** [Building shared coding guidelines for AI (and people too)](https://stackoverflow.blog/2026/03/26/coding-guidelines-for-ai-agents-and-people-too/) — Stack Overflow, 2026-03-26

## Human Readable TL;DR

Engineers now have computer helpers write much of the code from their designs, so teams need to write down clearly how they want that code to look and work. These helpers are fast but they do not know the history and habits of a team, so every rule has to be stated plainly with examples of right and wrong. When the written rules are clear and kept up to date from mistakes, both the helpers and people can build code that fits together and is easier to check.

## TL;DR

The article argues that as engineers in 2026 write less code by hand and rely on coding agents that build from designs, shared coding guidelines become the mechanism that grounds non-deterministic agent output in enterprise standards and existing production systems. Because agents lack human tacit learning from codebase exposure and cannot be assumed to know team methodologies, culture, or intentional deviations from best practices, guidelines for agents must be more explicit, demonstrative, and predictable while remaining good documentation for people as well. The piece prescribes concrete practices for achieving this: constrain agents to the current stack and build and deployment systems, specify small stylistic and operational decisions, write clear and consistent rules with objective reasons and edge cases, provide correct versus incorrect examples plus a gold-standard file, and treat errors and team dialogue as feedback for iteratively updating the standards file while retaining linters and static analysis.

---

## Problem & Motivation

The article starts from the scaling problem of shared engineering work, where individual quirks and styles create inconsistency across a growing codebase that organizations have historically managed with ticketing, process, pipelines, and coding standards. This problem intensifies as software engineers shift toward having coding agents write code based on their designs, since most code generators now support guidelines files but agents still need to follow enterprise standards to contribute safely. Unlike junior hires who gradually absorb forms, styles, patterns, and warning signs through exposure, agents are fast but lack codebase context, which moves the human burden toward design and architecture and makes code review the first time engineers see the code. Coding guidelines are therefore presented as a way to inject determinism into a non-deterministic process, ensuring agent output interoperates with production languages, libraries, build and deployment systems, and platform paradigms rather than introducing foreign choices.

## Main Original Ideas

1. **Ground agent output in the existing stack:** agent code must reuse the same languages and libraries, hook into existing build and deployment systems, and fit platform engineering paradigms, so that for example an Express front end is not extended with React code except in a purely greenfield effort.

2. **Take nothing for granted on methodology:** teams must explicitly document universal best practices, team culture, and intentional deviations such as applying DRY or keeping configuration separate from code, because agents cannot be assumed to share what seasoned engineers treat as common knowledge.

3. **Specify the small decisions that slow review:** guidelines must settle naming conventions and duplicate-name handling, tabs versus spaces, layout and indentation, how code should fail well with exceptions and logging, and comment placement and detail, since these seemingly arbitrary choices affect comprehension and review speed.

4. **Write clear, consistent, and boring documentation:** rules should be dead obvious, tested by bad-faith misinterpretation, written in a simple repeated style that favors predictable patterns, free of idioms requiring interpretation, covering edge cases with objective reasons for each rule.

5. **Show patterns with examples and a gold standard:** teams should provide explicit correct and incorrect implementations for each guideline, kept consistent and multiplied where helpful, alongside an overall gold-standard file that demonstrates all guidelines together as an end-to-end example to be tested for effectiveness.

6. **Treat errors as feedback for a living standards file:** first versions will not produce perfect code, so mistakes, CI/CD signals, and human dialogue should be used to reveal tacit conventions and iteratively update the checked-in agents.md file, developed openly with the engineering team while keeping linters, formatters, and static analysis for deterministic enforcement.

## Key Findings

The article finds that guidelines for agents need to be more explicit, demonstrative of patterns, and obvious, but not fundamentally different, since good documentation serves all coding entities and agent-oriented qualities matter even more because agents are more unpredictable. It emphasizes that predictability beats cleverness: simple repeated phrasing, non-idiomatic language accessible to a wide range of English skills, full edge-case coverage, and objective rationales such as choosing tabs for consistent indentation in a Python shop leave fewer decisions for the model to make. On examples, it reports the author's own conversion from resisting examples to valuing sample code and templates as the fastest way to learn a tool, noting that AI systems similarly benefit from copyable templates and that the open question is whether the gold-standard file alone suffices or works best in concert with individual examples. On process, it finds that successful teams maintain a flywheel in which they invest heavily in defining rules, update the file after each mistake, and keep the standards file as an open dialogue, supported by the observation that large companies already possess well-articulated style guides and deployment processes that provide ripe context for models.

## Suggestions & Future Directions

The article suggests explicitly placing all rules in an agents.md file checked into a standard repository or packaged as a Claude skill, and documenting the standard coding setup with the same care given to the deployment pipeline. It recommends retaining linters, formatters, and static analysis in the build pipeline to catch basic agent errors that guidelines alone will not prevent. It further suggests keeping the standards file open for team editing, commenting, and updating in a shared documentation repository, using each failure as an opportunity to surface secret or tacit requirements and improve the guidelines. It raises open directions for teams to test themselves, including whether best practices created for artisanal hand-written code should change when humans engage mainly during review, whether duplicated functionality might aid review visibility, and whether a gold-standard file alone or combined with per-rule examples yields better agent results.

## Authors & Institutions

The wiki chunk attributes the substantive guidance to the Stack Overflow blog article and the practitioners quoted within it, including Vish Abrams, chief architect at Heroku, on prompting for principles like DRY and separation of configuration from code; Greg Foster, CTO of Graphite, on engineers implicitly absorbing codebase context; Quinn Slack, CEO and co-founder of Sourcegraph, on the flywheel of defining rules and updating agents.md after mistakes; and Logan Kilpatrick, Senior Product Manager at DeepMind/Google, on large-company style guides and processes as ripe model context.
