[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# jeremyjh Thread: Out-of-Distribution Knowledge, Feedback Loops, and YOLO Shipping
**In one sentence:** The thread argues humans still beat AI on out-of-distribution business and architecture knowledge, that LLMs default to hacky herd solutions and fail on novel or long-feedback-loop work without tight human guidance, and splits over whether to YOLO-merge and let future models clean up or insist on understanding for operations and maintenance.
## Key points
- jeremyjh claims the durable human edge is knowledge outside the training distribution — business, product, and internal architecture — without which some new features cannot be designed successfully.
- Patchwork memory systems, docs, and context-stuffing cannot substitute for integrated knowledge because they pollute context, while real integration happens during human sleep or model pre-training and RL, and LLMs degrade during fine-tuning.
- Multiple commenters report course-correcting Claude on almost every big change because unguided output follows herd hacky patterns from training data, though a few words of guidance can redirect it to a better design.
- Novel-domain work breaks the "generally guidable" claim: SOTA models make bad first-attempt assumptions, get stuck on correct axioms, and circle without insight, especially outside CRUD work overrepresented by millions to billions of lines in training data.
- Tight feedback loops determine iteration success: CRUD code can iterate 1,000 times in 6 hours with self-checks, while a diffusion model for terrain generation can spend 6+ hours training on a 5090 only for quality to degrade versus the last experiment.
- The YOLO camp merges off title or description alone, accepts unmaintainable code, and bets a future model ("Fable 6") will de-slopify it the way Opus 5.5 cleans up Opus 4.6 slop, prioritizing shipping features over abstractions.
- Operations critics warn unowned billion-SLOC AI codebases with inconsistent style and questionable tests raise MTTR and create Russian-roulette dependence on models that may be unavailable, context-less, or increasingly costly, since writing code remains the way to really understand hot paths.
---
## Human advantage is out-of-distribution knowledge
**Covers:** jeremyjh10 days ago | root |

| Claim | Detail |
|---|---|
| Advantage | "I know things that are not in the training distribution. Things about our business, our product, and its internal architecture." |
| Consequence | "Without this knowledge, some new features cannot be designed successfully." |
| Why memory patchwork fails | "all the patchwork 'memory' systems, all the docs etc, will never get there because at some point they just pollute context." |
| Where integration happens | "Knowledge has to be integrated, and that is what happens during sleep for humans, during pre-training and RL for models." |
| Learning inefficiency | "LLMs are terribly inefficient at learning though and degrade generally during fine-tuning." |

Verbatim opening: "Its really sad that you think that an intelligence that cannot learn is better than you at everything."

## Design superiority debate and course-correction
**Covers:** trio8453 / birdsongs / alfjal replies

- trio8453 says he gives agents a lot of input and iterates a lot before being happy, but does not think he is "somehow superior in design patterns or any other general part of coding just because I happen to be human or because I have years of experience."
- birdsongs replies no one claimed that; the point is using tools "in a way that gives you insight into what they produce" so "as an engineer, you know the shape of the output, before it's made."
- alfjal: "I do course-correct Claude on almost every big change. YOLOing it would superficially look fine, until the latent issues catch up with you."
- trio8453 agrees he course-corrects all the time too, but does not exclude AI "from the initial design."
- eli_gottlieb / rerdavies aside: "Claude's not gonna be a dick to you for thinking you're superior" and "Claude is extremely good at accepting constructive criticism."

## Hacky defaults, herd behavior, and novel-domain failure
**Covers:** hathawsh / Silhouette replies

- hathawsh: "They often choose a hacky solution because that's what they encountered in similar situations in their training. It generally only takes a few words to guide them to a better design than what they saw in the wild, but if you don't guide them, they follow the herd."
- Silhouette challenges "generally": "If you're working on something novel then it's not exactly unusual for even SOTA models to produce a first attempt that makes some very bad assumptions but then get stuck when instructed to use correct axioms instead."
- Metaphor used: "This looks a lot like the suduko meme - without any real insight into the problem the models end up just iterating around in circles and never finding a solution."
- Scope condition: "You probably won't see this very often if you're working on simple CRUD web applications where there are millions if not billions of lines of code in the training data set" versus "software to control some kind of equipment or analyse the results of some kind of experiment where the LLM might have little if any training data."

## Feedback loops: tight versus long
**Covers:** tstrimple / Silhouette exchange

| Position | Verbatim / detail |
|---|---|
| tstrimple rule | "Any time the LLM can establish a tight feedback loop it can iterate effectively enough to make good progress. But if for one reason or another that feedback loop is long, the more guidance and direction they seem to need." |
| Long-loop example | Diffusion model for terrain generation recreating "realistic terrain based on water flow and erosion on top of plate tectonics"; "Sometimes it'll spend 6+ hours training a diffusion model on my 5090 just for the quality to degrade compared to the last experiment." |
| Contrast | Letting the model "go wild trying different approaches" fails versus when "it can iterate 1000 times in those 6 hours while checking its own answers." |
| Silhouette rebuttal | "Not any time. Your feedback loop must provide some direction so the iteration is at least heading towards an improvement. For novel applications you might not have a convenient way to do that yet." |
| Local-maximum risk | Incremental updates can converge "on a local maximum" that "might not be a solution at all," missing "much better solutions that a real developer with more insight might find." |
| Restart failure | Feedback may be "'Start again because you're hopelessly off track'. Sometimes even when they start again they just get hopelessly off-track again," even with close supervision and explicit prompts to do something else. |
| tstrimple definition | "a feedback loop involves both feedback and a loop. So by my reckoning the 'feedback loop' must, by definition, guide the direction of the next step." |
| Human-in-loop | In new territory domain experts "cannot necessarily put into code and descriptions what 'better' or 'right' is" but "can recognize it when they see it"; "If the LLM is waiting 2 days for your feedback, the loop is 2 days long." |
| Silhouette definition | Binary success/fail or sliding-scale "how close did it get?" counts as feedback and as a feedback loop "even if the evaluation wasn't enough to point in a specific direction." |

## YOLO shipping versus abstractions
**Covers:** xvector / smashed / lukewilson02 / bobmarleybiceps / rerdavies

- xvector (self-described "Senior dev, paid well at a FAANG"): "I just YOLO merge after reading the change description" and "I don't really care about the code being unmaintainable. Fable 6 or whatever will take care of it, just like Opus 5.5 takes care of our Opus 4.6 slop. The code working and our feature shipping is way way more important."
- Pushback: "How long until they realize you bring nothing to the table, they can automate the yolo merges, and you're no longer well compensated?"
- xvector evolution: "I am now responsible for more big-picture decisions than I was previously, with Claude taking on the role of SWE (or a team of them). Despite this, there is still way more work than people" and "we're working on that, I can't wait" on automating YOLO merges.
- xvector convergence: "Shipping the feature is the most important thing, Opus 5.5 is good enough with correctness that I merge off the title or description alone" and "A year from now Fable 6 will de-slopify, so I don't really care about having pretty abstractions."
- smashed: "Even with opus 5.5 which everyone praises for its wonderful coding abilities, I keep catching awful coding abstractions or missing abstractions" because "It can keep patching everything left and right whenever a new requirement comes up so it does not 'need' to build abstractions, and it will only do it to please the human reviewer."
- lukewilson02 middle path: "I still decide on architecture, pipelines, and algorithms, and let the agent fill in interfaces, methods, and packages. Are any of them good? Certainly not. But they work."
- bobmarleybiceps: comfortable letting LLMs implement "individual functions or algorithms" but "it takes some effort to make sure separate things stay separated."
- rerdavies on rewrites: "Claude is extremely good at performing large rewrites that are needed if you need to adjust an abstraction on the fly" since initial abstractions often "don't survive well."

## Numeric code you cannot verify by eye
**Covers:** bobmarleybiceps physics-simulation arrays / keldaris / rerdavies SPICE anecdote

Exact arrays quoted as unverifiable:

```cpp
static constexpr std::array<int, Q> cx{0, 1, 0, -1, 0, 1, -1, -1, 1};
static constexpr std::array<int, Q> cy{0, 0, 1, 0, -1, 1, 1, -1, -1};
static constexpr std::array<real_t, Q> w{
       real_t(4) / 9,  real_t(1) / 9,  real_t(1) / 9,  real_t(1) / 9, real_t(1) / 9,
       real_t(1) / 36, real_t(1) / 36, real_t(1) / 36, real_t(1) / 36};
static constexpr std::array<int, Q> opp{0, 3, 4, 1, 2, 7, 8, 5, 6};
```

- bobmarleybiceps: "I know what these are for, but I have no clue if any of the numbers are right :-)"
- keldaris identification: "they are indeed right" and "Didn't expect to see a D2Q9 LBM simulation on HN today."
- rerdavies chilling case: ground-up SPICE circuit simulator for realtime simulation from papers and "The Spice Manual (3rd edition)"; habit of citing "page numbers and equation numbers" plus URLs; "Imagine my surprise when Claude also provided correct comment references to pages and equation numbers when I asked it to write code to implement diode models."

## Operations risk: who supports the black box
**Covers:** nunez / adrianstoll replies

- nunez: "You understand the product but not the process" is "okay as an end user who only cares about features but can be disastrous when something goes wrong and your only hope is to prompt an LLM that might or might not be (a) available or (b) not read into the context of the codebase."
- Worsening factor: "many teams STILL don't own what they write and have SREs serve as their first-line. These folks NEED to know how the hot paths of the services they support work without the memory or tools that your Claude account has."
- Codebase shape feared: "a codebase that's a billion SLOC for no reason with inconsistent code style and questionable tests littered everywhere."
- Strong claim: "writing the code OR having written a lot of code in the past is the only way to REALLY understand what's going on."
- adrianstoll counter: "Good SREs can support a service without being familiar with the details. They use generic mitigations (e.g. rollback to a know good release, request an emergency quota increase, etc) to quickly stop the bleeding without needing to understand the root cause."
- nunez rebuttal: knowing details "massively reduces MTTR," enabling proactive resolution ("This keeps happening when that log message keeps appearing; here is the PR that fixes this bug; here is the runbook") versus reactive quota increases "which costs money" and rollbacks "which might introduce security concerns."
- Forward risk: "AI-generated codebases grow and change too quickly for humans to keep up, the issue becomes over-reliance on agents over time, a Russian Roulette style of problem when the cost to access to these models keeps increasing."
