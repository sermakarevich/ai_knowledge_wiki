> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Source: https://medium.com/@srinivas.patibanda/i-shipped-an-android-app-using-claude-code-heres-what-nobody-tells-you-2ecd57fecfb7 — In Plain Language

## What is this about?

This is the story of one developer building and shipping a real Android app with an AI coding assistant.

The app is called QwikScanner. Point your phone at a paper document and it finds the edges, crops it, saves a clean scan, reads the text in the image, and backs everything up to Google Drive. There is no subscription and no server: everything runs on the phone.

Writing the app's features with plain-English requests felt like magic. "Add on-device text reading." "Build a three-slide welcome tour." "Let search look inside the scanned text." Each one mostly worked on the first try.

Shipping the app — getting it past logins, certificates, antivirus software, and the Play Store — was still hard. The core idea:

> Writing features is now the easy part. The hard part is the connective tissue where your app meets other people's systems.

Those outside systems did not care that an AI helped write the code.

## Why does it matter?

It corrects the hype around AI coding tools.

Many demos show an AI writing a screen or a button in seconds and imply the whole job is now trivial. This story shows the split: typing code got cheap, but delivery stayed expensive.

The expensive parts were all at the boundaries:

- proving your app's identity to Google's login system,
- proving your tools can be trusted on your own machine,
- meeting the Play Store's rules on permissions, system versions, and memory,
- surviving a forced framework upgrade and the bugs it exposed.

That matters to anyone planning an AI-built product. Budget most of your time not for "build me a scanner" but for "make login, signing, uploads, and store approval actually work." The bottleneck moved from writing code to making judgment calls.

## How does it work?

The journey came in six stages.

**1. The magic phase.** The developer described features in everyday language and the assistant produced working code. No manual on chart libraries, no boilerplate wrestling. The basic app came together fast.

**2. Login trouble.** The first login approach sent users to a web page and returned them to the app through a custom address. Google's Android login checks rejected that pattern again and again: mismatched return addresses, invalid requests, blocked access. The fix was to stop tweaking settings and change strategy: use the phone's built-in Google sign-in instead of a browser round-trip. That cleared three of four errors. The last error meant the app's fingerprint did not match the fingerprint registered with Google, so the developer registered the correct signing fingerprint.

**3. The computer fought back.** Suddenly every download and build tool failed with certificate errors. The cause was antivirus software quietly intercepting web traffic and re-signing it with its own certificate. The fix was to teach the build tools to trust that certificate and loosen one strict check for downloads.

**4. The store said no.** The Play Store rejected the upload four ways: the bundle was uploaded but never attached to a release, unused permissions had sneaked in from a library, the app targeted an older Android version than now required, and it lacked support for newer 16 KB memory pages. The version rule forced a big upgrade of the whole framework, which broke dependencies, wiped signing settings, left out a required module, and exposed a hidden crash bug.

**5. The hidden crash.** After the upgrade, scanning crashed on a fresh install. Two parts of the app asked for the database at almost the same moment, both saw "not open yet," both tried to open it, and the second open corrupted the first. The fix: share one opening task instead of sharing only the finished result, so latecomers wait for the same job rather than starting a second one.

**6. The detective story.** Even after the upgrade, the store still flagged 16 KB support. Rather than accept a temporary pass, the developer unzipped the app, checked all twenty built-in native libraries, and found exactly one that was aligned the old way. It came from an outdated text-reading component. Forcing the newer fixed version and re-checking all twenty libraries cleared the error.

Final tally: one major framework upgrade, about five login errors, three certificate battles, twenty libraries checked to find one culprit, three upload attempts, zero servers.

## Where can this be used?

- **Solo builders shipping a phone app.** Expect AI to carry feature work while you carry logins, signing keys, store forms, and upgrades.
- **Teams adopting AI coding tools.** Plan reviews and schedules around integration points, not screen-building speed.
- **Anyone adding Google login or cloud backup.** Choose the phone's native sign-in path early and register every signing fingerprint you use.
- **Anyone on locked-down machines.** If builds fail with certificate errors, check antivirus, proxies, and corporate filters before blaming your code.
- **Anyone facing a forced upgrade.** Snapshot signing settings first, expect missing modules and stricter libraries, and re-test fresh installs.
- **Anyone debugging store rejections.** Treat permission warnings, system-version rules, and native-library alignment as first-class work, not paperwork.

## Conclusions & takeaways

1. Features are cheap now; integration is still expensive. The code was rarely the blocker. Logins, certificates, store policies, and migrations were.
2. The job moved from writing to deciding. The human chose the login strategy, risked the upgrade, and fixed the root cause instead of taking the temporary pass.
3. AI makes you braver. A major upgrade and binary-level debugging felt attemptable because retrying cost almost nothing.
4. You still must understand the stack. Every fix made sense afterward, but only because the developer followed the reasoning well enough to steer.
5. Guard your signing key. Lose the key you signed the app with and you can never update that app in the store again. Write down the password.
6. The payoff is leverage, not autopilot. Less time on boilerplate, more time on architecture and genuinely hard problems — a tireless collaborator that lets one person punch above their weight while steering every step.

## Jargon decoder

| Term | What it means in plain language |
|---|---|
| Claude Code | An AI assistant that writes and edits code from plain-English instructions |
| React Native + Expo | A toolkit for building phone apps with web-style code instead of writing separate Android and iPhone code |
| On-device OCR | Reading text inside a photo entirely on the phone, with no internet or fees |
| OAuth / Google Sign-In | The standard "sign in with Google" handshake that proves who your app and user are |
| Redirect URI / custom scheme | The return address the login page uses to send the user back to your app |
| SHA-1 fingerprint | A short ID for your app's signing certificate that Google uses to recognize your app |
| Keystore | The locked file holding your app's signing key; lose it and you lose update rights |
| Certificate / truststore | Digital ID papers that prove a connection is genuine; tools keep a list of papers they trust |
| API level | The Android version your app promises to support; stores require a recent one |
| 16 KB page support | A newer Android memory rule; every built-in native piece must declare it fits |
| Native library (.so / ELF) | A pre-built speed-critical component packed inside the app bundle |
| Race condition | A bug where two tasks run at once and trip over each other because timing changed |
