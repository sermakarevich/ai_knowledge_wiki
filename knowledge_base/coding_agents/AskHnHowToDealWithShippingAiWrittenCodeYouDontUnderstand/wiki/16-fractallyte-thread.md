[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Multi-LLM review, adversarial testing, and black-box acceptance
**In one sentence:** The thread argues that mostly reliable AI-written code requires at least two different LLMs in coder-versus-reviewer loops plus separate checks such as fuzzing and mutation testing, while debating whether quality still matters and whether specs plus tests make the code itself an acceptable black box.
## Key points
- Use two or even three different LLMs — for example Claude to code and Codex to do adversarial review — iterating back and forth for several iterations before converging on an acceptably "correct" version.
- Different models fix different failures: occasionally Claude cannot fix an issue that Codex can because it has a different approach, which is presented as the reason at least two LLMs are needed for mostly reliable code.
- Keep the code-writing agent separate from the checks it is judged by, since separate checks caught way more than the coding agent's own tests, and consider automating the orchestration with zeroshot.sh.
- Add fault injection through fuzzing and chaos plus mutation testing to help the AI write better tests and gain confidence in the tests that are written, including asking a second agent to fuzz-test, adversarially review, or explain the first agent's code.
- Counter the black-box worry with the compiled-language analogy that C++ or Rust authors do not routinely try to understand the generated assembly code.
- Frame career practice as specs in and passing tests out: write specs, launch one agent to implement, launch a second agent to keep the first honest, then launch as many hole-poking agents as budget allows because the code was always a black box.
- Split over quality: one side says quality is all that differentiates humans from agents and calls abandoning it dangerously negligent, while the other says quality was never job number one, most pre-AI software was already crap, and executives will not see 3 hours of PR review as time well spent when an agent can just be told to watch for a failure scenario.
---
## Two-model coding and adversarial review
**Covers:** fractallyte comment through paid_dot_expert reply

| Claim | Detail from chunk |
|---|---|
| Coding plus adversarial review | "Claude to do the coding, and Codex to do an adversarial review" |
| Iteration pattern | "This can go back and forth for several iterations before converging on an acceptably 'correct' version of the code" |
| Why two models help | "Occasionally, Claude may not be able to fix the issue – and it may turn out that Codex can, because it has a different approach." |
| Reliability claim | "at least two LLMs is the only way to get (mostly) reliable code." |
| Automation suggestion | "You can automate this entire orchestration with zeroshot.sh, mentioning it since it is relevant here." — eivindmeyer |
| Longer model chain | "Claude, ChatGPT, Google Gemini, then Replit..." — NishanStepak |
| Second-agent uses | "What if you asked your second agent to fuzz test the work of the first agent, adversarial code review, or make a video to explain all the code." — paid_dot_expert |
| Reaction | "It's agents all the way down!" — voidUpdate |

Verbatim quotes:
- "You should be using two (or even three) different LLMs."
- "Either way, at least two LLMs is the only way to get (mostly) reliable code."

## Separate checks, fuzzing, and mutation testing
**Covers:** webarchitect comment through Bootstrapper909 reply

| Claim | Detail from chunk |
|---|---|
| Fault injection preference | "I like fault injection (fuzzing, chaos), and mutation testing." — webarchitect |
| Purpose | "I think introducing these helps the AI write better tests and helps having some confidence in the tests that are written." — webarchitect |
| Separation of duties | "We split them. The agent writing the code never writes the checks it's judged by, and those separate checks caught way more than its own tests did." — Bootstrapper909 |

## Quality debate and transparency
**Covers:** pluc flagged comment through 1110101001000110 reply chain

| Position | Detail from chunk |
|---|---|
| Pro-quality objection | "hope this is sarcasm - why would quality not matter anymore? So why did it matter before in the first place?" — Ultcyber |
| Quality as differentiator | "quality is all we have, it’s what makes us different from these agents." — ORDINAND_PIZZA |
| Ambiguity argument | "quality is perplexing to agents because it requires a strange loop into asking why. there’s not always a clear answer. but i think the power is in the ambiguity." — ORDINAND_PIZZA |
| Scale warning | "if we don’t know why (or don’t care) then what happens if we all adopt this attitude at scale?" — ORDINAND_PIZZA |
| Skeptical counter | "With the number of software flaws we found even before AI, I don't think quality was ever job #1." — pixl97 |
| Negligence framing | "The entire industry is dangerously negligent, we just have better tools and stronger incentives now." — pluc |
| Review-time challenge | "Why spend 3h code-reviewing a PR when you know if it breaks you just tell your agent to watch out for that specific scenario? Which executive will see that as time well spent?" — pluc |
| Transparency proposal | "if quality is the currency, then we can be open and transparent about the code and software that we use." — 1110101001000110 |
| Pre-AI quality judgment | "I suspect that most of the software that I use is crap, and was so even before AI came along. Maybe AI can actually make this crappy software better?" — 1110101001000110 |

Verbatim quotes:
- "wow, “quality is no longer an objective” is a wild idea that feels dangerously negligent."
- "Why spend 3h code-reviewing a PR when you know if it breaks you just tell your agent to watch out for that specific scenario?"

## Black-box acceptance, specs, and engineering identity
**Covers:** diego_moita comment through end of chunk

| Claim | Detail from chunk |
|---|---|
| Assembly analogy | "When you write C++ or Rust do you try to understand the generated assembly code?" — diego_moita, responding to "I'm writing code these days and it all feels like a black box." |
| Credential objection | "Any software engineer shipping A.I. code should stop calling himself an 'engineer.'" and "Imagine the carnage if real engineers started vibe-designing bridges." — reaperducer |
| Rebuttal | "Software engineering is a very different form of engineering than something like building a bridge. This has always been true. Even before LLMs, there was a lot of hobbled together code going out there from 'real engineers.'" — cheeze |
| Adoption claim | "_Most_ professional software engineers (women too, not just him!) are using LLMs and are moving some amount of faster as a result." — cheeze |
| Specs-over-code model | "Specs come in, passing tests come out. If you find an issue, your specs were shit." — lijok |
| Multi-agent workflow | "You write your specs, you launch an agent to implement them. You launch a 2nd agent to keep the first one honest. When done, you launch as many agents as you have budget to try and poke holes in the implementation. As it always was the case." — lijok |
| Black-box claim | "The code was always a black box. Always." — lijok |
| Replacement anecdote | "If I say I replaced a bunch of SaaS with AI produced replacements, it's upvoted. Surprise! I don't care about programming and I don't look at the code in the successful replacements either." — thraway3837 |

Verbatim quotes:
- "Specs come in, passing tests come out. If you find an issue, your specs were shit."
- "You write your specs, you launch an agent to implement them. You launch a 2nd agent to keep the first one honest."
- "Like it or not, the genie is out of the box, and the realization you were never really good at your job to begin with is gonna set in eventually."
- "I don't look at the code in the successful replacements either."
