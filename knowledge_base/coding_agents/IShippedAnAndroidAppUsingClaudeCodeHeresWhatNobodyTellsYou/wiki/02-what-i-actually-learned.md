> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# What I Actually Learned
**In one sentence:** AI-assisted development does not make shipping trivial — it makes features cheap while integration stays expensive, moving the bottleneck from typing to judgment and rewarding faster learning and bolder attempts.
## Key points
- Features are cheap now while integration is still expensive: code was rarely the obstacle; the obstacles were OAuth, certificates, store policies, and SDK migrations at seams with systems the author did not control.
- The bottleneck moved from writing to deciding: the real job became steering — choosing native sign-in over browser OAuth, risking the SDK upgrade, and fixing the 16 KB issue properly instead of taking the grace period.
- AI makes you braver because the cost of trying drops close to zero: the author attempted a major framework version upgrade and binary-level debugging that would previously have been avoided, deferred, or paid for.
- AI does not remove the need to understand the stack: every fix made sense in hindsight, but following the reasoning was required to make good decisions, so it rewards learning faster rather than stopping learning.
- Keystore discipline is eternal: if you lose the key you signed the app with, you can never update it on the Play Store again, so write down the keystore password.
- The project tally was 1 framework major-version upgrade (Expo 51 → 53, React Native 0.74 → 0.79), ~5 distinct OAuth errors, 3 SSL/certificate battles (npm, Expo, Gradle), 20 native libraries audited to find 1 misalignment, 3 bundle versions before a clean upload, and 0 backend servers.
- The conclusion reframes effort: less time on syntax and boilerplate, more time on architecture, judgment, and hard integration problems — a tireless collaborator that lets a solo builder punch above their weight while still having to steer every step.
---
## What I Actually Learned
**Covers:** Five honest takeaways

Five honest takeaways, for anyone considering this path:

1. Features are cheap now. Integration is still expensive. As stated verbatim: "The code itself was rarely the obstacle. The obstacles were OAuth, certificates, store policies, and SDK migrations — the seams where my app met systems I didn't control."
2. The bottleneck moved from writing to deciding. Verbatim: "My real job became steering: choosing native sign-in over browser OAuth, deciding to risk the SDK upgrade, choosing to fix the 16 KB issue properly instead of taking the grace period. The judgment calls were mine. The typing was shared."
3. AI makes you braver. Verbatim: "I attempted a major framework version upgrade and binary-level debugging — things I would previously have avoided, deferred, or paid someone to do — because the cost of trying dropped close to zero."
4. It does not remove the need to understand your stack. Verbatim: "Every fix made sense in hindsight, but I had to follow the reasoning to make good decisions. AI didn't let me stop learning. It rewarded me for learning faster."
5. Write down your keystore password. Verbatim: "Some lessons are eternal. If you lose the key you signed your app with, you can never update it on the Play Store again."

## By the Numbers
**Covers:** By-the-numbers summary

| Item | Exact value from chunk |
|---|---|
| Framework major-version upgrade | 1 (Expo 51 → 53, React Native 0.74 → 0.79) |
| Distinct OAuth errors conquered | ~5 |
| SSL/certificate battles | 3 (npm, Expo, Gradle) |
| Native libraries audited at binary level to find 1 misalignment | 20 |
| App bundle versions before a clean upload | 3 |
| Backend servers — privacy-first by design | 0 |

## The Real Conclusion
**Covers:** Conclusion and next-app outlook

The promise is reframed verbatim: "The promise of AI-assisted development isn't that it makes building software trivial. It doesn't. Google's OAuth is still labyrinthine. Antivirus software still breaks your toolchain. The Play Store still enforces requirements that have nothing to do with whether your app is any good."

What changes is effort allocation: "Less time stuck on syntax and boilerplate. More time on architecture, judgment, and the genuinely hard integration problems — the ones that were always the real work, now finally given the spotlight."

Outcome and outlook verbatim: "I went into this expecting an AI to write my app. What I got was something more useful: a tireless collaborator that let me punch above my weight, attempt harder things, and ship something I'm proud of — while still having to understand every step to steer it well." The app is submitted and waiting for Google Play approval; the next one will be faster.

**Covers:** Covers the five takeaways, by-the-numbers summary, and conclusion: integration over features, deciding over typing, and steering AI while learning the stack.
