> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Ground rules
**In one sentence:** Coding agents need explicit, demonstrative shared guidelines because they lack human tacit context, so teams must ground agent output in the existing stack and conventions and inject determinism through clear documentation, examples, and error feedback.
## Key points
- In 2026 engineers write less code by hand and use coding agents that write from designs, so agent output must follow enterprise standards via generator-supported guidelines files.
- Agents differ from junior hires because they are fast but lack codebase context and tacit pattern learning (“smells”/vibes), shifting human burden to design, architecture, and code review as first look at code.
- Agent code must interoperate with production code by using the same languages and libraries and hooking into existing build, deployment, and platform systems — e.g., if the front end uses Express, the agent should not code with React.
- Team methodologies cannot be assumed common knowledge with agents, including universal best practices, team culture, and intentional deviations such as DRY and separation of configuration from code.
- Guideline decisions must cover naming, tabs vs. spaces, layout, exceptions/logging, and comments, because small arbitrary choices have downstream review and comprehension impacts.
- Guidelines must be clear, consistent, non-idiomatic, and explicit with objective reasons and edge cases covered, tested by bad-faith misinterpretation because AI loves predictable patterns.
- Teams must provide correct vs. incorrect examples plus a “gold standard” file, and treat errors and human dialogue as feedback to iteratively update `agents.md` while retaining linters, formatters, and static analysis.
---
## Ground rules
**Covers:** Ground rules for shared coding guidelines serving AI agents and people

As engineering organizations grow, shared work becomes unwieldy: “Everybody has their own quirks and styles, which can lead to a Tower of Babel implemented as a service-oriented architecture,” addressed by ticketing systems, scrum, deployment pipelines, and coding standards/guidelines.

In 2026, “software engineers are writing less and less code by hand. Instead, they use coding agents to write code based on their designs,” and agents contributing to an enterprise codebase “need to follow the standards and guidelines,” which “most of the code generators have implemented ways to add.”

Onboarding difference:

> “You can’t just throw a few documents at them and let them explore. Agents are fast but lack the context of your code.”

Human context comes as “tacit learnings as they see particular forms, styles, and patterns,” with red flags called “smells,” while “Despite popular discourse, coding agents don’t run on vibes, at least not in professional situations.”

Resulting shift: “the cognitive burden of software engineering is shifting to design and architecture as well as code review,” where “Code review will be most engineers’ first look at the code since they didn’t write it themselves,” and “Coding guidelines for agents can inject a bit of determinism into a non-deterministic process.”

Guidelines for agents “need to be a little different—more explicit, demonstrative of patterns, and obvious. But not super different, as good documentation is for all coding entities.”

Practical ground rule: unless building a purely greenfield project, agent code “needs to work with a bunch of code that’s already in production,” using “the same languages and libraries, hook into any build and deployment systems, and fit with the platform engineering systems and paradigms you use.”

| Constraint | Requirement for agent output |
|---|---|
| Languages and libraries | Same as production stack |
| Build and deployment | Hook into existing systems |
| Platform engineering | Fit existing systems and paradigms |
| Example violation | Front end uses Express, agent codes with React — disallowed |

Methodologies: teams have “methodologies and best practices they use to write code for a shared codebase,” spanning “universal best practices,” “team culture,” and “the ways that your team deviates from or ignores best practices,” where “take nothing for granted with agents.”

> “What are the prompts that you need to give it, like DRY?” said Vish Abrams, chief architect at Heroku. “There's classic programming principles that to seasoned engineers are common knowledge. The same thing is true about deployment. You want to build your application where configuration and code are separate. You can tell the LLM to build your application that way, or you can just say, build me a snake game and it'll do whatever it wants to. Maybe it’s not maintainable at all.”

Revisit timing: “Many of the best practices were created when code was artisanal and hand-written. If you’re only engaging with the code during review, maybe some guidelines change. Maybe having multiple copies of functionality is better for code review, so you see the functionality with the PR. Maybe not. But many of the best practices serve to make code readable and maintainable for humans.”

## How to code the code
Coding has “a lot of little decisions that can vary across organizations” that “may seem small and arbitrary, but they can have downstream impacts and slow down reviews for colleagues used to certain conventions” — e.g., “We use the serial comma here on the Stack Overflow blog, but others don’t and are wrong.”

| Decision area | What to specify per chunk |
|---|---|
| Variable and method naming | Avoid `FactoryBuilderBuilderFactory` or mixing camelCase and underscore_style; indicate C++ vs. SQL differences separately; how to identify and resolve duplicate names |
| Tabs vs. spaces | State team opinion; note IDE/language mootness; “make sure your agent knows the score regardless” |
| Layout | Python requires specific indentation/formatting vs. freer curly-brace placement; “research suggests that layout can affect the speed of comprehension” |
| Exceptions and logging | How code should “fail well” and collect production data; requires in-software code, “Might as well have the agent write that” |
| Comments | Before or after a method, indent rules, API documentation generator use, desired detail level — humans could guess, agents need guidance |

Explicit non-completeness note: “This is not a comprehensive list of guidelines for coding agents, and you’ll likely find more annoying quirks your agent uses along the way.”

## Good documentation is good documentation
“Ultimately good documentation is the same whether it’s for people or agents. In fact, many of the qualities below are more important for agents because they are much more unpredictable.”

- Clear and consistent: “It should be dead obvious how to follow any guidelines that you write. Test your guidelines by approaching them in the most bad faith manner as possible; if you can find a way to misinterpret it, rewrite it. Write in a simple, repeated style throughout the document—you don’t have to be perfect, just predictable. AI loves patterns.”
- Don’t confuse the AI: assume “a wide range of English skills” including non-native speakers, so “not using idiomatic language or other constructs that require interpretation. Be simple, explicit, and boring. The same goes for code examples. Cover all edge cases so there are no decisions for the AI to make.”
- Make decisions obvious by making tacit knowledge explicit:

> “We take for granted as engineers that when you're writing code and you spend a whole evening and you're writing a bunch of new functions, you're also implicitly absorbing the context of the code base,” said Greg Foster, CTO of Graphite.

Provide “objective reasons for each guideline,” e.g., “We use tabs because we’re primarily a Python shop and this makes indentation more consistent.”

## Examples show patterns
Author lesson: “I resisted examples in documentation at first. But once I had to use documentation to solve a problem, boy did I get it. Screenshots, sample code, API playgrounds, all these showed me how to use tools better than a numbered list of steps alone,” plus the CTRL+C+V keyboard joke: “that sample code gives you a template you can use to customize your own code. And AIs love a good template.”

Rules:

- “Provide explicit examples of both correct and incorrect implementations of the code guidelines. AIs can use these as patterns to determine what the correct code looks like in most given situations. Multiple examples for each won’t hurt, but again, ensure that your examples are consistent.”
- Provide “an overall example of what code looks like when it follows all guidelines—a ‘gold standard’ file. Individual examples are like unit tests: your gold standard is the end-to-end test. There’s some discussion on whether you only need the gold standard file, or whether it can work in concert with individual examples. We suggest testing to see which gets the best results.”

## Errors are feedback
“Your first version of the coding guidelines isn’t going to deliver perfectly formed agentic code. That’s okay; those failures are feedback that you can use to make your guidelines better.”

- Charity Majors reference: “talked about using CI/CD processes to speed up the SDLC feedback loop; agents are no different. While you don’t need to implement a Ralph Wiggum loop, you can and should take mistakes in the code as an opportunity to update your standards files. Those errors might even be helpful to reveal the tacit parts of your coding conventions, those secret requirements that you may not have been explicitly aware of.”
- Flywheel quote:

> “There's a big difference between people that just chicken-type a prompt,” said Quinn Slack, CEO and co-founder of Sourcegraph. “They don't really want the AI to win. Then there's people that put in a ton of time defining their rules, their `agents.md` file, and they write out what it should do. If it makes a mistake, then they'll go and update that and try to get it to be a flywheel.”

- Human loop: “Keep the standards file open as a dialogue with your engineering team. Put it in Stack Internal or another documentation repository and get everyone to edit, comment, and update. This is the code that everyone will be building and reviewing; they should have a say in the guidelines.”

## Onboarding for AI
“Explicitly put all these rules in your `agents.md` and check them into a standard repo or build a Claude skill for them. Document the standard package for a coding setup like you do for the deployment pipeline.”

Retain deterministic enforcers: “Linters, formatters, and static analysis tools still have a place in your build pipeline. They catch the basics that your agents botch.”

> “Big companies have well-articulated style guides and best practices and processes to build code and deploy software,” said Logan Kilpatrick, Senior Product Manager at DeepMind/Google. “All of that is perfect ripe context to give to the model to make it helpful for you. Without a lot of that context, you are just taking a shot in the dark.”

**Covers:** 01-ground-rules / Ground rules for shared coding guidelines serving AI agents and people
