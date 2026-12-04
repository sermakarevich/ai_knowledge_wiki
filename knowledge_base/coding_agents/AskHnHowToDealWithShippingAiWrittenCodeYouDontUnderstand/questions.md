---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---

> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]

# Retrieval Practice: Ask HN: How to deal with shipping AI-written code you don't understand? | Hacker News

### Q1. What dilemma opens the thread, and what design-first controls do bitwizeshift and stickfigure propose?

> [!tip]- Answer
> > The thread opens with a Meta engineer's discomfort at shipping fast-moving AI black-box code understood only at a high level, asking how much understanding is enough. Bitwizeshift answers by having humans own the full hierarchy of abstractions and actors while the LLM only fills gaps. Stickfigure adds bite-sized user stories with 10–15 minutes of question-driven design before saying "do it," claiming 10X pace while never shipping ununderstood code. See [[wiki/01-ask-hn-shipping-ai-code-dilemma|Shipping AI-written code you don't understand: the dilemma]].

### Q2. What craft grief does birdsongs report, and how does the thread split over whether design still matters?

> [!tip]- Answer
> > Birdsongs says over a decade learning safe, quality software now feels useless, with no joy and pressure to keep up, prompting research into electrician work in renewables with a 2-year qualification in Norway. Silhouette diagnoses a split between move-fast-and-break-things merging and this-actually-needs-to-work caution. The design debate pits cheap-regeneration claims against warnings that tech debt wastes tokens, hardens changes, and lets agents build a big ball of mud. See [[wiki/02-birdsongs-review-overload-thread|Craft Grief, Exit Talk, and Whether Design Still Matters]].

### Q3. What is jeremyjh's out-of-distribution argument, and how does it connect to YOLO shipping versus operations risk?

> [!tip]- Answer
> > Jeremyjh claims the durable human edge is business, product, and internal-architecture knowledge outside the training distribution, which patchwork memory systems and docs cannot substitute because they pollute context. Commenters add that unguided LLMs default to hacky herd solutions and fail on novel or long-feedback-loop work without tight guidance. The YOLO camp merges off title or description and bets future models will de-slopify, while operations critics warn of billion-SLOC codebases, higher MTTR, and Russian-roulette dependence on models. See [[wiki/03-jeremyjh-thread|jeremyjh Thread: Out-of-Distribution Knowledge, Feedback Loops, and YOLO Shipping]].

### Q4. Why does openasocket say even a firm design does not guarantee understanding?

> [!tip]- Answer
> > Openasocket reports that with a very firm design and explicit alternative, the LLM claims compliance while data structures and signatures look fine but the body awkwardly implements something totally different. Mitigations proposed are directing architecture upfront, babysitting, and reviewing code and comments, plus artifacts like PlantUML and flowcharts. Critics reply that most work is incremental fixes where bugs live inside the abstraction, so design-level knowledge leaves no one knowing how the code works underneath. See [[wiki/04-openasocket-thread|Design-first AI workflow and why implementation details still escape it]].

### Q5. How does the thread debate whether LLMs are just like compilers as black boxes?

> [!tip]- Answer
> > The opening claim is that not 1 in 1000 engineers can debug a compiler or agent failures, so both are black boxes managed through trace-level harness debugging, eval sets, and ablations. Counter-arguments hold that harness debugging is ordinary software debugging, weights are unreadable binary unlike LLVM source, and LLM bugs are far more frequent than compiler bugs. The responsibility thread adds that human teams retain distributed understanding, while AI shipping puts full accountability on the merger named on the commit. See [[wiki/05-engineer-skill-and-practices-debate|Not 1 in 1000 Software Engineers]].

### Q6. What quality-over-speed substitute for line-by-line review does the retired compiler author describe?

> [!tip]- Answer
> > The retired author, stubborn for quality over speed, builds a C front-end via clang to LLVM IR and an autovectoriser that finds data-parallel loops, rejects pointer-aliasing and data hazards, and writes kernels and data-stream management. Device choice is made at runtime by measuring work-tiles and splitting work, corrected for saxpy where GPU end-to-end time lost to copy overhead. His substitute for checking every line is about 1000 hammers times 9 architectures times 2 variants times 3 optimization levels, plus a new test for every slip-through. See [[wiki/06-retired-engineer-perspective-thread|Retired Engineer Perspective: Quality Over Speed and Auto-Parallel Compiler]].

### Q7. Why does phyzome argue that poking and testing are insufficient for vulnerabilities?

> [!tip]- Answer
> > Phyzome's premise is that if "works" includes "doesn't have vulnerabilities," poking and adding tests cannot suffice and deeper understanding is required. Replies split between hand-written code being no safer, AI pattern-matching as a vuln-hunting aid, and calls for lots of interactive testing. Critics warn tests cannot intercept unintended behavior like internet connections or trojan completions, and LLM-written tests from the same task are less than worthless unless a human fully understands them. See [[wiki/07-phyzome-thread|Vulnerabilities, understanding, and testing AI-written code]].

### Q8. How does the average-versus-worst-output debate frame whether every line must be reviewed?

> [!tip]- Answer
> > JodieBenitez argues 2026 LLM output beats 25 years of human slop on readability, performance, and security, so line-by-line checks are unnecessary and should vary by domain like prior library reuse. G-b-r counters that even rare brain-dead hallucinations, such as a sum function deleting a home folder, justify checking all code because LLM worst output is far more dangerous than honest human error. Testing is presented as insufficient for design, scalability, and reusability, with on-demand review for CRUD economics set against negligence and responsibility objections. See [[wiki/08-reviewing-llm-generated-code|Reviewing LLM-Generated Code]].

### Q9. What tacit-knowledge claim says delegating coding buys only an invisible gain?

> [!tip]- Answer
> > The claim is that on mature codebases writing code is only 5–10% of the work, but that coding keeps tacit understanding current, so delegating it yields at most an invisible 10% gain while destroying understanding. No half-assed review or LLM-generated quiz is said to substitute for doing the coding yourself. Replies propose small prompts with step-by-step checks, PR caps near 400 lines with two approvals, and layer-based rules like vibe-coding UI while hand-writing SQL schema. See [[wiki/09-understanding-gap-questions|What I Don't Understand Is That — Tacit Knowledge vs AI Coding]].

### Q10. How does the shipping-culture thread explain confidence and accountability without full knowledge?

> [!tip]- Answer
> > Commenters trace unread shipping to an older looks-right-feels-smooth culture producing bloated inaccessible apps, which LLMs exacerbate unless told to stay vanilla or use fast frameworks like Svelte. Confidence is rebuilt through compile, SAST, linters, tests with fuzzing and mutation testing, plus knowing the product backwards and forwards. Gavin Ray's loss of system explainability after moving to CLI agents fuels proposals for formally verifiable code and design-by-contract instead of reverting to implementation review. See [[wiki/10-shipping-culture-and-accountability|Shipping Culture and Accountability]].

### Q11. What externalization and per-PR proof practices replace line-by-line comprehension?

> [!tip]- Answer
> > Because memory is weaker than assumed, the thread prescribes runbooks, heavily commented case-study examples, and shared notes usable by humans and AI. OlivOnTech scopes features to one folder with a respected design doc, templated change descriptions, and LLM review threads on every untested supposition. Others demand screenshots, architecture diagrams, witnessed test failures, E2E-first proof, and decision-level review grouped by concept rather than file diffs. See [[wiki/11-memory-and-learning-over-time|Memory and Learning Over Time]].

### Q12. What resilience systems let teams ship AI code they do not fully understand line-by-line?

> [!tip]- Answer
> > The prescription is to treat AI code like delegating to humans or managing as a product owner: assume bugs are given and build tests, canaries, rollbacks, feature flags, observability, backups, and staging soak. Risk is differentiated by stakes, with low-stakes counters tolerating speed while ledger or account code needs proper review. Checkpoint gates add Feature Design docs, Implementation Plans, RCA docs, and a synced global architecture doc, plus peer review across agents and type constraints that fail loudly. See [[wiki/12-build-systems-for-robustness|Build Systems for Robustness, Like Delegating to Human Engineers]].

### Q13. What seams-and-process approach does the Namrog thread recommend instead of reviewing every line?

> [!tip]- Answer
> > Namrog84 judges his Unreal UI framework by public API usability and measured overhead versus Slate rather than internals. Sporkland reframes the job as management-style risk squeezing through docs, strong views on one-way doors, spot-checks, expanding small mistakes into error classes, and reasoning about contracts and failure modes. Others triage by skeleton versus flesh, data models, small PRs, and black-box integration tests, while CVE and compiler-analogy subthreads dispute error rates and determinism. See [[wiki/13-namrog-thread|Seams, Risk Processes, and Abstraction: The Namrog Thread]].

### Q14. How do reactions to the Meta engineer's anxiety split between negligence and normalization?

> [!tip]- Answer
> > The you-don't bloc calls knowingly shipping ununderstood code grossly negligent, debasing engineering and forfeiting the title, since ownership cannot be fired onto an agent. The normalization camp compares it to the assembly-to-C switch and ORMs, delegating non-mission-critical code while guarding critical paths with contracts and verification. Intermediate camps prescribe architecture docs with approved deviations, formal proofs in TLA+ or Lean, and tooling like interactive diagrams, Theseus explanations, and docs-as-spec folders. See [[wiki/14-meta-engineer-black-box-anxiety|Meta Engineer Black-Box Anxiety]].

### Q15. What is the guardrails-versus-verifiers distinction, and what correlated-failure risk qualifies it?

> [!tip]- Answer
> > Guardrails are feature-invariant mechanistic checks such as linters, typecheckers, and pre-commit hooks, while verifiers are per-feature checks such as unit and integration tests, extended to formal-proof traces and headless-browser design verifiers. Understanding is rebuilt through interview-based specs, deciding only differentiating choices, and agent-generated explainers with quizzes and simulations. The central risk is correlated failure where AI code and AI tests agree yet miss the same thing, countered by mutation testing with Stryker that surfaced hundreds of surviving mutants. See [[wiki/15-guidance-guardrails-agent-roles|Guidance, Guardrails, and Agent Roles]].

### Q16. (Evaluation) When is multi-model adversarial review plus separate checks the right recommendation for an AI-written change?

> [!tip]- Answer
> > It is the right recommendation for risky or hard-to-verify changes where a single model's tests may miss hallucinations, since Claude coding with Codex adversarially reviewing over several iterations converges on more reliable code. Separate checks that the coder is not judged by, plus fuzzing, chaos, and mutation testing, add confidence beyond the coder's own tests. For trivial low-blast-radius edits this heavyweight loop is overkill, but for production logic with security or correctness stakes it is safer than single-model self-review. See [[wiki/16-fractallyte-thread|Multi-LLM review, adversarial testing, and black-box acceptance]].
