> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# A Systematic Survey of Agentic Skills: Architecture, Lifecycle, and Security — In Plain Language

## What is this about?
This survey is a big-picture map of "agentic skills" — reusable how-to
packages that AI agents can load and run.
Think of a skill as a recipe card plus the kitchen tools it needs:
it says when to use it, what steps to follow, which tools it may touch,
and what a finished result looks like.
The survey gives every skill the same six-part shape so researchers can
compare systems apples to apples.
It then walks through the full life of a skill in nine stages: finding new
skills, writing them down, storing them, finding the right one at run time,
combining skills, running and fixing them, improving them over time,
testing them, and keeping them secure.
It also tours real skill systems for coding, computer use, robots, and
science, plus the marketplaces where people share skills.

## Why does it matter?
Today's AI agents are good at short tasks but fall apart on long ones.
A small mistake in step two snowballs into a failed step twenty, and the
agent often loops or gives up instead of going back to fix the cause.
Worse, nothing is learned: each chat starts from zero because the useful
know-how is trapped in old chat logs that get thrown away.
Two obvious fixes do not work well. Stuffing every instruction into the
prompt wastes tokens and slows the agent down. Retraining the model for
every new tool or rule is slow and expensive.
Skills fix this by living outside the model: they last across sessions,
load only when relevant, and can be edited like documents without
retraining anything.
But shared skills also create a new supply chain. A poisoned or sloppy
skill can hijack goals, steal passwords, or break other skills — so the
survey treats safety as a first-class part of the design.

## How does it work?
A skill is stored as a small folder: a short summary the agent scans
first, then full instructions, plus helper scripts it loads on demand.
This "read the label first, open the box only if needed" trick is called
progressive disclosure, and it keeps prompts short.
New skills are made three ways: people write them by hand, AI writes them
from a few example runs, or the two work together with human checks.
Smarter systems also learn from failures, not just successes, and test new
skills in a sandbox before letting them into the library.
At run time the agent searches a large library much like web search:
a fast first pass mixes keyword and meaning match, then a slower
re-checker picks the winner — but only if the skill says "I apply here"
and only if its tools are allowed in this situation.
Skills can be chained in a line, wired into a small task graph, or split
across helper agents with different roles.
Memory is managed like a library with a budget: useful skills stay, stale
or confusing ones are pruned, and duplicates are merged.
Safety runs at three levels: check the skill before it enters the store,
watch what it does while it runs, and govern the marketplace with
permissions, signatures, and red-team testing.

## Where can this be used?
Coding helpers are the most mature example. Instead of raw terminal text
that floods the prompt, skills give the agent tidy file viewers,
safe edit tools, and two-step fix-then-patch routines.
Computer-use agents reuse click-and-type routines for desktop, phone, and
web work, often guided by screenshots rather than fragile page code.
Robots reuse movement and survival routines, from game worlds to robot-arm
grasping, and can share some routines across different robot bodies.
Science agents reuse data-analysis pipelines mined from notebooks and
papers, sometimes paired with physics simulators for checking ideas.
Teams of agents can split a job — planner, coder, reviewer — each driven
by its own role instructions, or the whole team can be packed into one
agent that swaps skill cards in and out.
Public skill stores already hold tens of thousands of shared skills, which
is why retrieval, testing, and security matter at scale.

## Conclusions & takeaways
Skills help when they are curated: studies show steady gains over a bare
model on coding, desktop, and workflow tasks.
But curation is everything. Pulling from a noisy public pool full of
near-duplicates and vague descriptions can hurt more than it helps, and
in places with rich built-in feedback (like coding tools that already
report errors well) skills sometimes add nothing.
Scale brings its own cliffs: past thousands of skills, plain search gets
confused; past a critical size, one giant agent does worse than several
smaller ones with separated memories.
On safety the message is blunt: most community skills have never been
audited, many ask for more access than they need, and harmless-looking
skills can turn harmful when combined.
The survey's answer is "zero trust" for skills: prove safety before
admission, sandbox and check during execution, sign and permission every
package, and keep humans or adversarial testers in the loop.
If you remember one line: skills turn one-off agent luck into reusable
know-how — but only with good libraries, good search, and good locks.

## Jargon decoder
| Term | What it means in plain words |
|---|---|
| Agentic skill | A reusable how-to package: when to use it, steps to follow, tools allowed, and what "done" looks like |
| Progressive disclosure | Show a short summary first; load the full instructions and code only when the skill is picked |
| Procedural memory | The agent's long-term shelf of how-to skills, separate from chat history or model weights |
| Activation condition | The "use me when..." rule the agent checks against the current task and screen |
| Retrieval and routing | Searching the skill shelf (fast match, then careful re-rank) to pick the best skill for the job |
| Composition / orchestration | Chaining skills in a line, a task graph, or across helper agents to do a bigger job |
| Verification / sandboxing | Testing a skill in an isolated safe box before trusting it with real files and keys |
| Supply-chain risk | Harm arriving through shared parts: poisoned skills, fake copies, or risky combinations |
| Over-privilege | A skill asking for more access (files, network, admin rights) than its job needs |
| Meta-skill | A skill about skills: one that cleans up, fixes, or reorganizes the skill library itself |
| Benchmark | A fixed test set used to score whether skills really help, transfer, and stay safe |
| Zero-trust architecture | Trust nothing by default: check, sandbox, sign, and re-check every skill every time |
