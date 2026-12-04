---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Building shared coding guidelines for AI (and people too) - Stack Overflow

### Q1. Why do coding agents need explicit shared guidelines, and how does their onboarding differ from a junior hire?

> [!tip]- Answer
> > In 2026 engineers design while coding agents write the code, so agent output must conform to enterprise standards via generator-supported guidelines files. Agents are fast but lack codebase context and the tacit pattern learning humans absorb as "smells," so unlike junior hires they cannot just explore documents on their own. This shifts the human burden to design, architecture, and code review, which becomes most engineers' first look at code they did not write. See [[wiki/01-ground-rules|Ground rules]].

### Q2. What is the interoperability ground rule for agent-generated code?

> [!tip]- Answer
> > Unless the project is purely greenfield, agent code must work with code already in production by reusing the same languages and libraries. It must also hook into the existing build, deployment, and platform engineering systems rather than freelancing a new stack. A front end on Express with agent code written in React is the canonical violation. See [[wiki/01-ground-rules|Ground rules]].

### Q3. Why must teams state methodologies explicitly instead of assuming agents know them?

> [!tip]- Answer
> > Teams rely on universal best practices, team culture, and intentional deviations from best practices, but none of this is common knowledge to an agent. The rule is to take nothing for granted: principles obvious to seasoned engineers, like DRY or separating configuration from code, must be spelled out as prompts. Otherwise an underspecified request like "build me a snake game" yields whatever the model wants, possibly unmaintainable. See [[wiki/01-ground-rules|Ground rules]].

### Q4. Which small coding decisions must guidelines pin down, and why do they matter?

> [!tip]- Answer
> > Guidelines must cover variable and method naming, tabs vs. spaces, layout and indentation, exceptions and logging, and comment placement, detail, and API-generator use. These choices look small and arbitrary but have downstream review and comprehension costs for colleagues used to certain conventions. Telling the agent the score up front avoids slowing reviews over style mismatches. See [[wiki/01-ground-rules|Ground rules]].

### Q5. What makes guideline documentation clear, consistent, and agent-proof?

> [!tip]- Answer
> > Documentation should be dead obvious, written in a simple repeated predictable style, since AI loves patterns. It must avoid idiomatic language, give objective reasons for each rule with edge cases covered, and leave no decisions for the AI to make. The test is bad-faith misinterpretation: if a rule can be misread, rewrite it. See [[wiki/01-ground-rules|Ground rules]].

### Q6. What examples should guidelines provide, and what roles do correct/incorrect examples versus the gold standard play?

> [!tip]- Answer
> > Guidelines should provide explicit examples of both correct and incorrect implementations, with multiple consistent examples per rule, since AIs use them as templates for what correct code looks like. They should also provide one overall gold-standard file showing code that follows all guidelines at once. Individual examples act like unit tests while the gold standard is the end-to-end test, and teams should test which combination works best. See [[wiki/01-ground-rules|Ground rules]].

### Q7. (Evaluation) A team treats its first agents.md as finished and wants to drop linters since the guidelines plus a gold-standard file exist — what should you recommend?

> [!tip]- Answer
> > Recommend keeping the guidelines as a living dialogue: check agents.md into a standard repo, keep it open for team edits and comments, and update it from every agent mistake since errors reveal tacit conventions. Retain linters, formatters, and static analysis in the pipeline because they deterministically catch basics agents botch while the guidelines file iterates toward a flywheel. See [[wiki/01-ground-rules|Ground rules]].
