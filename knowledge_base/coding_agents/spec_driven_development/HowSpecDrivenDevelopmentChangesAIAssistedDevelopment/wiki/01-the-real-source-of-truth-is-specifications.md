> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# The Real Source of Truth Is No Longer Code – It's the Specifications
**In one sentence:** Spec-driven development moves the source of truth from code to a clearly defined spec, so intent persists in readable form and code is regenerated, tested, and maintained from that spec.
## Key points
- Prompt-driven coding operates at code level, where maintenance happens on implementation and the original intent is no longer available to the coding agent.
- Spec-driven development raises the level of abstraction by treating the spec as the only source of truth, defining necessary detail in natural language and building plus validating the system from it.
- The workflow is maintain-specs-instead-of-code: intent persists in a simpler, more readable form, and code is regenerated from the specs.
- Agentic skills make the workflow workable because developers dislike writing specs from scratch but will read them, so the agent drafts the spec incrementally and the developer reviews and shapes it.
- Integrations are a strong fit because LLMs already know third-party systems well, and agents can research the domain, understand APIs, and check implementations against current documentation.
- Maintenance is the failure point of classic AI-assisted development: integrations break constantly against systems teams do not control, but with SDD the fix is usually a very small spec edit followed by regeneration.
- Around 5% of integrations break each month due to changes in systems outside the team's control, and after 2.5 years of SDD work Codeplain reports engineers are not especially good at writing precise specs while AI agents are, with engineers willing to review specs thoroughly.
- The approach works best where implementation can be validated completely against the spec without a human in the loop — integrations, scraper development, and ETLs — while teams should be careful where full validation is not possible, such as anything with a user interface.
---
## What is the main shift from prompt-driven coding to spec-driven development?
**Covers:** What is the main shift from prompt-driven coding to spec-driven development?

- Prompt-driven coding operates at the level of code: "Every decision an engineer makes gets translated directly into the implementation. All the maintenance happens on the level of code, where the intent behind the original solution is no longer available to the coding agent."
- Spec-driven development raises the level of abstraction: "You treat the spec as the only source of truth: you define the necessary detail in natural language, and the system is built and validated from that."
- Consequence stated in the chunk: "The intent persists in a simpler, more readable form. So you're maintaining specs instead of code, and regenerating the code from them."
- Enabler: "Agentic skills are what make that workable in practice. Developers don't want to write specs from scratch, but they're happy to read them, so the agent drafts the spec incrementally, and the developer reviews and shapes it."

## Why are integrations a good fit, and where does direct LLM-based code generation break down?
**Covers:** Why are integrations a good fit for AI-assisted development, and where does direct LLM-based code generation usually break down?

- Integrations fit because "you're essentially becoming an expert on third-party systems that LLMs already know better than any human."
- Stated agent strengths: "researching the domain, understanding the APIs, checking implementations against the current documentation."
- Breakdown point: "Where classic AI-assisted development falls short is maintenance. Integrations break in production all the time, and once you have a large number of them, you're constantly patching code against systems you don't control."
- SDD maintenance mechanism: "the intent lives in the spec. So, when a third-party system changes and breaks an integration, the fix is usually a very small edit to the spec, and then you regenerate the code from it."

## What makes a good spec, and what do developers often get wrong?
**Covers:** Codeplain treats reusable specifications as the source of truth. What makes a good spec, and what do developers often get wrong when writing one?

- Good-spec criteria: "Good specs are complete, precise, unambiguous, and free of conflicting requirements."
- Structuring requirement: "their functionality is split into smaller chunks of reasonable complexity"; "Free-form specs aren't ideal because the agent has to process everything at once and validating the requirements gets hard. Structuring the spec into units is what makes it both readable and checkable."
- Codeplain mechanism: "we built the ***plain language. It lets engineers express intent precisely and keep full control over the functionality that gets implemented from it."
- Division of labor from 2.5 years of SDD work: "engineers aren't especially good at writing precise specs, but AI agents are. And the other way around: engineers are willing to review a spec thoroughly. That's the reason why we built agentic skills for writing and validating specs."

## How does checking implementations against the specification change testing, review, and trust?
**Covers:** If implementations can be checked against the specification, how does that change testing, code review, and trust in AI-generated code?

- First premise of the SDD lifecycle: "engineers thoroughly review the specs. Once the specs are accurate, much of the work is done."
- Generator role: "Codeplain's code generator then builds the code and, more importantly, validates that it conforms to the specs."
- Validation mechanism: "We do this through black-box tests written entirely from the specifications and executed against the code that was built."
- Remaining human role: "it's up to the engineer to do manual testing and, if they want, to check all the test scenarios our platform created."

## What was the biggest technical lesson from scaling integrations with structured specs?
**Covers:** From your experience scaling integrations, what was the biggest technical lesson about using structured specs instead of direct code generation?

- Value problem: "When you develop integrations, you become an expert in someone else's system without creating any additional value compared to your competitors. And it gets harder as the volume of integrations grows."
- Biggest issue is maintenance: "around 5% of integrations break each month due to changes in systems you can't control."
- Stated lesson: coding agents are "already great at researching and understanding external systems, and we use them to help us write the proper specifications."
- Maintenance payoff: "Once an integration is fully defined in a spec, it's easier and faster to maintain, because the review cycle boils down to changes in the specs and the rest is automated."

## Where does "review the spec, not the code" work today, and where should teams be careful?
**Covers:** Some developers are skeptical of ideas like "review the spec, not the code". Where does this approach work today, and where should teams still be careful?

- Beachhead choice: "We picked integrations as the beachhead for our platform with exactly this question in mind."
- Works-best condition: "The approach works best where the implementation can be validated completely, where you can check the behavior against the spec without a human in the loop."
- Validated verticals named: "Integrations fit that well, and we've seen the same hold in a couple of other verticals: scraper development and ETLs."
- Caution zone: "Where teams should be careful is anywhere full validation isn't possible. Anything with a user interface, for example, can't be checked the same way today."
- Outlook given: "But we see a solution on the horizon. The technology just needs to mature, and it's moving quickly."
