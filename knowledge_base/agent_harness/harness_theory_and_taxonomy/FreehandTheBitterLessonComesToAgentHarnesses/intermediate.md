> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]

# Freehand: The Bitter Lesson Comes to Agent Harnesses — Intermediate

This guide is for a practitioner who already builds or operates coding agents and wants to understand what Freehand
changes, why it works on strong models, and when to copy its choices.

## The problem

Modern general-purpose harnesses — the surrounding code that prompts the model, provides tools, and manages memory —
make a large number of decisions before the model ever sees the task. System prompts prescribe workflows such as
research-then-execute lifecycles, loop checkers, and read-before-edit rules, tool suites replace the raw shell with
dozens of wrappers for reading, patching, searching, and delegating to sub-agents, and memory is handled as an append-only log
with per-output truncation plus automatic summarization once a fixed threshold is reached. Longitudinal
audits cited in the paper show these hidden instruction stacks, especially tool definitions, have grown sharply across
releases, so multi-thousand-token static prefixes and automatic compactors are now the industry norm.

The paper argues this scaffolding has flipped from help to hindrance as models strengthened. For weaker models the
presets act as a useful crutch that keeps short-horizon work on track, but for frontier reasoning models they fix the
action space, pacing, and memory policy in ways the model could manage better itself. Concretely, one-call-per-action
tools force hundreds of GUI calls where one script would do, whole-file readers re-send a 78-page document on every
turn, fixed 30-second timeouts turn one long wait into hundreds of polling steps costing tens of dollars, and long
product-oriented prompts can even cause false refusals of benign tasks. The motivating question is therefore what
happens when strategy, interface, and memory prescriptions are removed at the same time, and whether returning full
control can raise capability while cutting cost nearly in half.

## Main ideas

1. **Freehand one-rule harness.** Freehand keeps only the core observe–reason–act loop, a classic agent loop of seeing
   state, thinking, and acting, and returns everything else to the model under a single rule: give the model a shell,
   its own memory, and a meter, and let it decide everything else. The same minimal setup runs unchanged across every
   model and benchmark with no model-specific or domain-specific tuning, including on OSWorld 2.1, a desktop
   computer-use benchmark, where baselines use desktop GUI servers and Freehand intentionally uses only shell access.

2. **Descriptive prompt with no preset workflows.** Freehand replaces static prefixes of 1.2K–15.1K tokens found in
   Codex (OpenAI's first-party coding harness), Gemini CLI (Google's terminal agent), Claude Code (Anthropic's coding
   harness), DeepSeek Harness, OpenCode (open-source agent scaffold), and Pi with a roughly 200-word descriptive
   prompt that explains only loop operation, the bash interface, the editable-context capability, and the status-
   footer metrics. It states explicitly that nothing else is decided for the model, with no coding conventions, tool-
   use preferences, runtime reminders, loop checkers, or budget warnings, whereas the baselines all encode such
   guidance plus recurring mid-run injections.

3. **Single bash primitive with model-set pacing.** Freehand exposes exactly one function tool, bash(command,
   timeout_s?), executed in the task working directory with combined stdout and stderr plus exit code, replacing 4–34
   specialized tools. Replying without a tool call ends the task cleanly for the verifier, and the model writes custom
   scripts, invokes utilities, and batches many actions per call on the fly instead of spending one tool call per
   read, action, capture, or poll. The timeout is set by the model per command rather than fixed by the harness, which
   turns out to matter enormously for long compilations, simulations, and data waits.

4. **Direct context self-management with cost feedback.** Active history is exposed as a mutable transcript.json file
   in the provider's native message format inside the session directory, which the framework rewrites after every turn
   and adopts as edited on the following turn with error feedback if malformed. The model can inspect, prune,
   condense, or reorganize turns and bulky outputs, attach images by inserting native image blocks via bash and later
   remove them the same way, and after each turn it receives a one-line footer reporting turn number, active context
   size, cumulative tokens and cost, and elapsed time. This trades occasional partial cache rebuilds for permanently
   lower context volume on all later turns.

5. **Crutch-to-cage scale account and mechanism evidence.** The paper pairs the design with a cross-capability
   comparison on identical Terminal-Bench 4 tasks, a set of 63 terminal-based software tasks, plus controlled same-
   loop ablations and paired trajectory audits. The same first-party harnesses that outscore Freehand by about 5–7
   points on lower-tier models trail it by about 2.5–7.6 points on frontier models, and restoring Codex-style prompts
   and tools inside Freehand lowers accuracy while sharply inflating cost. The authors use this to separate the
   penalty of strategy and interface prescriptions, which drive most of the loss, from the smaller additional saving
   from self-managed memory.

## How it works

A Freehand run starts in an isolated container or virtual machine managed by Harbor 0.22.0, a benchmark execution
runner, or benchmark-native runners, with identical CPU, memory, disk, and wall-clock limits per benchmark. All three
frontier models tested — GPT-6-astra (OpenAI frontier model), Claude Opus 5.5 (Anthropic frontier model), and Gemini 4
Carbon (Google frontier model) — run with high reasoning effort, and the harness itself adds only about 0.35K tokens
of static prefix versus roughly 5K–15K tokens for the baselines. Each turn follows the same loop: the model sees the
latest tool output plus status footer, reasons, then either calls bash or replies with no call to finish and hand
control to the benchmark verifier.

The bash tool is deliberately thin. It runs the given command in the task working directory, returns combined output
and exit code, and uses a 120-second default from config.json when timeout_s is omitted, while the model may set any
duration from 1 to 86,400 seconds. In practice this means short probes use short timeouts, while a campaign-data wait
of up to 24 minutes or a long likelihood fit can occupy a single call instead of hundreds of sleep-and-poll steps.
Because there are no read, edit, screenshot, or sub-agent wrappers, the model builds what it needs: it converts PDFs
to text once with pdftotext and then greps, writes a Python GUI script with pyautogui (a desktop-automation library)
that batches up to 14 clicks and types per call, or inspects a cropped region instead of a full screen.

Memory works through the file the model can already reach. After turn t, Freehand serializes the active message array
to transcript.json inside the session directory, by default /freehand, and after turn t+1's bash calls it adopts the
edited array if changed. The model therefore edits history with ordinary shell commands: delete stale screenshots,
condense a verbose tool dump, or base64-encode a new cropped image into a native image block for visual inspection.
Unedited prefixes keep normal provider prompt-cache hits, so leaving short trajectories untouched costs nothing, while
editing trades a partial cache rebuild for much lower input tokens on every subsequent turn. The per-turn footer
closes the loop by making cost visible, with a format like turn index, context tokens, total input with cached
portion, output tokens, dollars spent, and minutes elapsed, so the model learns to prune when volume grows.

## Evidence & results

The main evaluation covers 11 frontier model-benchmark settings: Terminal-Bench 4 (63 terminal tasks, 5 rounds),
Terminal-Bench Science (70 science tasks, 3 rounds), Agents' Last Exam (105 research-heavy tasks, 3 rounds,
abbreviated ALE), OSWorld 2.1 (108 desktop tasks, 3 rounds), and AutomationBench (600 browser-automation tasks, 2
rounds), across GPT-6-astra and Claude Opus 5.5 plus one Gemini 4 Carbon setting. Across all 11 settings Freehand
achieves both the highest official score and the lowest per-task cost versus every baseline, while also achieving the
fastest average runtime. The ten-setting Astra-plus-Opus average is 63.2% at $3.23 per task in 31.7 minutes normalized
net runtime, ahead of first-party harnesses at 58.4% and $6.70, Pi at 59.3% and $4.49, DeepSeek Harness at 57.4% and
$12.76, and OpenCode at 56.8% and $5.16.

Against co-designed first-party harnesses alone the mean gain is 5.1 points at 49% lower cost, including up to 7.9
points on OSWorld 2.1 Astra and 7.6 points on Terminal-Bench 4 Carbon, and on OSWorld 2.1 Freehand beats GUI-equipped
stacks on both models at roughly one-quarter the cost and half the runtime despite using shell alone. It also strictly
dominates OpenCode, Pi, DeepSeek Harness, and the bash-only mini-swe-agent (a minimal coding agent that still fixes
its workflow and timeout) in every setting, for example by 6.0 and 4.8 points over Pi on Terminal-Bench 4 at 20–35%
lower cost and by 5.8 points on average over DeepSeek Harness at 75% lower mean cost. A controlled same-machine five-
way lockstep rerun over 44 shared tasks independently confirms it is fastest overall at 6.25 minutes mean time, with
the others taking 17–62% longer, and aggregate gains and cost reductions are significant at p < 0.001 with wins in all
settings and leave-one-benchmark-out robustness.

Ablations run inside the same Freehand loop show that most of the win comes from strategy and execution freedom, while
self-management adds a further cost reduction on long horizons. Removing model-side management and restoring 90%
threshold auto-compaction leaves accuracy statistically unchanged but raises cost by 19% on Agents' Last Exam and 7%
on Terminal-Bench 4 with 41–56% more cumulative input tokens, while on short AutomationBench work the models leave
history untouched on 99.8% of tasks yet still gain 4.7–6.5 points at 30–37% lower cost through leaner turns. Restoring
Codex's prompt and toolset instead lowers accuracy by 3.8 points on Agents' Last Exam and 2.5 points on Terminal-Bench
4 at 68% and 53% higher cost with roughly doubled input tokens, and mini-swe-agent trails Freehand by 3.5 points at
35% higher cost despite also exposing only bash, which the paper attributes to its six-step checklist and fixed
30-second timeout.

Trajectory studies make the mechanisms concrete. A model-written script batches 316 GUI actions into 139 calls and
prunes screenshots where Codex spends 430 single-action calls, 76 minutes, 50.7M tokens, and $57.45 before failing;
grepping converted text avoids re-sending a 78-page PDF every turn where OpenCode's reader inflates a run to 9.09M
tokens and $13.09 for the same final score; workload-matched waits of up to 24 minutes in one call avoid 334 polling
steps where fixed timeouts inflate a single run to tens of dollars; and a roughly 200-word prompt passes a benign
docking task in 5 calls where a 3,000-word first-party prompt refuses in every run. The reversal by capability is
systematic rather than an artifact of weak baselines: the identical DeepSeek Harness that helps its smaller model by
5.1 points trails Freehand by 6.0 and 4.4 points on frontier models, and direct difference-in-differences testing
gives a pooled net reversal of 11.0 points that is highly significant.

## How to apply it

If you run agents on a frontier reasoning model, make minimalism the default and add prescriptions only with measured
justification. Start with a short descriptive prompt that explains how the loop ends, what the one shell tool does,
and that history is editable, and resist encoding search conventions, patch-tool preferences, verification checklists,
and recurring reminders unless an ablation shows they help on your workload. Prefer one general shell tool over a
growing wrapper suite, and let the model compose grep, sed, Python scripts, and browser or GUI helpers on demand,
because every dedicated tool adds permanent prefix tokens and anchors the model toward single-step use even when
batching would be cheaper.

Give the model control of time and memory together with visibility into cost. Allow per-command timeouts spanning
seconds to many hours so long simulations, builds, and data waits occupy one call rather than a polling loop, and
expose history as an editable transcript plus a compact footer with turn count, context size, cumulative tokens,
dollars, and elapsed minutes. Expect the model to leave short tasks untouched and to prune aggressively on long
multimodal or document-heavy tasks, for example by converting documents to text once, querying slices, and attaching
then deleting cropped screenshots. Finally, evaluate by capability tier rather than copying a vendor default: keep
richer guidance for smaller or non-thinking models where it still helps, but re-test with it removed whenever you
upgrade the model, since the paper finds the same harness can switch from +5 points to −6 points as the model
strengthens.

## Limitations & open questions

The headline results are strongest for frontier reasoning models run with high effort on agentic benchmarks with
isolated containers and list-price accounting, so transfer to smaller models, non-reasoning open-weight models,
interactive production use, or latency-sensitive settings needs separate testing. The paper itself shows that on
lower-tier models such as GPT-6 Sol (a smaller OpenAI model), Claude Sonnet 5.5 (a smaller Anthropic model), and
DeepSeek V4.1 Flash (a smaller DeepSeek model), first-party harnesses still win by 5–7 points, which means minimalism
is not a universal prescription. Cost and runtime also depend on provider pricing, prompt-cache behavior, API backoff
handling, and hardware normalization, and Gemini CLI cost records with incomplete logs are treated as lower bounds, so
absolute dollar numbers will shift even if the ranking proves robust.

Several design questions remain open. The evaluation pins harness versions such as Codex
0.156.1–0.162.1 and Claude Code 2.1.x alongside fixed task counts and round counts, but harness behavior drifts
   quickly and future guardrails, refusal tuning, or verification middleware may change the trade-off. The paper does
   not fully separate how much of the refusal and user-dependence effect comes from prompt length versus specific
   product instructions, nor does it prescribe when a model should prune versus preserve history beyond the observed
   pattern of touching almost nothing on short tasks and editing most OSWorld and science tasks repeatedly. The most
   useful follow-up for practitioners is therefore to replicate the two ablations on their own stack — remove self-
   management, then restore prompt and tools — and to track score, tokens, dollars, and net runtime per task rather
   than assuming that a heavier harness means a safer or stronger agent.
