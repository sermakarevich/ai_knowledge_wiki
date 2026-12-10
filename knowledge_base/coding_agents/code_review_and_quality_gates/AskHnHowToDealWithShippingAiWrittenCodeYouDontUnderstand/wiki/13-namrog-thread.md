> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Seams, Risk Processes, and Abstraction: The Namrog Thread
**In one sentence:** This thread argues for judging AI-written code at its seams — public API, measured performance, contracts, tests, and data models — plus a management-style risk-reduction process, while debating whether abandoning line-by-line review is a normal abstraction shift or an unsafe rise in error and CVE rates.
## Key points
- namrog84 judges his Unreal UI framework not by internals but by 2 checks: the public-facing API a human would write against, and measured performance overhead versus Slate (default Unreal).
- sporkland reframes the problem as management: engineers were "a fleshy Claude/codex," the goal was never total understanding but squeezing risk through process, accepting incidents, doing post-mortems, and adding a step that eliminates the error class.
- sporkland lists 5 techniques: have AI write a doc and review it, hold a strong view on architecture and one-way doors, spot-check/taste-test code, expand small mistakes into their problem class, and reason about contracts, test coverage, and failure modes to find misalignment without reviewing every line.
- epaga describes 4 phases — mid-2025 AI for simple stuff only, late-2025 AI for core with every-line review, early-2026 AI with virtually no mistakes so only core reviewed, since mid-2026 with Opus 5.5 or Astra no code review if behavior is as expected ("I'm a software creator") — challenged by "Seems like the model was the thing doing the creating."
- flowerlad, gabriel_dev, and vitorbaptista triage by layer: understand the "skeleton" (architecture) and critical features/data models, let AI write replaceable "flesh" or service-layer logic backed by tests, keep commits/PRs small, avoid irreversible migrations, and prefer end-to-end black-box integration tests ("unit tests are mostly useless").
- The CVE subthread splits between "If it works, its good enough" / "Aren't the CVEs epic today with human written code?" and warnings that LLMs err at a noticeably higher rate, Claude defaults to old library versions shipping criticals, and "If it works, ship it" differs from "If it works, and I understand it because I wrote it, ship it."
- The compiler analogy subthread agrees past shifts (punch cards to editors, assembly to C, C to higher languages, garbage collection, JavaScript/React) traded control for manageability, but dissenters stress compilers are deterministic and explainable from source while natural-language prompts are equivocal and statistical/black-box.
---
## 1. API and performance over internals
**Covers:** namrog84 10 days ago thread start

| Commenter | Claim |
|---|---|
| namrog84 | Building a UI framework for Unreal; dislikes UI work so wants to write less UI |
| namrog84 | Does not look closely at implementation; looks at the API — "if a human was using my framework how is the code they'd have to write and engage look at" |
| namrog84 | Does "plenty of performance against a comparable target in my case slate (default unreal) and keep overhead minimal" |

Verbatim synthesis:

> "So good performance and reasonable public facing api are the 2 main pieces im focused on. Less with the internals."

> "Care about the seams and interaction and the things you can measure or count."

## 2. Management-style risk squeezing
**Covers:** sporkland 2 days ago reply

sporkland's framing:

> "I hate to break it to engineers feeling this for the first time, but this is what management and 'leadership' has been dealing with forever in software. It's just you were a fleshy Claude/codex. And your goal was never to understand everything it was to build something of value that had the risk squeezed out of it through development processes."

Process prescription:

1. "Have it write a doc and review it."
2. "Have a strong point of view on critical parts of the architecture and one way doors. Review those mercilessly."
3. "Spot check and taste test the code."
4. "Be merciless about the small mistakes you see slipping in expand scope on them to find the class of problem it is."
5. "Think about contracts and test coverage and failure modes at a higher level. What is the most effective way to find misalignment without reviewing every line."

Risk stance:

> "Know that through this meta process you will squeeze out risk but that you won't eliminate it and at some point you feel like you squeezed out enough risk to ship."

> "when something does go wrong take that moment to find a way to add another step to your risk reduction process that eliminates that class of errors not just that individual error."

Related notes in chunk: ppnpm maintains a `SPEC_SHEET.md` handbook by asking the agent to teach details after every iteration; benfidge brainstorms a dev plan reusing existing code/libraries then QAs approach and alternatives; lukasm does a "shallow review" for intent and corner-cutting ("of course you want to use 5th carousel element as a profile picture, great UX right?"); alpha21io suggests reviewing at end of week/month or talking to the agent at high level; abhinavsoni built sonah.dev to highlight agent decisions after Claude rewrote core functionality twice.

## 3. Phased surrender of review
**Covers:** epaga 9 days ago + doesnt_know reply; kevinlanducci, matltc, globular-toast, bitbasher positions

| Phase | epaga's rule |
|---|---|
| Phase 1 (mid 2025) | "Have AI write the simple stuff if you want, but hand-write the important core stuff." |
| Phase 2 (late 2025) | "OK, let AI write the important core stuff, too, but review every line of code." |
| Phase 3 (early 2026) | "Wow, AI is making virtually no mistakes, so only review the important core stuff that it writes." |
| Now (since mid 2026) | "If using newer models like Opus 5.5 or Astra, no need to review its code as long as the behavior is as expected. I'm no longer a software developer or coder, I'm a software creator." |

Challenge:

> "I'm a software creator" / "Are you? Seems like the model was the thing doing the creating." — doesnt_know

Adjacent status reports:

- kevinlanducci: 'Folks at Frontier labs are saying "In 3 months you won't have to worry about code quality."', "I know staff engineers who haven't read code in months," "I know others that read code hours ago."
- matltc: "I don't ship code I don't understand. I fully review every line if it's going to prod." versus "My dumb little utils in ~/.local/bin? Those get merged after a quick functional test without my having read a single line of it."
- globular-toast: "I just don't do it. If I'm paid to be responsible for the code, which I am, then I've got to understand it all."
- bitbasher: "Stop shipping code you don't understand."
- roncesvalles: use AI to explain code before committing; "don't let the AI coding era peer-pressure you into being a bad engineer."
- julianlam: top-down velocity incentives plus bottom-up faster-than-review output require a united pace.

## 4. Abstraction history and compiler analogy
**Covers:** colas_n, DanielHB, hahn-kev, netburst, qayxc, curt15, Tadpole9181, mrheosuper, mumin00 replies

| Commenter | Claim |
|---|---|
| colas_n | Handled text editor vs punch cards, C vs assembly, higher-level languages vs C the same way: "You always need to understand a bit of the past technological layer before saying your goodbyes to it," like a "/compact with a harness" summing up abstractions and design patterns |
| DanielHB | Asks if past switches felt bad; going to agent AI "feels horrible, especially with how it is used these days"; past changes were deterministic "at least to the compiler version," unlike AI |
| hahn-kev | Asks if hand-machine-code to compiler transition felt similar |
| netburst | Calls that assumption bold and ahistorical: complaint was compilers made slower/larger code, not more complex code; reading compiler output (assembly/IR) was and is normal; early compilers were non-optimizing and simpler than hand programs |
| qayxc | Assembly complaint was unoptimized/bloated output; parallel holds except high-level code and assembly are "unequivocal in their meaning (as in you can determine what gets executed), whereas natural language is not" |
| curt15 | "The procedure for transforming source code -> machine code is fully explainable by anyone with access to the compiler source code. There are no statistical estimations with black-box parameters involved." |
| Tadpole9181 | Every barrier-lowering step (C in 70s/80s, Python/garbage collection in 90s/00s, "Javascript is slop" into "React is slop") drew counter-culture defense of ego/perceived career value |
| netburst (rebuttal) | Conflates elitism with real technical tradeoffs on flexibility, speed, maintainability, and memory-management taste |
| mrheosuper | "Looklike they are correct because now we have web people making 1GB-RAM Weather app." |
| mumin00 | "I still read most of the code agents right, so I am good. If I won't have time to do it, I will make sure at least I understand how different systems communicate with each other and what each of them do." |

## 5. Skeleton versus flesh and data-first triage
**Covers:** flowerlad, gabriel_dev, vitorbaptista, fennecbutt, rubendev, FailMore, fnoef on verification

| Commenter | Rule |
|---|---|
| flowerlad | "Some code implements architecture, it is the skeleton of the program. Some code implements features, it is the flesh." Understand skeleton plus critical features; for non-critical AI features demand "lots of automated tests" |
| gabriel_dev | Backend-critical part is database (tables) design; service/business logic "can be fixed/managed later relatively low cost"; keep commits and PRs small and readable, otherwise "black box area" |
| vitorbaptista | Focus on data models and review data-modifying code; avoid irreversible migrations; use staging/PR deployments/feature flags, observability, and end-to-end black-box integration tests for main features |
| fennecbutt | "Tests. Input->black box->Output. It's kinda like how fuzzing is so effective." Frontend can carry tests plus perf/draw requirements without caring what is between input and output; important stuff still reviewed |
| rubendev | Lean on static types and hard-to-abuse abstractions to be correct by construction; design internal architecture, use LLMs for boring bits between safe abstractions |
| FailMore | Uses https://smalldocs.org rich documents with mermaid diagrams via "sdoc me the architectural ideas for this feature" |
| fnoef | "most people also don't understand code they read from their colleagues"; future is English-to-machine-code with verification tests rather than reading code |
| chromak / adamddev1 | chromak tests "the hell out of it" for "~100 or so hours" to get bug-free app but worries about scaling; adamddev1 replies the fragile ball of tests breaks on changes and costs tokens for little changes |

Blast-radius versions of the same triage:

- Creamsicle47: "It comes down to the blast radius of a failure" — stateless frontend needs visual inspection; client-server or payment processing needs security audit for intrusion cost.
- jeffrallen: dashboard pulling data from other systems is vibe-coded by own safe design; authentication, durable state, and un-reversible actions get AI sketch plus human ownership, with AI help on tests/refactor.
- crnkofe: throwaway prototypes, one-off test-env scripts, and extra tests can go to agents; features — "absolutely not — especially when it comes to financials."
- jorgeleo: "Force to always use TTD, at least validate the tests."

## 6. CVE and "if it works, ship it" dispute
**Covers:** hackerbrother, fnoef, frumplestlatz, bigstrat2003, akersten, ranger_danger, KaiserPro, wiseowise subthread

| Commenter | Verbatim / claim |
|---|---|
| hackerbrother | "Claude to Prod. Every day." |
| fnoef | "Amen. If it works, its good enough." |
| frumplestlatz | "The CVEs are going to be epic." |
| fnoef | "Aren't the CVEs epic today with human written code? What difference does it make then?" Proposes gate-kept profession with accountability, regulations, formal education if zero CVEs wanted |
| bigstrat2003 | "LLMs cause errors at a noticeably higher rate than human devs do. If you lean on them without actually checking what they wrote, the error rate in your software is going to go up." |
| akersten | Gate-kept profession "will not only not prevent CVEs, it will also make everything a giant pain in the ass" |
| fnoef | Buildings do not fall like software CVEs; only real engineering minimizes it |
| ranger_danger | Opposite is happening: "software engineers are being turned into managers" plus coming firings/pay cuts |
| KaiserPro | "By default Claude chooses old versions of libraries. without something that checks for CVEs you're gonna be shipping criticals like no tomorrow." Patching removes easy attacks |
| frumplestlatz | "'If it works, ship it' is very different from 'If it works, and I understand it because I wrote it, ship it'." Asks whether the LLM understood it, can be trusted, made an unnoticed adverse decision, or lacked missing information; humans must supply context, catch gaps, and steer |
| wiseowise | "More opportunities for me to jump in and save the day. Win-win." |

Other one-line acceptances in chunk: pinscope_dev accepted inevitability; polski-g quotes "This code is really ugly." / "That sucks. Ship it."; trezm uses https://getchronosphere.com to rebuild a PR as a journey; jeanpah jokes "You hit deploy and hope for the best, if it goes bad You just prompt the model again"; animeflv walks to reset when stuck vibe-coding; reverseblade2 links a "Guide-coding" VSCode extension; sznio quit a large corpo for a smaller company not pushing velocity over quality; chopete3 expects cyber-liability insurance to rise for AI-generated apps and asks worst-case penalty; karel-3d considers quitting but money keeps him; Melatonic expects QA departments to return; worstthread offers to replace the LinkedIn poster; alfiedotwtf asks why LGTM a robot PR if you would not LGTM a hefty human PR.
