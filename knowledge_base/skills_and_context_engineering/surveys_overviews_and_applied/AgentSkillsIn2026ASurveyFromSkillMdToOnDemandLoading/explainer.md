> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Agent Skills in 2026: A Survey from SKILL.md to On-Demand Loading, — In Plain Language

## What is this about?

This survey looks at what an AI "skill" has become by autumn 2026.
The short answer: the word now means three different things.

First, a document skill — a folder with a file called SKILL.md,
plus optional scripts, reference notes, and assets.
It is read only when the task calls for it.

Second, a code skill — a small Python procedure that runs
a whole sequence of actions by itself, without asking the model each step.
The survey's example is a set of 78 skills for playing NetHack.

Third, a parameter skill — ability baked directly into the model's weights,
for example one small adapter per task that can later be combined.

The survey mostly follows document skills through seven stages:
write it, install it, pick it, run it, improve it,
decide whether to keep the improvement, and manage it as a product.

## Why does it matter?

Skills are now how agents get new abilities, and every stage of that life story can break.
A skill folder can carry hidden dangers.
One scan of about 31,000 real skills found roughly one in four
with a vulnerability and one in twenty with likely malicious intent.
Skills can run commands, read files, and fetch remote content,
so installing one is like installing software.

Even a safe skill can be useless or harmful.
Agents left to judge for themselves turn skills on over 91% of the time,
yet many skills add nothing, lower success, or just burn tokens.
"Looks relevant" is not the same as "actually helps."

Even a good skill can drift during use.
If the model re-reads instructions and guesses the next step dozens of times, small mistakes pile up into failure.
Teams now let software rewrite skills, train them into models, and evolve them alongside the model itself.
Without rules, those automatic edits pile into bloat
and break things that used to work.

Google's move in late September 2026 shows the direction:
Gemini's custom assistants, called Gems, migrate automatically
to reusable skills from November 17, picked with a "/" menu.
A skill is becoming a versioned product, like a software package.

## How does it work?

Write: the format is deliberately thin.
Only a short name matching the folder and a description of what the skill does and when to use it are required.
At startup the agent loads only those descriptions, about 100 tokens each.
The full file, ideally under 5,000 tokens, loads on activation,
and extra helper files load only as needed.

Install: treat it as a supply-chain gate.
Scan for dozens of attack patterns, check format and license,
check for duplicates under another name,
run the same tasks with and without the skill in a sandbox,
attach an owner card, and sign the folder.

Select: load on demand, then ask whether it adds value.
Descriptions-first avoids the crash of stuffing 100 full skills
into context at once, saving over 80% of tokens in one test.
The stronger method compares paired runs — same task,
with and without the skill — and predicts the gain for new tasks.
That beats random use in every tested setting.

Execute: stop re-deriving the procedure each step.
One approach compiles the document into a state machine: the model uses the knowledge in each step, but a runtime owns order, branching, and stopping.
That lifted scores by about 16 points and cut tokens sharply.
The same machine rendered as plain text lost most of the gain,
so runtime control is the real win.
Code skills make the same point: let code handle routine control,
but keep a path back to single steps for flexibility.

Learn: skills become things you optimize and train.
Rewrite the text with budgeted edit sizes and keep only improvements that pass held-out tests.
Rebuild the skill set after the model itself changes.
Turn whole workflows into training exercises so ability lands in weights.
Add weight-level skills that can read old ones but not overwrite them.

Accept: gate automatic edits carefully.
Limit growth, test against targeted counterexamples, compare old and new item by item on identical tests, penalize regressions more than wins, and merge only when the win is statistically reliable.
Govern: version, own, and retire skills like software, with migration dates and transition periods.

## Where can this be used?

Any team keeping a library of agent instructions can use this map.
Writing assistants: keep SKILL.md short, move long notes to reference files, write descriptions with task keywords, and validate the format before committing.

Coding agents: put hard ordering rules — validate before submitting,
test before shipping — under runtime or script control
instead of trusting prose every time.

Game and tool-use agents: wrap repeated low-level actions into code skills,
but keep single-step control so removing one family does not collapse everything.

Model training teams: turn good skill workflows into training tasks,
then check whether the trained model still needs the document at all.

Platform teams: run the install gate — scan, deduplicate, measure gain,
attach an owner card, sign releases — and re-check gains after each model upgrade.

Product teams: treat custom assistants as reusable, owned, retireable skills
with versions and migration dates, not one-off prompts.

## Conclusions & takeaways

The word "skill" split into documents, code, and weights, and documents can turn into the other two.
Keep the format thin for discovery, and move strictness elsewhere: scanning at install, measured gain at selection, runtime control at execution, statistics at acceptance.

"Findable" is not "relevant," and "relevant" is not "useful."
Only paired with-versus-without runs show whether a skill earns its tokens.

Separate what to know from in what order to act.
Knowledge stays in text; control flow moves to runtimes or code.
Skills now look like software — versions, regression tests, complexity budgets, signatures, owners, retirements — so run them with the same discipline.

The evidence is early, mostly late-September 2026 preprints
with different benchmarks, so reproduce gains on your own tasks
before quoting the numbers.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| SKILL.md | A short instruction file plus helper folders; the agent loads it only when needed |
| Progressive disclosure | Short descriptions first, full file on activation, helpers only as needed |
| Supply-chain gate | Safety and quality checks before install: scan, deduplicate, measure gain, sign |
| SkillSpector | Automatic scanner that looks for attack patterns and risky content in skills |
| With-versus-without testing | Same task run with and without a skill to prove the skill actually helps |
| HEXIS | Tool that turns a written skill into a step-by-step machine run by software |
| Code skill | A small program that runs many actions without asking the model each time |
| SkillOpt | Method that auto-rewrites skill documents and keeps only edits that test better |
| LoRA / READ | A small weight add-on per ability, plus a way to add new ones safely |
| SAGE | A strict merge rule: accept an auto-edit only if wins clearly beat losses |
