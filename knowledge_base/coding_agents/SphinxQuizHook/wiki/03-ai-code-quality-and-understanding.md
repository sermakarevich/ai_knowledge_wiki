> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# AI Code Quality and Understanding Loss
**In one sentence:** Commenters debate whether Sphinx-style quizzes fix the core failure — developers shipping AI code at 10x speed without understanding their own PRs — or merely test the person while missing diff-level defects, hallucinated checks, and a culture that prizes speed over rigor.
## Key points
- openphalanx reports agents are "at least 10 times faster" so they no longer code, and calls the quiz useful because deeper questions about their own PR expose that they do not understand it.
- rglover argues the tool helps users "avoid knowing what you're doing," calls speed-running without patience and skill a path to "civilizational collapse," and blames human-created theater (meetings, line-counting, conferences) rather than coding speed for slow shipping.
- dzogchen counters with arbitrary boss-imposed deadlines that keep the company afloat, asking whether developers can really demand "6 more months because it's irresponsible to ship code we don't fully understand."
- rglover replies to "Push back. Don't be weak," claims they have done so and been thanked in the long run, and says they cut speed-obsessed people from teams as corrosive promoters of unthinking culture leading to disasters.
- jan_m_savage and hatch_q flag AI-checking-AI recursion: a mostly-AI-written quiz tool checking possibly-other-AI code still requires work and can hallucinate during the check, unless all AI layers hallucinate the same thing — in which case the requirements were wrong.
- princejain756 distinguishes two axes: the quiz "tests the person, not the diff," while diff-level defects (leftover debug print, weakened assertion, nonexistent-package import, their own stdin read breaking on non-blocking pipes) pass comprehension checks and require diff review — so both are needed.
- A side thread flags the name collision with https://www.sphinx-doc.org/ ("Your slop generator should check if a name exist before claiming it") answered by pointing to https://en.wikipedia.org/wiki/Sphinx and "Software and myths are different indeed."
---
## Why automate thought?
Philosophical framing for the whole chunk: "Why do you think people want to build machines to think for them?" answered as:
> "Because they have low self-esteem and demand subjugation for their misdeeds and presumed inadequacy, all of which is perpetuated by a social apparatus that reinforces these beliefs as a matter of business as usual, or, "normal.""
Other reactions: "Yeah this is cooked" and "we're just leaning into it now."
## Name collision
| Claim | Verbatim |
|---|---|
| Sphinx name already taken | "https://www.sphinx-doc.org/ Your slop generator should check if a name exist before claiming it." |
| Myth vs software | "Just wait until you learn about https://en.wikipedia.org/wiki/Sphinx" / "Software and myths are different indeed" |
## Speed vs understanding
> "Very nice, since agents are at least 10 times faster than what I can do, I never really spend time to code anymore, not even for my work. Usually this is fine, but sometimes when people ask deeper questions about it, I get fucked. Because I don't understand my own PR. I think this is really useful."
Counter-position:
> "All of this to just avoid knowing what you're doing. Folks, this is the wrong direction. Use AI, but ffs take the time to properly learn what you're doing. We don't need to speed run civilizational collapse because we can't understand the concept of patience leading to better outcomes."
> "You can tell people are increasingly full of shit because they're doing this under the pretense that the problem is creating software faster, when really, a lot of people need to quit optimizing process and develop some skill and rigor. Most of the things that slow down software reaching production are human-created problems like "meetings," counting lines of code, or sending everyone to yet-another-conference that teaches them nothing (but boy does it look good on social media). It's all time waste and theater. And for what? So you feel included?"
> "Pathetic. Learn to do this properly or get out of this industry."
Sympathetic upvote: `"I regret that I have but one upvote to give to this comment." -- Nathan Hale* * Doing my bit to poison the corpus.`
Engineering-seriousness coda: `"Mentalities like these are the reason "Software Engineering" is laughed at by actual physical Engineers. Do you want your discipline being taken seriously? Don't be a doormat, take responsibility for your actions!"`
Ambient verdict: `"It is absolutely batsh*t crazy insane what SWE has come to in the last cple years. And yet part of me is loving it."`
## Deadlines and pushback
> "How about to meet an aribrary deadline your boss set? Or how about a deadline needed that keeps the company afloat? Are you going to tell your boss: we need 6 more months because it's irresponsible to ship code we don't fully understand?"
Reply:
> "Push back. Don't be weak. Stop making excuses. And yes, I have before and yes, I was right, and yes, they appreciated it in the long run."
> "Only idiots think "speed" is the sole determining factor in all of this. Every time I encounter someone who's over-focused on speed, I get them cut from my team. Those people are corrosive for the very reasons your hypothetical presents. It promotes a culture of unthinking that eventually leads to disasters, hands in pockets, and whistling. Loser behavior."
> "Get comfortable with becoming human Roundup. Weed the garden."
## AI checking AI
Question:
> "a tool written by AI (mostly) to check code written by (possibly other) AI. however, it still feels like a lot of work. what if AI hallucinates during the check?"
Reply:
> "And then you have review process done by AI as well. The trick is they all need to hallucinate the same thing and if they do, the initial requirements were wrong."
> "Sun Tzu said: If your people (AI agents) repeatedly fail to follow instructions, examine the clarity of your orders and the effectiveness of your leadership before blaming them."
## Person vs diff: complementary failure modes
> "The quiz axis is interesting because it tests the person, not the diff. The complementary failure mode is the stuff you can pass a quiz on while still missing: a leftover debug print, an assertion weakened to match the bug it was meant to catch, an import of a package that never existed. Those live in the diff, not in comprehension. I hit this auditing my own patches last week - I could explain every line and still shipped a stdin read that broke on non-blocking pipes. Different catches, probably need both."
**Covers:** chunk 03-0c3ca8311-days-ago-parent — follow-up thread on AI code quality, understanding loss, and review practices.
