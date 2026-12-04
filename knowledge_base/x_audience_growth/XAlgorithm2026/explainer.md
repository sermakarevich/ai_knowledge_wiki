> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# X Algorithm 2026: Every Question Answered From the Source Code | Tereza Tizkova | Tereza Tizkova — In Plain Language
## What is this about?

This is a plain-language guide to how posts get picked for the X For You feed in 2026.

The core idea is simple: reach is not a prize for having many followers, likes, or impressions.

Those counts do not appear in the ranking formula at all.

Instead, every post gets a personal score for every viewer: how likely is this specific person to engage with this specific post?

The system predicts many kinds of engagement — reply, bookmark, like, report, and more — and adds them up into one number.

Posts with the highest numbers win the feed.

Two follow-up questions are answered in the same guide: does posting a lot hurt you, and do threads count as many posts?

## Why does it matter?

Because most advice about growing on X is backwards.

People chase likes, post at magic hours, or worry about follower counts.

None of those directly move the score.

What moves the score is starting conversations that the author keeps alive.

A single reply that gets an author reply-back is worth about 150 likes in ranking power.

A plain reply or a quote tweet is worth about 27 likes.

A bookmark or a long read is worth about 20 likes.

A plain repost without comment is worth only about 2 likes.

On the negative side, one mute, block, or "show less" wipes out roughly 148 likes, and one report wipes out roughly 738 likes.

So mattering means: write things people reply to, bookmark, and stick with — and reply back fast.

## How does it work?

Think of it as a prediction machine plus a scorecard.

Step 1: Predict.

For each viewer and each post, a neural network (a parallel MaskNet model) guesses probabilities between 0 and 1.

Example: "This developer has a 5% chance to reply, a 1% chance to reply and get an author reply, a 40% chance to like, and a 2% chance to bookmark."

A different viewer gets completely different numbers for the same post.

Step 2: Weight and add.

Each guess is multiplied by a fixed weight and summed:

score = sum(weight x probability)

The weights are set in config, not learned.

The worked example from the source makes this concrete:

(13.5 x 0.05) + (75 x 0.01) + (0.5 x 0.40) + (10 x 0.02) = 1.825.

Notice the tiny 1% chance of an author-replied reply contributes 0.75, while the huge 40% chance of a like contributes only 0.20.

Small high-weight signals beat big low-weight signals.

Step 3: Speed up or fade out.

The system watches the last 30 minutes closely.

Lots of replies, reposts, and likes in 30 minutes pushes the score up, which brings more viewers, which brings more engagement.

That is the velocity loop: fast start leads to wider spread.

At the same time, posts get older and fade.

The realtime index covers roughly the last 7 days, but meaningful push is mostly gone within about a day.

Posting when repliers are asleep wastes the 30-minute window.

Step 4: Avoid crowding yourself out.

If several of your posts land in the same feed batch, each extra one is halved: the first keeps 100%, the second drops to 50%, the third to 25%, and it stays at 25% after that.

So a fourth post needs about 4x the engagement to rank equally.

Posts 15–20 minutes apart almost always compete; posts 4+ hours apart usually do not.

Step 5: Threads get special treatment.

A thread counts as one content unit, not many posts.

You can post thread tweets back-to-back without them penalizing each other.

The catch: if later tweets flop compared to the first, the whole thread can be pulled down.

So put the best value in the first 2–3 tweets, and make each one strong enough to earn replies on its own.

## Where can this be used?

For everyday posting: post only when you can stay and reply for 30–60 minutes afterward.

That captures both the velocity window and the big +75 author-reply bonus.

For timing: forget "morning vs. evening" rules.

Ask instead: when are the people who reply to me scrolling?

For volume: 3–4 posts a day is fine as a mix — one substantial post plus a few replies and takes.

Do not drop 3–4 big announcements on the same day; they eat each other.

For format choice: prefer a quote tweet with your take over a plain repost.

At equal odds, the quote tweet carries about 13x more ranking impact because it creates a new place to reply and discuss.

For threads: use them for connected ideas, front-load the value, and never bury the payoff in tweet 7.

## Conclusions & takeaways

Reach is earned per viewer, per post, from predicted conversation — not from follower or like totals.

Conversation-creating signals outweigh passive signals by 20x to 150x.

Speed matters: the first 30–60 minutes decide whether a post compounds or fades.

Volume self-cannibalizes through halving, so space posts and mix heavy and light ones.

Threads escape the volume penalty but live or die on their opening tweets.

And negatives are brutal: avoid anything that earns mutes, blocks, or reports.

Write to be replied to, bookmarked, and stayed with — then reply back quickly.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Heavy ranker | The main scoring step that ranks candidate posts for your For You feed. |
| Predicted probability | The system's guess (0 to 1) that you will do something, like reply or bookmark. |
| Weight | A fixed multiplier that says how much each action is worth; replies weigh far more than likes. |
| Score | The final number: all weights times probabilities added up; higher wins. |
| MaskNet | The type of neural network used to make the per-viewer predictions. |
| Velocity window | The roughly 30-minute period after posting when fast engagement boosts spread. |
| Time decay | The fade applied as a post ages; old posts score lower even with good engagement. |
| Author-diversity decay | The halving rule (100 to 50 to 25) for multiple posts from the same author in one batch. |
| Earlybird | The realtime index of recent posts (about the last 7 days) that feeds ranking. |
| Quote tweet vs. repost | A repost shares as-is (low weight); a quote tweet adds your comment and acts like a reply (high weight). |
