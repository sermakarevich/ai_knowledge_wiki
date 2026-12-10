[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# I Shipped an Android App Using Claude Code. Here's What Nobody Tells You.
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
---
## The App
**Covers:** QwikScanner product definition and stack

QwikScanner: point phone at document → detects edges, crops, saves clean scan.

| Capability | Mechanism in chunk |
|---|---|
| On-device OCR | Google ML Kit, entirely on phone; no internet, no API costs, no data leaving device |
| Google Drive sync | Backs up scans to app-created Drive folder using narrowest possible permission scope |
| Full-text search | Find by words inside scan, not just title |
| Motivation | Cleaner and leaner than store alternatives; no feature overload and no monthly recurring subscription fee |
| Stack | React Native + Expo, SQLite for local storage, Zustand for state management |

> "Just Scan. Extract and Sync to Google Drive — Turn your Android phone into a pocket document scanner with real-time edge detection, on-device OCR, and automatic Google Drive backup — no subscription needed."

## Act I: When It Feels Like Magic
**Covers:** Feature-writing phase and thesis

- Described features in plain English and they materialized as working code, often in a single pass: "Add on-device OCR", "Build a three-slide onboarding flow", "Add sort and filter to the home screen, and make search look inside the OCR text."
- Traditional bottleneck — "how do I actually implement this?" — largely dissolved; no reading charting-library docs or fighting state-management boilerplate.
- Thesis quote:

> "Writing features is now the easy part. The hard part is the connective tissue — the integration points where your app meets other people's systems."

- Corollary: "those systems do not care that you have an AI assistant."

## Act II: OAuth, or How Google Tested My Resolve
**Covers:** Google Sign-In / Drive OAuth errors and fixes

Collected auth errors:

| Error |
|---|
| Error 400: redirect_uri_mismatch |
| Error 400: invalid_request |
| Access blocked: Authorization Error |
| DEVELOPER_ERROR |

| Step | Detail from chunk |
|---|---|
| Starting approach | Browser-based OAuth flow via `expo-auth-session`, sending users to web page then returning via custom URL scheme |
| Root cause | Google Android OAuth client validation fundamentally clashes with that custom-scheme return; mismatch was conceptual, not configurational, so tweaking redirect URIs could not fix it |
| Fix | Strategic retreat: rip out browser flow, switch to native Google Sign-In (`@react-native-google-signin/google-signin`) using Android system-level authentication — no browser, no redirect URIs, no mismatch |
| Result | Solved three of four errors |
| Last error | `DEVELOPER_ERROR` = SHA-1 fingerprint mismatch; Google ties OAuth client to app signing certificate, requiring SHA-1 from debug keystore to be registered in Google Cloud Console |

Takeaway from chunk: AI does not make platform bureaucracy disappear; Google OAuth setup is irreducibly fiddly, but the diagnostic loop gained direction versus reading fifteen stale Stack Overflow threads.

## Act III: The Call Was Coming From Inside the House
**Covers:** Machine-local SSL/certificate failures from antivirus

- Symptom: everything failed with SSL certificate errors in tooling, not the app: `npm install`, Expo CLI, Gradle.
- Exact cryptic errors:

```
unable to verify the first certificate
PKIX path building failed: unable to find valid
certification path to requested target
```

| Cause | Fix from chunk |
|---|---|
| Norton Antivirus "Web Shield" silently intercepting every HTTPS connection and re-signing with its own root certificate | Extracted Norton's root certificate from live connection, imported into Java truststore used by Gradle's JVM, pointed Gradle at it permanently; disabled strict SSL for npm/Node for the session |

Takeaway from chunk: hardest problems can live between machine and internet — proxies, certificates, antivirus, corporate policies — invisible in tutorials and able to eat an afternoon.

## Act IV: The Play Console Gauntlet
**Covers:** Release-bundle upload, permissions, API/upgrade problems

| Play Console problem | Detail from chunk |
|---|---|
| Problem 1: "Inactive" status | Uploading a bundle is not publishing; must attach it to a release |
| Problem 2: Undeclared permissions | Play flagged `READ_MEDIA_VIDEO` and `RECORD_AUDIO` that the app does not use; a dependency auto-injected them, stripped with manifest merge rules |
| Problem 3: API level | "Your app must target at least API level 35." App targeted 34 |
| Problem 4: 16 KB pages | "Your app does not support 16 KB memory page sizes," a new Android requirement for newer hardware |

Forced upgrade:

| From | To |
|---|---|
| Expo SDK 51 | Expo SDK 53 |
| React Native 0.74 | React Native 0.79 |
| React 18 | React 19 |

Upgrade fallout from chunk:

- Peer-dependency conflict during install, resolved with legacy peer deps.
- Regenerating native Android project wiped release signing configuration; snapshot taken beforehand turned disaster into five-minute restore.
- Native module `expo-asset` now required but missing, surfacing only at build time.
- Worst kind: built fine but crashed at runtime — see Act V.

## Act V: The Race Condition
**Covers:** Post-upgrade SQLite `NativeDatabase.prepareAsync` crash and promise-caching fix

Crash on scan after clean install:

```
Call to function 'NativeDatabase.prepareAsync' has been
rejected. → Caused by: java.lang.NullPointerException
```

Latent race exposed because the new SQLite library version was stricter:

```js
let _db = null;

export async function getDb() {
  if (_db) return _db;
  _db = await SQLite.openDatabaseAsync('qwikscanner.db');
  return _db;
}
```

Mechanism from chunk: `if (_db) return _db` passes only after `await` completes; two near-simultaneous `getDb()` calls on a screen loading data on mount both see `null`, both open the database, and the second open corrupts the first native handle.

Fix from chunk — cache the promise, not the resolved value:

```js
let _dbPromise = null;

export function getDb() {
  if (!_dbPromise) {
    _dbPromise = openDb().catch((err) => {
      _dbPromise = null; // allow retry on failure
      throw err;
    });
  }
  return _dbPromise;
}
```

Described as a classic concurrency bug invisible until dependency timing changes underneath.

## Act VI: The 16 KB Detective Story
**Covers:** ELF alignment hunt for misaligned ML Kit native library

- Even after SDK upgrade, Play Console still flagged 16 KB error but allowed proceeding under temporary grace period.
- Author rejected grace period as debt that would block future updates and hunted root cause.
- Method: extracted app bundle as ZIP, pulled all twenty native `.so` libraries, parsed ELF binary headers for memory alignment.
- Result: nineteen correctly aligned to 16 KB; exactly one not:

```
libmlkit_google_ocr_pipeline.so   align: 4096   ❌
```

| Fact | Value from chunk |
|---|---|
| Misaligned library | `libmlkit_google_ocr_pipeline.so`, align 4096 |
| Source | Outdated Google ML Kit 16.0.0 pinned by a dependency |
| Fix | Single line forcing ML Kit 16.0.1, then rebuild and re-verification confirming all twenty libraries aligned |

Takeaway from chunk: inspecting binary headers to locate one misaligned library is expert-tier debugging most indie developers would avoid by taking the grace period; the AI-assisted hunt enabled fixing the root cause properly.
**Covers:** QwikScanner story: feature magic vs integration grind across OAuth, certificates, Play Console, SDK upgrade, race condition, and 16KB native-library debugging.
