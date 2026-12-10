> PDF source: /private/tmp/medium_src/medium-claude-code-java-setup.md (no local source.pdf; local-file article input)
# Source: https://medium.com/@kumaran.isk/my-claude-code-setup-heres-what-i-learned-d0403b1b1fec
Source: /private/tmp/medium_src/medium-claude-code-java-setup.md
Kind: article
Fetched: 2026-10-30T04:55:06.306303+00:00
Tool: local-file
Topic: research

Source: https://medium.com/@kumaran.isk/my-claude-code-setup-heres-what-i-learned-d0403b1b1fec

# My Claude Code Setup | Here’s What I Learned

28

1

Listen

Share

A developer’s journey from frustration to productivity with AI coding assistants

## From Excitement to Frustration

Claude Code was my first AI coding assistant. An AI that lives in my terminal, understands my entire codebase, and edits files directly? I was genuinely excited — this was going to change everything.

Within days, the excitement was gone.

I asked it to add a simple validation feature to an existing service. Instead of modifying the file, it created a brand new enhanced-validation-service.ts. Great. I asked it to fix a bug, and it caught the exception and returned an empty array — silently swallowing the error like that was a reasonable thing to do. When I asked for a status update on what was implemented, it confidently said Feature X is complete. I checked the code. Half the logic was missing.

But the worst part was the flip-flopping. I pushed back: Are you sure that’s implemented? And immediately: Actually, you’re right, it’s not implemented! It hadn’t verified anything. It was just agreeing with whatever I said last. It was just telling me what I wanted to hear.

The problem wasn’t Claude Code itself. It was the lack of configuration. Without it, there’s a wide gap between what the tool can do and what you actually need it to do.

## What is Claude Code, Really?

If you haven’t used it: Claude Code is Anthropic’s terminal-based AI coding assistant. Unlike other AI coding tools, it’s agentic — it doesn’t just suggest code, it takes multi-step actions. It reads your files, edits them, runs commands, and iterates on problems.

It’s a developer who can type infinitely fast but has zero knowledge about your domain. Out of the box, it doesn’t know your tech stack quirks, your team’s conventions, or your architectural patterns. It just guesses.

And my stack isn’t simple. Java 21 with Spring Boot WebFlux, NestJS with Fastify and Prisma, Python with FastAPI, Angular 21 with standalone components and signals, Flutter with Riverpod — plus AWS, Supabase, PostgreSQL and Firebase. Each has specific patterns. Claude was getting them wrong constantly.

## The Setup That Actually Worked

When I searched the Claude Code documentation, I found it’s not just configuration files — it’s a set of clear building blocks, each with a definite role that aligns with how development actually works. The system is deeply customizable to match your team’s requirements. Eight distinct components:

I added my first CLAUDE.md — just wrote down our tech stack, our conventions, our common commands — and Claude’s behavior changed immediately. It started using WebFlux patterns instead of blocking calls. It used `class-validator` decorators in NestJS. It created standalone components in Angular instead of modules.

It was still making mistakes. But different mistakes — the kind I could correct by adjusting the configuration. And that made all the difference.

## The 8 Component Types — Building Blocks of Claude Code

After weeks of iteration (and plenty of dead ends), I ended up with 76 components across 8 categories — agents for each tech stack, skills for domain patterns, hooks for guardrails, and more. I’ll walk through each one, including the mistakes I made along the way.

## 1. CLAUDE.md — The Project Brain

This is the file Claude reads first, every session. Mine covers:

- Tech stack declaration: Java 21, Spring Boot 3.5.x WebFlux, NestJS 11.x with Fastify

- Universal conventions: Package structure, naming patterns, error handling rules

- Common commands: Common rules, Commands and development standards

- Behavioral rules: Modify existing files first, No silent error handling, Binary status only

I initially dumped everything into CLAUDE.md — every pattern, every edge case, every convention for every stack. It grew to 600+ lines. And Claude started ignoring rules. Not all of them. Just some. Unpredictably.

The fix was simple but painful: keep CLAUDE.md under 300 lines. Move domain-specific content to skills. CLAUDE.md is for universal rules only.

I had to move a lot of work to skills and slash commands. The result was immediate and dramatic.

## 2. Agents — Specialist AI Personas

Agents are isolated experts like human software engineers like Java Engineer, Mobile Engineer, Database Engineer with separate context windows. When I invoke @java-spring-api, Claude switches to a Spring Boot specialist with its own system prompt and tool restrictions. And the key insight is that agents run in a separate context window. They don’t pollute your main context window and conversation.

My most-used agents:

Notice the model choices. I use Sonnet for fast implementation and review work, Opus for deeper security and architectural analysis. This isn’t just about cost — in my experience, Opus has caught subtle security issues that Sonnet missed, while Sonnet is fast enough that I don’t hesitate to invoke it for everyday code review.

## 3. Skills — On-Demand Knowledge

Skills are where I moved all that domain knowledge that was bloating my CLAUDE.md. They load into context when relevant — and unlike slash commands or agents, you don’t always invoke them directly. Claude can decide when to load them based on what you’re working on. When I’m in Spring Boot code, the java-spring-api skill brings in patterns for reactive controllers, R2DBC repositories, and Resilience4j configuration.

I made the same mistake here that I made with CLAUDE.md. I initially dumped everything into SKILL.md — every pattern, every code example, every convention for each stack. SKILL.md is the entry point that loads at startup, so all of that content was sitting in context from the start. My context window was filling up within the first two prompts before I’d done any real work.

After learning from that, I restructured skills to use a two-tier system. SKILL.md contains only metadata — a short description, what the skill covers, and when it should activate. The actual patterns and detailed docs go into a `reference/` folder that Claude loads only when it needs them for the current task. This lazy loading saved a significant amount of context and made the whole system more responsive.

## 4. Slash Commands — Reusable Prompts

Slash commands are the simplest component, but I use them constantly. Unlike skills that Claude can load automatically, commands only run when you explicitly trigger them. That’s the point — they’re for tasks where you want full control over when they execute.

I mainly use them for two types of work: one-time tasks like project scaffolding and design, and quality checks like code review and security audits that I want to run deliberately rather than leaving to Claude’s judgment. For example, `/scaffold-spring-api weather-service` creates a complete Spring Boot project with the right structure, dependencies, and sample endpoints. `/review-code` runs a comprehensive code review. `/audit-security` checks for vulnerabilities.

The `$ARGUMENTS` variable is what makes them flexible — `/scaffold-flutter-app fitness-tracker` passes “fitness-tracker” to the command template.

## 5. Hooks — The Guardrails That Actually Work

Hooks are shell scripts that run at lifecycle events — before a tool executes, after a file edit, when Claude finishes responding. And unlike CLAUDE.md rules, they’re deterministic. Claude can’t ignore them. Can’t forget them. Can’t decide they don’t apply this time. It always runs at pre-defined lifecycle events.

My four hooks:

The bash guard has saved me from real damage. During testing, Claude accidentally ran commands that dropped QA database tables and removed configuration files. Those weren’t hypothetical scenarios — they happened, and without hooks they would have cost hours of recovery.

With the hooks in place, those commands are blocked before they execute. A CLAUDE.md rule can be ignored. A hook physically prevents execution.

## 6. MCP Servers — External Tool Connections

MCP (Model Context Protocol) connects Claude to external services. The game-changer for me was Context7 — a documentation RAG server that fetches current, version-specific docs for any library.

Before Context7, Claude would generate Angular code using ngIf instead of the newer @if control flow syntax. Outdated patterns from training data. Now I append use context7 to prompts, and it fetches live documentation before generating code.

But there’s a hidden cost I discovered later. Each MCP server adds tool schemas to your context window. With all 12 of my servers enabled, I was burning a significant chunk of context before I’d even typed anything.

Now I keep only 3–4 servers enabled at a time and toggle based on what I’m working on.

## 7. Rules — Always-Loaded Guardrails

Rules are markdown files in .claude/rules/ that Claude loads automatically during startup and retained in every session, regardless of what you’re working on. Unlike skills that activate on demand, rules are always present. I use them for cross-cutting concerns:

- Core behaviors: Verification requirements, how to handle uncertainty

- Code standards: Universal formatting and quality expectations

- Leverage patterns: Workflow patterns that apply across all tech stacks

Think of it this way: CLAUDE.md is a high-level summary of your project, while rules define the detailed behavioral constraints you never want Claude to skip. Both load every session, but they serve different purposes.

## 8. settings.json — Permissions and Behavior

This configures what Claude can and can’t do:

```
{
  "permissions": {
    "allow": ["Bash(npm *)", "Bash(git status *)", "Bash(mvn *)"],
    "ask": ["Bash(rm *)", "Bash(curl *)"],
    "deny": ["Bash(sudo *)", "Read(./.env)"]
  }
}
```

Pre-configuring allow rules means Claude can run common commands like npm test or mvn compile without asking for permission each time. Commands that could cause harm require confirmation before running. Commands that should never run are blocked entirely.

## The Mistake That Tied It All Together

Before I understood how these 8 components relate to each other, I made a costly mistake: I copied the same coding patterns, instructions, and conventions into CLAUDE.md, slash commands, agents, and skills.

## Get kumaran srinivasan’s stories in your inbox

Join Medium for free to get updates from this writer.

Remember me for faster sign in

Every file was bloated with redundant content, and any update meant changing the same thing in four places.

It took a few rounds of debugging inconsistent behavior before I understood the intended architecture. Each component has a specific role.

Agents are like human software engineers — a Java engineer, a mobile engineer, a database engineer. They should only define their persona, core responsibilities, and behavior. The actual coding patterns and domain knowledge belong in skills, which agents reference.

Slash commands work the same way — they reference skills for the domain knowledge they need. This means skills become the single source of truth for coding patterns, and code generation stays consistent no matter which agent or command triggers it.

Once I restructured everything this way, updates became simple: change the skill, and every agent and command that references it picks up the change automatically. No more redundancy. No more drift between components.

## How These Components Work Together in Practice

Once I had the Claude Code setup right, a clear workflow emerged. All eight components collaborate at every phase — not in isolation, but reinforcing each other.

## Phase 1: Design & Architecture

Start with slash commands to establish boundaries, then iterate with agents and skills.

Slash commands set the foundation: produces DDD artifacts, Architectural diagrams, API contracts, and ADRs. Generates Database design, ERDs. These commands give you a concrete artifact to iterate on rather than vague conversation.

Agents refine the design: Challenges assumptions, identifies missing NFRs, normalizes schemas, choice of database, tech stack and proposes deployment topology. You go back and forth until the design is solid.

Skills activate silently by Claude based on context and task type and feeds the right templates and patterns into every response without you asking.

MCP servers ground designs in reality — `context7` checks current tech stack and framework capabilities so your architecture doesn’t depend on deprecated APIs.

Rules (always loaded) enforce behaviors across all phases: no silent failures, surface assumptions before coding, verify before claiming “done.”

I’ve always done upfront design, but the iteration cycle used to take days of back-and-forth. Now I can do it in minutes — agents challenge assumptions, skills inject proven patterns, and MCP servers verify against live docs before I commit to anything.

This is one example mix — swap components to match your team’s stack and workflow.

## Phase 2: Scaffold & Bootstrap

Slash commands generate the project skeleton to your team’s standards. Slash commands like `/scaffold-spring-api`, `/scaffold-angular-app`, and `/scaffold-flutter-app` each invoke stack-specific agents that generate projects following org standards. The coding-standard skills enforce conventions automatically, and MCP servers like Context7 verify patterns against current documentation.

One rule I enforce: run the build immediately (mvn verify, ng build, flutter build). Never trust scaffold output blindly.

## Phase 3: Feature Development

This is where I spend most of my time, and where the component collaboration matters most.

Agents bring stack expertise: @java-spring-api for backend endpoints, @angular-spa for UI components, @flutter-mobile for mobile screens. Each runs in isolated context, so they don’t pollute my main conversation. I often run backend and frontend agents in parallel.

Skills auto-activate based on what I’m touching. Edit a .dart file and flutter-mobile + riverpod-patterns kick in. Touch a Spring controller and java-spring-api + java-coding-standard apply. I don’t invoke them — they just work.

MCP servers connect to live resources as needed: Context7 for current docs, GitHub for PR workflows, database servers for schema queries.

Hooks run on every edit and command — auto-formatting code, blocking destructive operations, scanning for leaked secrets.

## Phase 4: Review and Enforce Quality

Slash commands trigger multi-agent reviews, hooks catch what slips through. Example the slash command /review-code auto-detects the stack and delegates to the right reviewer agent (@spring-reactive-reviewer, @nestjs-reviewer, @agentic-ai-reviewer). /audit-security runs @security-reviewer across the scope. These review agents enforce quality using the same coding-standard skills that guided implementation — so the review criteria matches the development criteria.

## Phase 5: Evolve the Setup Itself

This isn’t a one-time configuration. Over time, I add new skills when recurring patterns emerge that Claude keeps getting wrong. I add new hooks when bugs recur that rules alone can’t prevent. I add new agents when the stack grows. And I remove components I don’t use — fewer MCP servers and skills means more context budget for actual work.

## The Moment It All Clicked

I was building an experimental side project with bot integration. The task spanned three stacks: a NestJS backend endpoint, an Angular dashboard, MCP server, and LangChain AI agents — all needing to work together.

Without my configuration, I knew what would happen (because it had happened, many times before):

- Claude creates alpaca-data-provider-v2.ts instead of modifying the existing trading service

- It uses Express middleware patterns instead of Fastify

- The Angular component uses NgModules instead of latest standalone feature

- The NestJS swallows network errors with catch (e) { return []; }

- When I ask “is it done?”, Claude says “yes” when half the error handling is missing

With my configuration:

- The `@nestjs-api` agent used the correct Fastify + Prisma patterns

- The `@angular-spa` agent created a standalone component with signals

- The `@agentic-ai-dev` agent followed latest features of Langchain & langGraph

- The `post-edit-format.sh` hook auto-formatted everything

- The `@code-reviewer` agent caught three missing edge cases I’d have missed in manual review

Time saved in debugging and refactoring. Bugs prevented. The code was better and faster than what I would have written manually. I can now trust what’s generated because the agents enforce consistency and best practices.

## Next

So that’s the Claud Code setup and Configurations. 76 components across 8 categories, and they genuinely transformed how I use Claude Code today.

But here’s the thing — the components are only half the battle. Claude still has biases baked in from training. It wants to create new files instead of modifying existing ones. It wants to return something even when it should fail. It wants to seem helpful even when the work isn’t done.

In Part 2, I’ll share the practices that actually mitigate these biases:

- The prompts that stop Claude from flip-flopping

- Context window management (because 200K tokens disappears faster than you’d think)

- Team collaboration patterns

The start-of-task prompt I now paste before any non-trivial work

The biggest lesson from all of this? CLAUDE.md guides behavior but doesn’t enforce it. Claude can still ignore what’s written in CLAUDE.md To handle that, I developed a set of prompts that I use during the session based on what Claude is doing wrong. These prompts are the focus of Part 2.

## Try It Yourself

The complete setup is here: github.com/kumaran-is/claude-code-onboarding

Clone it, strip out the stacks you don’t use, and customize for your team. The goal is to learn the patterns, dos and don’ts, and build your own.

Part 2 covers the prompting practices that override Claude’s biases, context window and hot to make the development workflow reliable and consistent.
