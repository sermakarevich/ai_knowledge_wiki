> [[index|Wiki]] | [[summary|Summary]]
# Source: https://medium.com/@srinivas.patibanda/i-shipped-an-android-app-using-claude-code-heres-what-nobody-tells-you-2ecd57fecfb7 — Digest
## 1. [[wiki/01-i-shipped-an-android-app-using-claude-code-here|I Shipped an Android App Using Claude Code. Here's What Nobody Tells You.]]
**In one sentence:** Building QwikScanner with Claude Code made feature implementation feel like magic, while shipping was still hard in the integration points where the app meets other systems — OAuth, machine certificates, Play Console rules, framework upgrades, and native-library alignment.
## Key points
- QwikScanner is a privacy-first document scanner with real-time edge detection, on-device OCR via Google ML Kit, Google Drive sync with narrowest permission scope, and full-text search over OCR text — no subscription.
- Stack is React Native + Expo, SQLite for local storage, and Zustand for state management — described as everything free and privacy-respecting.
- Thesis: plain-English feature requests ("Add on-device OCR", "three-slide onboarding", "sort/filter + search inside OCR text") often worked in a single pass, so writing features became the easy part and connective tissue became the hard part.
- Browser-based OAuth with expo-auth-session failed conceptually because its custom URL scheme clashes with Google Android OAuth client validation; switching to native `@react-native-google-signin/google-signin` fixed three of four auth errors.
- The remaining `DEVELOPER_ERROR` was a SHA-1 fingerprint mismatch between the app signing certificate/debug keystore and the Google Cloud Console OAuth client registration.
- Norton Antivirus "Web Shield" MITM re-signing broke npm, Expo CLI, and Gradle with SSL errors until Norton's root certificate was imported into Gradle's JVM truststore and strict SSL was disabled for the npm/Node session.
- Play Console required API level 35 (app targeted 34) plus 16 KB memory page-size support, forcing an Expo SDK 51 → 53 upgrade (React Native 0.74 → 0.79, React 18 → 19) that caused peer-dependency, signing-config wipe, missing `expo-asset`, and a runtime SQLite race condition.
- The 16 KB failure was traced to exactly 1 of 20 native `.so` libraries — `libmlkit_google_ocr_pipeline.so` aligned to 4096 instead of 16384 from ML Kit 16.0.0 — fixed by forcing ML Kit 16.0.1 and re-verifying all 20 libraries.
## 2. [[wiki/02-what-i-actually-learned|What I Actually Learned]]
**In one sentence:** AI-assisted development does not make shipping trivial — it makes features cheap while integration stays expensive, moving the bottleneck from typing to judgment and rewarding faster learning and bolder attempts.
## Key points
- Features are cheap now while integration is still expensive: code was rarely the obstacle; the obstacles were OAuth, certificates, store policies, and SDK migrations at seams with systems the author did not control.
- The bottleneck moved from writing to deciding: the real job became steering — choosing native sign-in over browser OAuth, risking the SDK upgrade, and fixing the 16 KB issue properly instead of taking the grace period.
- AI makes you braver because the cost of trying drops close to zero: the author attempted a major framework version upgrade and binary-level debugging that would previously have been avoided, deferred, or paid for.
- AI does not remove the need to understand the stack: every fix made sense in hindsight, but following the reasoning was required to make good decisions, so it rewards learning faster rather than stopping learning.
- Keystore discipline is eternal: if you lose the key you signed the app with, you can never update it on the Play Store again, so write down the keystore password.
- The project tally was 1 framework major-version upgrade (Expo 51 → 53, React Native 0.74 → 0.79), ~5 distinct OAuth errors, 3 SSL/certificate battles (npm, Expo, Gradle), 20 native libraries audited to find 1 misalignment, 3 bundle versions before a clean upload, and 0 backend servers.
- The conclusion reframes effort: less time on syntax and boilerplate, more time on architecture, judgment, and hard integration problems — a tireless collaborator that lets a solo builder punch above their weight while still having to steer every step.
## The argument in five moves
1. Plain-English feature work on QwikScanner feels magical, with OCR, onboarding, and search landing in a single pass.
2. Shipping stalls where the app meets outside systems, starting with Google OAuth forcing a retreat from browser flow to native sign-in plus SHA-1 registration.
3. The machine itself blocks progress when antivirus MITM re-signing breaks npm, Expo, and Gradle until truststores are fixed.
4. Store rules force a risky Expo 51 → 53 upgrade that surfaces signing, dependency, and SQLite race-condition fallout plus a 16 KB native-library hunt ending at ML Kit 16.0.1.
5. The lesson is that features are cheap and integration is expensive, so the bottleneck moves from typing to steering decisions.
6. AI therefore rewards braver attempts and faster learning while still demanding stack understanding, keystore discipline, and judgment on every step.
