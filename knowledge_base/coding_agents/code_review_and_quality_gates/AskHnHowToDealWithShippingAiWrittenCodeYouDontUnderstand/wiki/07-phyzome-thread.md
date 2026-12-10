> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Vulnerabilities, understanding, and testing AI-written code
**In one sentence:** The thread argues that "it works" must include "no vulnerabilities," which requires deep understanding — not just poking and testing — while debating whether AI helps or harms security and whether testing practices should expand, shift to LLM QA, or be abandoned.
## Key points
- phyzome's premise is that if "works" includes "doesn't have vulnerabilities," then poking at code and adding tests is insufficient and deeper work is required.
- MisterMunchkin counters that hand-writing code does not solve security, claiming hand-written code may be less secure because the writer does not "contain the sum of all human knowledge."
- phyzome replies that what helps is "understanding the code deeply and thinking about it," which is imperfect, but "vibe coding means you don't even get that."
- spacedcowboy cites a 20-year-old non-LLM bug in gmime and argues vibe-coding may be the best way to find vulnerabilities via pattern-matching known anti-patterns, exhaustive search, and up-to-date weights, adding a release-script pass to ask AI to search for vulnerabilities and file them on the TODO list.
- ChrisMarshallNY advocates "lots and lots of testing," including interactive testing with the LLM, reporting more testing with LLMs than with own code, finding implementation errors rather than coding errors, and finding issues when running an LLM over mature "perfect" code.
- roncesvalles proposes the opposite extreme of zero unit tests, using README/DATA_MODEL.md natural-language specs plus Claude Code (Opus 5.5 xhigh) manual QA of touched endpoints, constrained to ~10k-LOC single-repo web apps with fully testable dev environments and sole authorship with line-by-line review.
- Critics warn that tests do not verify unreviewed code: g-b-r argues test suites cannot intercept all unintended behavior such as unintended internet connections or trojan completions, while michaelt notes 200 lines of tests for a 50-line AI fix makes review harder and Silhouette warns LLM test suites are substandard guardrails.
---
## Security premise: "works" includes vulnerabilities
**Covers:** phyzome 10 days ago parent comment + MisterMunchkin / phyzome follow-ups

| Speaker | Claim |
|---|---|
| phyzome | Links "the first paragraph here: https://alexgaynor.net/2026/sep/07/is-it-correct/" and states: "If your definition of \"works\" includes \"doesn't have vulnerabilities\", you're going to need to do more than just poke at it and add tests." |
| MisterMunchkin | "How does writing the code by hand solve that? If anything it's less likely to be secure, because you don't contain the sum of all human knowledge." |
| phyzome | "What helps solve it is understanding the code deeply and thinking about it." / "It's not perfect, but vibe coding means you don't even get that." |
| spacedcowboy | "Nothing is perfect. [1] is an issue I found that was 20 years old in gmime, no LLMs involved..." with footnote "1: https://github.com/jstedfast/gmime/issues/183" |

Verbatim mechanism claim for AI-assisted vuln hunting:

> "Vibe-coding actually might be the absolute best way to find vulnerabilities because the AI knows a lot more about them than you or I do, it can pattern-match against known anti-patterns, will do exhaustive searches without flagging halfway through, and is kept up-to-date by its ongoing weight-maintenance about new types of vulnerability."

Resulting workflow change:

> "What you have prompted me to do is add a pass to the 'make a release' script to ask it to search for vulnerabilities and report them, then put any found ones on the TODO list for the next pass."

## Testing as the answer — and what it costs
**Covers:** ChrisMarshallNY testing thread and replies

| Speaker | Claim |
|---|---|
| ChrisMarshallNY | "Testing." / "Lots and lots of testing. I usually interactively test with the LLM. Now that I'm spending less time, coding, I get to spend more time, testing." / "In my experience, I test more, with an LLM, than I did, with my own code. I don't find coding errors, but I do find implementation errors." / "On another note: I ran an LLM on a bunch of really mature code that I wrote, and could swear was \"perfect,\" and it found a number of issues." / "Nobody's perfect. Trust; but verify." |
| SimianSci | "So, in other words, we save time and money when it came to creating stuff, but we've made a whole bunch of new work around verification and testing of said stuff?" / "What have we gained aside from shifting where time and effort is spent in the design loop?" |
| onion2k | "The verification is what we always wanted but never had time for. For 30 years I wrote side project games without extensive testing or a fuzzer or anything because I wanted to spend my time writing the game. Now I can do that and still have the testing I always knew I should be building." |
| ChrisMarshallNY | "Engineering will always be difficult." / LLMs are "just another engineering tool, and good engineers will figure out how to implement them, in ways that absolutely blow away the garbage produced by non-engineers." |
| michaelt | "I find the problem with \"lots and lots of testing\" as a solution - (assuming by that you mean lots and lots of automated testing) is it invites lots and lots of lines of code - making code reviews even more challenging." / "If someone finds it burdensome to review my 50-line AI-generated bug fix, adding 200 lines of tests only gives them more lines to review." |
| kreneskyp | Builds tools for self/agents, battle-tests internally before release, runs "multiple agent teams simultaneously and do staged rollouts to reduce blast radius." |
| thevinter / alpha21io | "Better tested software duh" / "Shipping features and fixing bugs much, much faster." |
| VCFundedGenYer / theK | "no time is actually saved with LLMs. You spend more time testing or stepping on rakes finding out what it screwed up." / Lists "code? up", "build budget? Up", "developer output? Up", "developer oprrational costs? Waaay up!" |

## Zero unit tests proposal and rebuttals
**Covers:** roncesvalles zero-tests subthread

roncesvalles proposal:

> "I take the complete opposite approach which is to have zero unit tests now, because LLMs are excellent at both reviewing code to understand what's going on, and also doing manual QA given environment instructions. Lots of unit tests will just bloat the context which ultimately dilutes the quality of the LLM's work and also creates additional work (it has to update the code and the tests each time)."
> "Unit testing imo is pre-LLM. It was mostly to keep the human honest because the human can't possibly read all the code to make sure nothing broke."

roncesvalles method:

> "The README defines the expected behavior of my API endpoints and the overall program in natural language. Some repos have additional documents (like DATA_MODEL.md) that defines the nitty gritty of the distributed concurrency characteristics, data invariants and such other things."
> "Claude Code (Opus 5.5 xhigh), when it makes changes, tests the relevant endpoints for behavior based on what it touched."

Explicit caveats stated:

1. "These are relatively small-medium programs (~10k LOC) where the frontend and backend code reside in the same repo, and the frontend is strictly a web app, and where 100% of the functionality can be tested in the dev environment (incl the database)."
2. "I'm the only person working on these repos right now."
3. "I read every line written by the LLM and have things I don't like refactored or stashed and rewritten with a modified prompt, mostly based on intuition."

Cost discipline claim:

> "I genuinely believe anyone who exceeds usage on a $20 plan doesn't use Claude Code correctly. Always use a new context wherever possible. Always make surgical changes (or, broad changes with well-defined success criteria)."

Rebuttals:

| Speaker | Claim |
|---|---|
| nixon_why69 | "Are you maintaining a list of all invariants you want QA'd by the LLM after each change? How many tokens does this process take?" / "Ok, but why not just have the LLM generate tests? They're cheaper to run and more repeatable." |
| perlgeek | Compiler-caught errors reduce unit-test need: "Haskell needs fewer (and potentially different) tests than Perl or Python"; unit tests shine for well-defined-output algorithms like "sorting, searching, some types of computation, graph algorithms, geometry problems etc." |
| orthogonal_cube | Unit testing ensured "code operated according to an intended specification or outcome especially when it deals with a complex support matrix," citing "Java 11 vs Java 17," "RHEL 8 vs RHEL 9," and "Net-SNMP 5.2 vs 5.5" workarounds. |
| AnotherGoodName | "automated tests can be reviewed at a lower bar than production code." / "I have no shame in accepting vast quantities of ai generated automated tests at review time without really paying attention to them." |
| Silhouette | "IME writing a good test suite is one of the areas where current LLMs perform worst." / Trusting "a very substandard test suite to be one of those guard rails might be unwise." |
| flir | Splits tests into "the ones you care about, and the ones the LLM writes"; LLM tests are "akin to CoT - an artifact of the process that I don't need to inspect in detail"; concludes "unit tests aren't important any more. E2E testing on the other hand..." |
| ThrowawayR2 | "Accumulating tech debt in the tests will come back to haunt you in the long run when tests become harder to maintain or less reliable as the project evolves." |
| rgoulter / hgomersall | Tests should be obvious "at a glance," check "only one thing" in "assemble, act, assert" style, and minimize state-touching code; compiler/distributed-service cases discussed with snapshot and pass-by-pass testing. |
| henrymerrilees | "higher leverage testing techniques are now more accessible than ever! E.g., property-based and metamorphic testing." |

## Review vs trust: can tests replace reading the code?
**Covers:** g-b-r verification subthread through end of chunk

| Speaker | Claim |
|---|---|
| g-b-r | "The point is that you're not verifying if you don't even review the code." / "Even if your test suite tested every single possible behavior and code path, tests usually can't intercept all possible unintended behavior that an LLM might have added." / "most test suites don't intercept any unintented behavior (such as unintended internet connections)." / LLM "might have dropped any whatsoever code: maybe some of your project's code resembles the one of a trojan in its training, so it completes it with the trojan." |
| ChrisMarshallNY | "So you currently routinely review the machine code and link tables produced by your compiler?" / "Eventually, the tools become trustworthy, and we no longer need to worry about their products." / "We're just about there, with frontier LLMs, but I don't think we're all the way there, yet." |
| AstroBen | 'English isn\'t a good programming language'; LLM speedup comes from making "assumptions for us and reads between the lines"; trusting output requires mind-reading: "That's not coming any time soon." |
| HotHotLava / g-b-r | Human+compiler+linker toolchain also has "some unknown, low probability of error" vs "LLMs instead are inscrutable, can output whenever at any time and you can't \"fix their bugs\"!" / "LLMs for the time being are wildly more unpredictable." / "Indeed, LLMs are orders of magnitude more unreliable than that." |
| fercircularbuf / g-b-r | "Given how many security vulnerabilities SOTA models are able to catch in software we've considered some of the most mature ever written, they can most certainly be more reliable in certain contexts" vs "They're sure useful to find some vulnerabilities not previously noticed, but that doesn't make them write code better than humans." |

**Covers:** Reply thread starting from phyzome comment on AI-code understanding.
