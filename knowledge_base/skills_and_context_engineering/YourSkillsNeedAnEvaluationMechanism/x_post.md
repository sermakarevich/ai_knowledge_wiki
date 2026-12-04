> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Your skills need an evaluation mechanism — Expo blog — X post
## Post
Interesting read on skills from Expo, the phone-app team: skills need tests like code.
Real tasks test if skills get found and used.
Fix was expo-overview, an entrypoint, not better wording: use 10% to 55%, recall 2% to 18%, small test.
Do yours get found?
https://expo.dev/blog/your-skills-need-an-evaluation-mechanism
## Long version
Interesting read on skills from Expo, the phone-app team: skills need tests like code.
They built a test setup wired into pull requests that gives agents real app tasks and checks if the skill was found, if the advice was used, and if the app works.
Early runs: apps looked fine while expected skills were almost never loaded, visible only in traces.
Better names and descriptions did not fix discovery. Fix was expo-overview, one entrypoint mapping goals to skills: skill use 10% to 55%, recall, the share of expected skills used, 2% to 18% on 10 tasks x 3 runs, one model. Later needs still get missed.
Small test, clean catalog; in crowded ones titles and first words carry weight.
Are you measuring if your skills get found, or only if they work when called?
https://expo.dev/blog/your-skills-need-an-evaluation-mechanism
## Reply
Expo blog, 2026
## Media
none
## Why this angle
The source's core idea is that skills need tests like code, carried by the post's line "skills need tests like code" with real tasks checking if skills get found and used.
The take chosen is that discovery is an architecture problem, not a wording problem: description tuning "did not get us far enough" while one expo-overview entrypoint moved use 10% to 55%, picked over truncation and app-score detail because it is the measured change.
The evidence kept is the 10%-to-55% move plus recall 2%-to-18% with the small-test caveat, since recall stalling at 18% is what keeps the claim honest.
