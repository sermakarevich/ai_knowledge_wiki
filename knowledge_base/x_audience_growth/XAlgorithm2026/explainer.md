> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# The X Algorithm in 2026: What xAI Just Open-Sourced, and How to Actually Grow on X | Postory — In Plain Language

## What is this about?

In plain terms, this is a guide to how posts get picked for your X feed in 2026.

In May 2026, xAI published a large chunk of the code behind the For You feed.
That code shows one smart system now decides what you see, instead of many
hand-tuned rules like in the older 2023 version.

Think of it like this: every time you open X, the system gathers hundreds
of possible posts, then asks one question about each one — "what is this
person likely to do with it?" It guesses the odds of about 15 actions:
follow the author, reply, repost, like, share, click the profile, open
the photo, watch the video, ignore it, block it, and so on.

Each guess gets a score. Strong actions count more than weak ones.
The posts with the highest total score win a place in your feed.

The same release also added automatic quality and safety checks.
Every post passes through filters that judge whether it looks like
a strong original post, spam, or something unsafe — before it can spread.

## Why does it matter?

It matters because the rules for growing on X have changed, and old
advice can now hurt you.

Not all engagement is equal anymore. A follow from the feed counts
far more than a like. A thoughtful reply the author responds to counts
far more than a dozen quick likes. Likes alone sit near the bottom.

Small accounts face a steeper climb by design. If you have fewer than
1,000 followers, your replies get extra spam screening, and you miss
out on a badge that shows "people you follow replied to this."
That gap is built into the system, not bad luck.

Old tricks from 2023 mostly stop working: posting five times in one hour,
spamming short replies everywhere, joining like-for-like pods, reposting
your own post all day, chasing likes, or avoiding links out of fear.
Each of those hits a specific filter or simply gets ignored now.

If you create content, run a brand, or just want your posts seen, you need
the new playbook: fewer but better posts, real conversations, and content
that earns follows and shares — not just taps on the heart.

## How does it work?

Imagine the feed as a contest in four steps.

Step 1: Gather candidates. The system pulls recent posts from people you
follow, plus posts from outside your circle that look similar to things
you liked before.

Step 2: Predict what you will do. One prediction model gives each post
about 15 probabilities — how likely you are to follow, reply, repost,
share by message, copy the link, click the profile, watch the video,
like it, or mark it as not interesting, block, or report.

Step 3: Add up the score. Each probability is multiplied by its importance
and added together. Following the author counts the most because it is
rare. Replies, reposts, shares, and profile clicks sit in the middle.
Likes count the least among the positive signals. Predicted complaints
subtract from the score.

Step 4: Apply gates and penalties. Even a high-scoring post can be held
back. Very short videos earn nothing on the video-quality signal. Posts
judged low-quality by the "banger" screen fall away. Unsafe posts are
dropped quietly or kept only among followers. New posts start under a
"prove you are safe" hold for the first few minutes. If one author already
appears in your session, their next posts are pushed down sharply.
Out-of-network posts get a small handicap.

Two details matter a lot. Replies are judged on a 0-to-3 quality scale —
short "this" or emoji-only replies score near zero, while replies the
author likes or answers score high. And everyone only sees a post once:
a filter remembers who already saw it, so reposting the same thing for
hours reaches almost nobody new.

One caution: the published code shows the order of importance, but not
the exact numbers. Viral claims like "one reply equals 150 likes" are
outside estimates, not official values from the release.

## Where can this be used?

For everyday posters: post 3 to 5 solid posts a day, spread out across
the day instead of all at once. Answer replies on your own posts in the
first hour, because your engagement lifts those replies.

For small accounts trying to grow: leave 5 to 10 thoughtful replies a day
on bigger accounts in your topic. Add something useful so the author is
likely to respond. Avoid mass drive-by replies — they trigger the extra
screen for accounts under 1,000 followers.

For video makers: publish at least one video a week that is long enough
to count for the quality-view signal. Very short clips earn zero there,
so do not cut everything down to a few seconds.

For brands and creators: treat your bio as part of the post. A clear,
specific bio turns curiosity clicks into follows, and follows are the
top signal. Track follows, replies, message shares, link copies, and
profile clicks — not likes.

For everyone: you can include links without fear. The code has no
automatic link penalty, and clicks count as a positive. If a link post
flops, the post itself likely did not earn attention.

What not to do anywhere: do not burst-post, do not run pods, do not
spam replies, and do not repost yourself within hours expecting new reach.

## Conclusions & takeaways

The 2026 feed rewards depth over volume.

Post less often, but make each post worth following for. Start real
conversations that earn replies, reposts, shares, and profile visits.
Make your bio and pinned post turn visitors into followers.

If you are small, patience plus quality beats shortcuts. A few strong
replies that get noticed beat fifty throwaway ones that get flagged.

Stop measuring success in likes. Likes are the weakest cheer. Follows,
author-answered replies, shares, and clicks are what actually move
a post up the ranking.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| For You feed | The main X feed that mixes posts from people you follow with suggested posts |
| Ranker / Phoenix Ranker | The prediction system that scores each post by what you will likely do with it |
| Engagement signal | Any action you might take — follow, reply, share, click, like, block — used as a clue |
| Follow-from-feed | When someone follows you right from seeing your post; the strongest positive clue |
| Author-engaged reply | A reply the post author likes or answers; counts much more than an ignored reply |
| Banger screen | An automatic quality check that scores each post 0 to 1; below 0.4 it is treated as filler |
| Video Quality View (VQV) | Credit for a video view, only given if the video is longer than a minimum length |
| Spam screen / VLM screen | An automatic check that looks at posts and replies for spam, with stricter review under 1,000 followers |
| Safety hold / MediumRisk | A temporary caution label every new post starts with until it is cleared as safe |
| Diversity decay | A rule that pushes down an author's second and third posts in the same session |
