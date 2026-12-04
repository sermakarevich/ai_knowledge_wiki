[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Optional vs mandatory quiz gates
**In one sentence:** Keeping the Sphinx quiz optional lets uncertain developers reach for it as a self-check instead of becoming another mandatory checkbox, while commenters debate whether opt-in self-testing, PR/merge blocking, or code review is the right enforcement point given that conscientious users may not need it and careless shippers may resent it.
## Key points
- The chunk's opening thesis is that optional use lets people reach for the quiz when uncertain, instead of turning it into another checkbox as PR volume grows.
- Skeptics ask who the tool is for: hypfer splits LLM code use into code-you-care-about (already read and forced into a mental model) versus code-you-don't-care-about (sorta-fits solution never read), and altmanaltman / compounding-err argue carers won't need it and non-carers will treat it as unwanted friction.
- Supporters frame it as a guardrail for juniors and high-volume AI shippers: nkmnz cites developers roughly doubling every ~3 years so half have less than 3 years of experience and most didn't study CS, calling the quiz the new warning voice that told people 5 to 10 years ago never to copy StackOverflow code they didn't understand.
- The architecture sub-thread disputes whether AI necessarily writes un-architected code: Zambyte says human architecture lives in brains and ephemeral chats so repos must capture decisions (likes openspec for iterative architectural questions), _rwo counters with a ~15-year-old codebase example of 6 different audit-trail implementations, and jdthedisciple says SOTA models on established stacks like .NET follow decades of patterns (DI, EF Core, ASP.NET Core).
- Critics of current model output quality say logical units, boundaries, and cohesion remain weak: marijnz reports awkward decisions on cohesion and boundaries, flaburgan asks whether maintainability is for humans or LLMs and whether duplication without performance consequences matters if only AI modifies it, and diek reports vibe-coded repos accumulating broken abstractions where refactor attempts become huge churn without fixing things.
- OSS-maintainer enforcement is contested: thomask1995 calls it killer for OSS maintainers, but jeffreysmith reports asking a bunch of maintainers who all hated anything where they fear the submission was vibed because of the avalanche of code and bigger problems, while sailorganymede's parallel project vibecheck.dev blocks merging at PR level and argues it at least slows down ticket-dump-and-ship behavior when culture change is hard but quick to implement.
- Team-culture anecdotes support intentional friction: sailorganymede cites AI token leaderboards plus mandates to use AI for every step leading to bad bugs from copy-pasting Jira into prompts, maximg68 reports colleague pushback claiming careful upfront planning gives the same understanding while personally finding the agent covered scenarios missed in planning, and shigosag frames the quiz as a healthy reality-check habit against AI laziness.
- Quiz-design limits are explicit: reddmachine says it should kick in before code is written not before pushing and that MCQ style makes people guess without understanding, zapkyeskrill asks whether it checks if answers are AI-generated with the author-adjacent answer "Not yet" plus no-copy-paste forcing use of visualisation, and bodash / cjimesh / aavisangle position alternatives as pre-code planning mode plus humantodo.dev during coding plus Sphinx after code, normal code review, or quizzing a separate no-history agent session about the code.
---
## Optional self-check vs mandatory gate
**Covers:** chunk 02-keeping-it-optional-also-lets-people, opening thesis through PR/merge-gate comments

| Claim | Detail from chunk |
|---|---|
| Opening thesis | "Keeping it optional also lets people reach for it when they're uncertain, instead of turning it into another checkbox as PR volume grows." |
| PR-level blocking variant | sailorganymede built a similar project (https://github.com/bhurghundii/vibecheck.dev) "except it prevents you from merging on the PR level." |
| Why block anyway | "there are teams where people are just pumping tons of AI code without understanding their work (literally take the ticket and dump it) and shipping it. culture change is the right answer but v hard but this at least slows things down and is quick to implement" |
| Imposed on others | mikepurvis: "I think this tool is meant to be something you impose on your colleagues who treat all code like the second bucket." |
| OSS maintainer rejection | jeffreysmith: asked "a bunch of them" with a similar idea and "they all hated the idea. They mostly just don't want to deal with anything where they fear that the person vibed the submission. Just no desire to engage with at all, because they've got so many bigger problems with the avalance [sic] of code coming their way." |
| Normal review suffices | cjimesh: "Its the right problem statement, but we normally let the code review process take care of this." |
| Staged pipeline proposal | bodash: "pre-code: planning mode", "coding: humantodo.dev", "after-code: sphinx hook" |

Verbatim quotes:
- "Keeping it optional also lets people reach for it when they're uncertain, instead of turning it into another checkbox as PR volume grows."
- "Humans are now test subjects in the ci pipeline" — ericand
- "I think this should kick in before any code is written not before any code is pushed." — reddmachine

## Who is it for? Usefulness skepticism
**Covers:** chunk 02-keeping-it-optional-also-lets-people, who-is-it-for and two-buckets comments

| Claim | Detail from chunk |
|---|---|
| Dismissal | altmanaltman: 'People who care about the problem will definitely not be using this as a method to "understand" their code. People who don't care about this problem will continue to not care.' Follow-up: "So, who is this for?" |
| Two-bucket workflow | hypfer uses LLMs in "two distinct ways": (1) "when I care about the code. That's when I actually read what it produces and force it to use my mental model of how things should be." (2) "when I just need a solution that sorta fits the requirements provided. Then I don't read the code because I really do not care." Conclusion: "So this hook would either ask me things I know, or it would ask me things I do not care about." plus "this is very workflow-dependent." |
| Cute but useless | compounding-err: "This is cute and novel, but practically useless. For those who use AI efficiently and effectively, this is useless. For those who don't, this becomes friction they don't want. Who really needs this?" |
| Master question | man_luke: "So who is the master of whom?" |
| Outsource-thinking reaction | totallykvothe: '"Outsource your thinking"' plus "I'm sorry, what?" |
| Positive habit framing | shigosag: "Love this idea, it's way too easy to get lazy with AI, so having a quick reality check like this is actually a super healthy habit to build" |
| Understanding over reviewer | alexwrich: "Nice idea. I like that it tests whether the person understands the change instead of adding another AI reviewer." plus "We added the tests before we switch to fully agentic AI development using automo - ie we tested every member of staff and now trust them to be the eyes." with disclosure "I'm building automo.build fully to fix this." |

## Junior influx and why gates help
**Covers:** chunk 02-keeping-it-optional-also-lets-people, nkmnz slop/junior-developer comments

| Claim | Detail from chunk |
|---|---|
| Slop is old problem | nkmnz: "Yes, slop is bad. Carelessness is bad. Lack of understanding is bad. It always has been. Code has been copied from stackoverflow. Built-in methods or std libraries have been used in a wrong way. Edge cases haven't been covered. Rate-limiting and other hardening tasks haven't been taken care of until the system broke. The code wasn't DRY." |
| Gates elevate | nkmnz: "people are building tools that not only hide the solutions to these problems in some obscure coding tool, markdown file, or agent harness, but they build gates that help developers to elevate themselves from the darkness of not knowing better." |
| Doubling numbers | nkmnz: "The number of developers roughly doubles every ~3 years, so at any given time, half of the people building software have less than 3 years of experience. Most of them didn't even study CS before starting their careers." |
| New warning voice | nkmnz: "Tools like this will be the new warning voice that told people like us 5 to 10 years ago to never copy code from stackoverflow that you didn't understand. It's great." |

## Architecture: does AI write un-architected code?
**Covers:** chunk 02-keeping-it-optional-also-lets-people, xiaoyu2006 through diek architecture sub-thread

| Claim | Detail from chunk |
|---|---|
| Blunt diagnosis | xiaoyu2006: "The problem with AI SE is that AI writes un-architecture-ed code. The problem #2 is that a lot of people suck even more...." |
| System for decisions | Zambyte: "AI writes unarchitectes [sic] code if you don't have a system for developing and maintaining a consistent architecture over time. In human coding, a lot of architecture decisions tend to only live in human brains, communicated through ephemeral means (text chats, voice calls, etc) and are not concretely documented. Since LLMs don't really have a way to manage long running architectural decisions (memory systems can only get so far, like it won't capture architectural decisions if you never talk about architectural decisions), you have to (have your agent) capture architecture design within the repository." plus "I personally like using openspec for this, because it makes the model iteratively ask you architectual [sic] decisions, and then manages creating and accessing the documents as needed." |
| Old-codebase counter | _rwo, on a ~15y old codebase: "guess that the famous 'architecture' is - a glue of half-baked solutions, unfinished ideas and inconsistencies. Recently I discovered there are 6 different ways used to create audit trails in the app. The 'human memory' lives until person decided to switch job or is fired. Then the next person re-invents the wheel and cycle continues." |
| Established stacks help | jdthedisciple: "I use SOTA models with established stacks like .NET which allow my agent to easily follow decades of best practiced patterns (DI, EF Core, ASP.NET Core...) so you still and up with proper architecture." plus "In fact I can easily still manually inspect everything bc I already know how it's supposed to be written." |
| Cohesion still weak | marijnz: "From my experience, the latest models still struggle to create good architecture in the sense of good system design. You mention a couple of generally helpful patterns for the structure of the code. But they don't help much to create logical units, with intuitive boundaries, good cohesion etc. - at which even the latest models constantly make awkward decisions." |
| Maintainable for whom? | flaburgan: "what is the goal of those logical units? If the answer is, to make the code more maintainable, then the next question is, for whom? For humans, or for llms? Is it still important that the code is maintainable for humans if no humans read it anymore?" plus "What is 'good quality' code in the age of AI? If there is a lot of duplication but no performance consequences, is it really a problem if only AI modify it?" |
| Complex products still need it | marijnz: "in lower complexity products, it's already not that important anymore. But I can see that for more complex cases (I'm working on a fairly complex video game for example), the maintainability is currently still important. As the latest models would otherwise still create too many inconsistencies that they can't dig themselves out of. Who knows where we are in 6 to 12 months, though!" |
| Broken abstractions | diek: "I have access to every frontier model at work. None of them write what I would call clean code. At work the teams that have gone fully vibe-coded have repos full of broken abstractions that just accumulate over time. Eventually most of the effort of the team and their AI tokens seemingly goes to fixing issues that then break other things. Any attempt at 'refactor this mess, make no mistakes' turns into a _huge_ churn of changes ('shuffling the deck chairs') without ever really fixing things." |
| Blame and skills | jdthedisciple: "Yea but you chose to blame the LLM, not the vibe coders." and "As I said: prompting correctly and reviewing are still indispensable skills." plus "Ofc a big part of it is still knowing how to prompt correctly and manage context." and "Perhaps a lot of devs still have a flawed mental model of how these things even work." |

## Team culture, mandates, and quiz-design limits
**Covers:** chunk 02-keeping-it-optional-also-lets-people, token-leaderboard through MCQ/AI-answer comments

| Claim | Detail from chunk |
|---|---|
| Token mandates and Jira paste | sailorganymede: "I come from an engineering culture where we got AI token leaderboards and mandates to use AI for every single step of the development process. We started running into bad bugs recently due to people just copy pasting the Jira into the prompt so I feel there is space to put some intentionality in the areas which matter." |
| Planning pushback | maximg68: "I also experienced pushback when I shared a similar skill with some of my colleagues (and it didn't mention 'vibe' in the name). The main objection was 'I am doing careful planning upfront, so I have the same level of understanding of the code as before'." plus "In my experience, the agent was going over the scenarios that I failed to consider during the planning stage, and it was net positive. I haven't tried it with a spec-driven approach." |
| MCQ guessing | reddmachine: "from my experience implementing something similar, an MCQ style makes people guess without really understanding." |
| AI-generated answers | zapkyeskrill: "Does it check if the answers are AI generated?" sailorganymede: "Not yet. But you're like the 5th person to mention it so I think I'll add that feature. There are some AI prevention stuff like you can't copy paste which means you gotta use the visualisation." |
| Separate-session self-quiz | aavisangle: "I ask the question to agent from separate session without history to know more about my code" |
| Windows request | SDeniz: "I think this could be really useful. Any chance you could add native Windows support?" |
