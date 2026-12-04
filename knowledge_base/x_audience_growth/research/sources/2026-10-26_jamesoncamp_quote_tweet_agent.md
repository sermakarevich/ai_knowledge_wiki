# JamesonCamp, quote tweets as the growth engine with an agent and a decision model (X Article, 2026-10-26)

Source: https://x.com/JamesonCamp/status/2114743658184602082 (34K views, 93 likes at parse time). Parsed 2026-10-27 from the native X Article in the logged-in browser. Promotional for Nace's Drex decision model, benchmarked in the text against Jev 1.14. Embedded quoted tweets appear as flattened text.

I average 5 million impressions a month on X, and most of it comes from quote tweets. An AI agent finds the posts. I write the takes.
Emirates posted their new premium economy seat. I quote tweeted it with one line: the elite travel hack nobody uses. Over 1 million impressions.
James Camp ,
@JamesonCamp
·
Sep 5
Elite hack is premium economy for international flights 

MUCH cheaper than business and MUCH nicer than economy 

This is insane though. Everyday the middle class gets closer to living the life of the elites years ago

Don’t listen to doomers. Quality of life continues to climb
Show more
Quote
Emirates
@emirates
·
Sep 5
This is the next generation Emirates Premium Economy.
70
183
4.7K
1M
a16z posted a chart that 98% of US households aren't paying for AI yet. I quote tweeted it with how behind I feel even doing half my work in Codex. 140k.
James Camp ,
@JamesonCamp
·
Oct 2
I constantly feel behind and stressed

This is coming from someone who does 50% of his work inside codex, often has multiple agents running, and follows the benchmarks of model releases 

Then I see something like this and I’m reminded…we are still so early 

If you’re reading
Show more
Quote
a16z
@a16z
·
Oct 1
98% of US households aren't paying for AI yet

More charts in State of Markets II: 
https://
a16z.news/p/state-of-mar
kets-ii
…
108
102
1.8K
140K
Neither of those took me more than a minute to write.
The secret isn't writing better. It's picking the right post, early, with a real take. And agents are so obscenely good at picking now.
You can have the same system. I'll show you the exact setup: @bot as the agent, Drex Max from Nace as the decision model, and every prompt I use, ready to copy.
One rule before anything else:
The agent finds the posts and tells me where the take is. I write the content myself, sometimes AI helps me clean up my brain dump, but the ideas are mine.
Here's everything in this one:
the 3 steps
set it up
step 1: scan
step 2: shortlist and ideas
step 3: post and learn
what I've learned quote tweeting every day
the checklist
the 3 steps
To run it you need 3 steps:
Scan
Shortlist and ideas
Post and learn
They work together.
Scan looks at thousands of posts and decides which ones are worth a QT. Shortlist hands me the top 5 every morning with an angle for each. I write the QT. Post and learn tells me to post while the original is still climbing, then figures out what actually worked.
And it runs on one decision model in the middle. That's the part that makes thousands of decisions a day affordable. You'll see why.
set it up
1. Pick an agent with X access. Mine is Grok Bot (@bot), connected to my X. Any agent that can read X through a connection or the API works.
2. Connect X. It needs to read your lists, search and trending, and pull each post's text, author, likes, reposts, quote count and how many minutes ago it went up. It never posts. You do.
3. Build 3 to 4 X lists. 30 to 80 accounts each, the people whose posts you'd actually react to. Mine: AI founders, tool builders, design, cars.
4. Get a Drex key. Drex Max is Nace's decision model. A decision model doesn't write anything. It picks between answers you give it and tells you how sure it is. Make a key at console.nace.ai. 
Grab your key here, then give it to your agent:
export DREX_API_KEY=nace_sk_...
On Codex, Nace has an agent skill that wires it in for you, and "check my Drex key" confirms it works without spending credit.
5. Tell the agent how to call it. You hand Drex the post as data, one question and the answers you allow. It sends back a probability for each answer. Nothing else.
For each post, call Drex with:
  state: {
    "text": "[post text]",
    "author": "[@handle]",
    "likes": [n], "reposts": [n], "quotes": [n],
    "minutes_since_posted": [n],
    "my_niche": "[AI, tools, launches]"
  }
  question: "Is this post worth a quote tweet for [me]?"
  options: ["worth a QT", "skip"]
Keep the probability for "worth a QT".
6. Pick where results land. A Notion table, a Google Sheet, or a DM to yourself. Mine is one DM every morning.
7. Schedule it. Make it a daily routine in your agent, or a cron job. Mine runs at 6am. In Grok Bot I just paste this:
Make this a routine. Every day at [6am], run my QT scan
(step 1 below), then send me the shortlist (step 2) as
one DM. Never post anything. I post everything myself.
That's the whole setup. Now the three steps.
step 1: scan
Shortlist can't work without scan. Pick from a small pile and you get small QTs.
Where it looks
my X lists: AI founders, tool builders, design, cars
search for launch terms in my niche
what's trending right now
That's a few thousand posts a day.
What it decides
Every post goes to Drex Max, Nace's decision model, with one question: worth a QT? It reads the post and its numbers and returns a probability. It's reading for:
early velocity: lots of likes and reposts in the first 30 minutes
my niche: AI, tools, launches, things I actually use
room for a take: is there something I'd add, or just "this is cool"?
too late: has it already been quote tweeted to death?
risk: is this an account I don't want my name next to?
Why it needs a decision model
3,000 posts is 3,000 decisions a day. Put a big frontier model on every one and you burn a fortune in tokens just to find five posts.
Drex is up to 167x cheaper per token than the models behind Claude, GPT and Gemini computer use, and makes a median decision in 174ms. So scanning thousands of posts a day is pocket change, and it's done before I'm up. It's accurate too: 88.3% on Mind2Web versus 86.5% for Jev 1.14, the closest decision model.
Grok Bot, the big model, writes the angles. Drex makes the thousands of small calls in between, which is where the cost was.
The prompt
Every day at [6am], open my X lists [list 1, list 2,
list 3], search for [niche terms], and check trending.
Pull every post from the last [3 hours] with its text,
author, likes, reposts, quotes and minutes since posted.
Send each to Drex: "worth a QT for [me]?" with my niche:
[AI, tools, launches]. Favor early velocity, room for a
real take, under [15] QTs already, and safe accounts.
Keep anything over [0.8].
And that's it, that's scan:
Look at thousands of posts
One cheap decision per post
Keep the few worth your name
Now the shortlist.
step 2: shortlist and ideas
The prompt
From today's scan, send me the top [5] as one DM to
[@me]. For each: the link, the score, why it scored high,
and one angle: what to react to and where there's room
for a take. Don't write the tweet. I'll write it.
What you get back looks like:
1. VC firm chart: most people still don't pay for AI   0.94
   why: 600 reposts in 25 min, 9 QTs so far, you talk
   about AI adoption every week
   angle: everyone's reacting to the number. React to
   how far ahead daily agent users already are.

2. Airline reveals new cabin                           0.89
   why: huge general audience, travel is a proven
   winner for you, nobody's added a real take yet
   angle: everyone's posting the seat. Say why it's the
   best deal in travel and nobody books it.

3. Big founder says software moats are gone            0.86
   why: early, polarizing, you have a strong opinion
   angle: agree, then say what the new moat is
   ...
I pick the ones I have a take on, write each in a minute, and post them myself while the original is still climbing.
step 3: post and learn
The check before posting
Before anything goes out, Drex gets the original post, my last 200 QTs and two questions: have I already quote tweeted this? Is this account safe to be next to?
have I already QT'd this?   go 0.06   ask me 0.94   holding
I learned that one the hard way. More below.
Timing
When I send you a QT, run it through Drex and tell me if the
original is still climbing. If it is, I post within [10 minutes].
If it's slowing down, tell me to skip it.
Learning
[24 hours] after each QT, log impressions, replies and
reposts next to the score it got in [my Notion table].
Every [Sunday], tell me which signals predicted my best
QTs and adjust the scan.
What you get back looks like:
This week: 35 QTs, 1.2M impressions.
Best signal: early velocity + under 15 QTs.
Worst: posts that already had 50+ QTs.
Adjusting: cut QT ceiling from 40 to 20.
And that's it, that's post and learn:
Check before posting
Post while it's climbing
Feed the results back
what I've learned quote tweeting every day
Early beats clever. A decent take in the first 30 minutes beats a great take 3 hours later.
A take beats a summary. "This is huge" does nothing. Say what it means for someone.
Your best QTs are in your niche. AI and tools carry my account. When Anthropic announced its compute deal with SpaceX, I put 220k GPUs next to the 25k that trained GPT-4. 300k.
James Camp ,
@JamesonCamp
·
May 6
Elon has spent an OBSCENE amount of money and time building the largest AI training cluster to beat Anthropic and OpenAI

and all of a sudden he just gave access to a direct competitor

220k GPUs. For context GPT-4 trained on like 25k H100s

Anthropic gets 8x what trained GPT-4 +
Show more
Quote
Claude
@claudeai
·
May 6
We’ve agreed to a partnership with @SpaceX that will substantially increase our compute capacity.

This, along with our other recent compute deals, means that we’ve been able to increase our usage limits for Claude Code and the Claude API.
134
33
1.5K
301K
When I go off niche, like travel, it only works with a strong opinion. That's how the premium economy one hit a million.
Saturated posts are dead. If 50 people already QT'd it, you're the 51st.
Never QT the same post twice. I once almost quote tweeted a post I'd already quote tweeted from my phone an hour earlier. That's exactly the check in step 3.
the checklist
Screenshot this one.
agent connected to X: lists, search, trending
3 to 4 lists of accounts in your niche
Drex key set in your agent
daily routine scheduled, results to a DM or Notion
every post sent to Drex as data: "worth a QT?"
keep only scores over 0.8
top 5 every morning, each with an angle
you write the QT and post it yourself
Drex check: already QT'd? safe account?
post while it's climbing
weekly review of what predicted your best QTs
5 a day. 30 days. Make every one count.
Your agents should do the work. You should only make the decisions.
