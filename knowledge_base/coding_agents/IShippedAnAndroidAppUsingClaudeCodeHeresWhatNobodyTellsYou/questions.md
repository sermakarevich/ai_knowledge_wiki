---
type: Retrieval Prompts
last_reviewed: null
review_count: 0
---
> [[index|Wiki]] | [[summary|Summary]] | [[digest|Digest]]
# Retrieval Practice: Source: https://medium.com/@srinivas.patibanda/i-shipped-an-android-app-using-claude-code-heres-what-nobody-tells-you-2ecd57fecfb7
### Q1. What is QwikScanner and what stack does it use?
> [!tip]- Answer
> QwikScanner is a privacy-first document scanner with real-time edge detection, on-device OCR via Google ML Kit, Google Drive sync with narrowest permission scope, and full-text search over OCR text with no subscription. Its stack is React Native + Expo with SQLite for local storage and Zustand for state management. See [[wiki/01-i-shipped-an-android-app-using-claude-code-here|I Shipped an Android App Using Claude Code. Here's What Nobody Tells You.]]
### Q2. Why did browser-based OAuth with expo-auth-session fail, and what fixed it?
> [!tip]- Answer
> Browser-based OAuth failed conceptually because its custom URL scheme return clashes with Google Android OAuth client validation, so tweaking redirect URIs could not fix the 400 and authorization errors. Switching to native Google Sign-In via @react-native-google-signin/google-signin removed the browser round-trip and solved three of four errors. The remaining DEVELOPER_ERROR was a SHA-1 fingerprint mismatch requiring the app signing certificate fingerprint to be registered in Google Cloud Console. See [[wiki/01-i-shipped-an-android-app-using-claude-code-here|I Shipped an Android App Using Claude Code. Here's What Nobody Tells You.]]
### Q3. How did Norton Antivirus break the toolchain, and how was it fixed?
> [!tip]- Answer
> Norton Web Shield silently intercepted HTTPS and re-signed it with its own root certificate, causing npm, Expo CLI, and Gradle failures like unable to verify the first certificate and PKIX path building failed. The fix was extracting Norton's root certificate, importing it into the JVM truststore used by Gradle, and disabling strict SSL for the npm/Node session. The lesson is that hard problems can live between the machine and the internet, invisible in tutorials. See [[wiki/01-i-shipped-an-android-app-using-claude-code-here|I Shipped an Android App Using Claude Code. Here's What Nobody Tells You.]]
### Q4. What forced the Expo SDK 51 to 53 upgrade, and what fallout followed?
> [!tip]- Answer
> Play Console required targeting API level 35 instead of 34 plus 16 KB memory page-size support, forcing an upgrade from Expo SDK 51 to 53 with React Native 0.74 to 0.79 and React 18 to 19. Fallout included a peer-dependency conflict, wiped release signing configuration, a missing expo-asset native module, and a runtime SQLite NativeDatabase.prepareAsync crash. The SQLite crash was a race where two simultaneous getDb calls both saw null and opened the database twice, fixed by caching the opening promise instead of the resolved value. See [[wiki/01-i-shipped-an-android-app-using-claude-code-here|I Shipped an Android App Using Claude Code. Here's What Nobody Tells You.]]
### Q5. How was the single misaligned native library behind the 16 KB rejection found and fixed?
> [!tip]- Answer
> The author extracted the bundle as ZIP, pulled all twenty native .so libraries, and parsed ELF headers for alignment, finding nineteen at 16384 and only libmlkit_google_ocr_pipeline.so at 4096. The culprit was outdated ML Kit 16.0.0 pinned by a dependency, fixed with a single line forcing ML Kit 16.0.1 followed by rebuild and re-verification of all twenty libraries. Rejecting the temporary grace period enabled fixing the root cause properly. See [[wiki/01-i-shipped-an-android-app-using-claude-code-here|I Shipped an Android App Using Claude Code. Here's What Nobody Tells You.]]
### Q6. What does features are cheap, integration is expensive mean in this account?
> [!tip]- Answer
> Plain-English feature requests like on-device OCR, three-slide onboarding, and OCR-text search often worked in a single pass, so code itself was rarely the obstacle. The obstacles were OAuth, certificates, store policies, and SDK migrations at seams with systems the author did not control. The bottleneck therefore moved from writing to deciding, with steering choices like native sign-in, risking the SDK upgrade, and fixing 16 KB properly. See [[wiki/02-what-i-actually-learned|What I Actually Learned]]
### Q7. Should a solo builder risk a major SDK upgrade to fix a store rejection at the root cause rather than take a grace period or workaround?
> [!tip]- Answer
> Yes, when the workaround is temporary debt that will block future updates and the cost of trying is low with AI assistance, fixing the root cause is preferred as the author did for the 16 KB library. The judgment still requires understanding the stack to weigh regression risk, signing and dependency fallout, and release timing. This reflects the takeaways that AI makes you braver and rewards faster learning while leaving judgment calls to the builder. See [[wiki/02-what-i-actually-learned|What I Actually Learned]]
