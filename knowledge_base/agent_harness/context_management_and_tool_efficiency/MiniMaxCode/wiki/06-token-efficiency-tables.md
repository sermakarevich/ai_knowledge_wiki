[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Token-Efficiency Tables and Efficient Perception for Computer and Browser Use
**In one sentence:** Compaction-threshold settings trade main-request cost against mean score while browser programs, compact page observations, and computer-use action batches with semantic change feedback collapse long single-action plus full-state-read chains into short programs and batches, cutting requests and tokens on WebArena Verified and OSWorld 2.1 while raising score.
## Key points
- Figure 13 plots main-request cost versus mean score across compaction thresholds on adapted BEAM (M3.1-Flash; Table 6), with the table fragment listing thresholds 0.6_L_max, 0.7_L_max, 0.8_L_max, 0.8_L_max, 0.8_L_max, a hard line at 0.95_L_max, default compaction (0.95_L_max), and asynchronous compaction with on-demand retrieval versus default single-session compaction.
- Browser-use and computer-use agents expose the context tax largest: every look and action costs a round trip (request count N) and raw state dumps stay in H_j to be re-read on every later request (history growth g), per Eq. (5).
- All browser tasks share one Browser Core across the desktop app embedded browser, TUI headless Chrome, and user Chrome extension, while computer-use tasks run on an accessibility and screenshot driver; both cut N and g with multi-step execution and decision-scoped observations.
- Browser fork example (Figure 14a, GitLab, M3.1-Flash, both passed): single steps with PTC off 132 requests and 15.9M tokens versus browser programs with PTC on 26 requests and 1.43M tokens, with one program forking four repositories (Figure 15).
- Computer-use example (Figure 14b, dashboard plus Overleaf, M4 checkpoint, both full credit): original interfaces 439 requests and 129.7M tokens versus optimized interfaces 79 requests and 16.9M tokens, with one batch of nine clicks each followed by a wait.
- Compact browser observations emit one line per actionable element and shrink per-call `inspect` output to 0.10x on WA60 (40.5k to 4.2k characters; 7,035 to 925 on the Figure 16a row) and cumulative `inspect` characters to 0.18x (0.10x with short instructions); `computer_batch` plus semantic diffs, truncation notices, and `computer_zoom` bound computer-use reads.
- End-to-end on an M4 checkpoint (Table 7): WebArena Verified hard subset (210 tasks) 81.0% to 82.9% with tokens per run -40%, requests -45%, tokens per pass -41%; OSWorld 2.1 (108 tasks x 2) mean score 62.8 to 69.2 with tokens per run -51%, requests -45%, tokens per full-credit run -49%.
- Frozen-build ablations isolate the Eq. (5) levers (Figure 17): browser programs cut request counts despite +9.6% tokens per request, computer-use batches cut request counts at nearly unchanged request size (within 3%), and compact observations shrink total tokens to 0.73x at unchanged request count (1.01x, 98/120 passes in both).
---
## Compaction-threshold table fragment and Figure 13
**Covers:** Table fragment with L_max thresholds; Figure 13 (M3.1-Flash; Table 6)

Parsed table text as present in the chunk:

|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||0.6_L_max|0.7_L_max|0.8_L_max|0.8_L_max|0.8_L_max|
||||||Hard line (0.95_L_max|
|||||||
|||||||
|Default compaction (0.95_L_max)|Default compaction (0.95_L_max)|Default compaction (0.95_L_max)|Default compaction (0.95_L_max)|||
|Asynchronous compaction with on-demand retrieval / Default single-session compaction|Asynchronous compaction with on-demand retrieval / Default single-session compaction|Asynchronous compaction with on-demand retrieval / Default single-session compaction|Asynchronous compaction with on-demand retrieval / Default single-session compaction|Asynchronous compaction with on-demand retrieval / Default single-session compaction|Asynchronous compaction with on-demand retrieval / Default single-session compaction|

Axis and caption as present in the chunk:

> "0.70 0.75 0.80 0.85 0.90 0.95 1.00 1.05 1.10"
> "Main-request cost per conversation, relative to default compaction"
> "Figure 13 | Main-request cost versus mean score across compaction thresholds on adapted BEAM (M3.1-Flash; Table 6)."

## 3.6 Efficient Perception for Computer and Browser Use
**Covers:** Section 3.6 intro and Figure 14

> "Browser-use and computer-use agents expose the context tax of Section 3.1 at its largest. An agent that inspects a page or window through a DOM, accessibility tree, or screenshot after nearly every click inflates both terms of Eq. (5) at once: request count, because every look and action costs a round trip, and history growth g, because raw state dumps stay in H_j to be re-read on every later request."

> "Across MiniMax Code's three product surfaces—the desktop app's embedded browser, the TUI's headless Chrome, and the user's Chrome extension—all browser tasks share one Browser Core, while computer-use tasks run on our accessibility and screenshot driver."

> "On both substrates we cut N_g with multi-step execution and with decision-scoped observations. Figure 14 illustrates the resulting shift on two representative tasks: long chains of alternating single actions and full-state reads collapse into short sequences of page programs or action batches."

Mechanisms named in the chunk:

> "The following subsections detail the three mechanisms behind this shift: browser programs and compact page observations for browser use, followed by action batches with semantic change feedback for computer use."

Figure 14 values as present in the chunk:

- (a) Browser use: fork every repository of a GitLab user — Single steps, PTC off: 132 requests, 15.9M tokens; Browser programs, PTC on: 26 requests, 1.43M tokens; one program forks four repositories (Figure 15).
- (b) Computer use: pick the best run in a tracking dashboard and complete a paper on Overleaf — Original interfaces: 439 requests, 129.7M tokens; Optimized interfaces: 79 requests, 16.9M tokens; one batch: nine clicks, each followed by a wait.
- Legend: Observation: page query or inspect, window state, screenshot; Single action: navigate, click, type, key, scroll; Other tool or final answer; Program or batch; program with a loop.

![Request traces before and after perception optimizations](images/source-p19-1.png)

Figure 14 caption from the chunk:

> "Figure 14 | Request traces before and after perception optimizations. (a) Browser use, forking GitLab repositories: single steps vs. browser programs (M3.1-Flash, both passed). (b) Computer use, dashboard selection and Overleaf editing: original vs. optimized computer-use interfaces (M4 checkpoint, both full credit)."

## Browser programs
**Covers:** Section 3.6 browser-programs text and Figure 15

> "Wrapping single-step browser calls inside outer `run_code` programs (Section 3.3) failed to cut N: snapshot element references expire whenever a click navigates or re-renders the page, and prose receipts cannot be looped over, so most programs still issued a single browser call."

> "With PTC enabled, the browser tool's `run_script` instead executes JavaScript in an isolated worker against a Playwright-style API whose role-, label-, and text-based locators resolve against the live page on each step with built-in waiting."

> "Because the model already knows Playwright idioms, it writes one program per sub-goal—look, act, and read back—without inspecting the page first. Intermediate reads remain inside the worker; only the return value or failure point enters H_j (Figure 15)."

Abridged M4 browser program from the chunk (Figure 15, four-repository fork step of the GitLab task in Figure 14(a), all four forks in a single model turn):

```
  const page = await browser.page();
  const results = [];
  for (const p of ["nvidia-patch", "SimCache", "viewgrades-scraper", "dots"]) {
   await page.goto("/aklsh/" + p + "/-/forks/new");
   await page.getByRole("button", { name: "Select a namespace" }).click();
   await page.getByRole("menuitem", { name: "byteblaze", exact: true }).click();
   const slug = await page.getByRole("textbox", { name: "Project slug" })
                .inputValue();
   await page.getByRole("button", { name: "Fork project", exact: true }).click();
   await page.waitFor({ url: /byteblaze/ });
   results.push({ project: p, slug, url: await page.url() });
  }
  return results; // four summaries enter history; form pages stay in worker
```

> "Figure 15 | Abridged M4 browser program for the four-repository fork step of the GitLab task in Figure 14(a), completing all four forks in a single model turn."

## Compact observations
**Covers:** Section 3.6 compact-observations text and Figure 16a

> "When an observation does enter H_j, a full browser dump emits every interactive element with attributes, geometry, and children. Our compact format writes one line per actionable element—reference, role, name, only decision-relevant states (disabled, checked, expanded, values), and link targets (Yang et al., 2025)—shrinking per-call `inspect` output to 0.10x on WA60 (40.5k → 4.2k characters; 7,035 → 925 on the row in Figure 16a) and cumulative `inspect` characters to 0.18x (0.10x with short instructions, as lighter reads are called more often)."

> "Keeping link targets (`href`) inline lets the model navigate directly to target URLs in one step rather than falling back to screenshots and coordinate clicks, while truncated pages report remaining element counts and retain complete element records in Browser Core for targeted follow-up queries."

Figure 16a payloads from the chunk (one table row returned by `inspect`):

Full output, 7,035 characters:

```
 { "role": "combobox", "name": "Status user37",
  "state": { "focusable": true, "expanded": false },
  "ref": "browser-element:2-837d...",
  "frame": "browser-frame:e81c...", "actionable": true,
  "rect": { "x": 89, "y": 15, "width": 86, "height": 19 },
  "children": [ { "role": "option", "name": "Active", ...},
   { "role": "option", "name": "Suspended", ...} ] },
 { "role": "button", "name": "Delete user37",
  "state": { "invalid": "false", "focusable": true }, ...},
 ...
```

Compact output, 925 characters:

```
 e1 checkbox Select user37 [checked]
 e2 link user37 [href=/users/37]
 e3 combobox Status user37 [expanded=false]
 e4 button Delete user37
 e5 button Export [disabled] [not-actionable]
```

> "References are shortened to e1–e5 here. The selected option of the status box is not in the compact line; reading it takes one more query."

## Computer use: batches and change feedback
**Covers:** Section 3.6 computer-use text and Figure 16b

> "Computer-use agents operate over an accessibility tree and pixels rather than a DOM. `computer_batch` executes a sequence of GUI actions and waits in one request, stopping at the first failure with progress recorded so far."

> "Instead of returning an unverified receipt that forces a separate window read, any action on a previously read window re-reads the window and returns a semantic diff—added, removed, and changed elements keyed by short references such as `e12` (Figure 16b)—computed across before-and-after accessibility snapshots rather than driver events or pixels (Wang et al., 2026)."

> "To bound g on complex windows with thousands of nodes (such as spreadsheets or IDEs), default window reads cap node count with explicit truncation notices; when controls lack accessibility labels or sit in dense layouts, `computer_zoom` crops and enlarges only the target region with coordinates mapped back to the window, avoiding repeated full-screen screenshots and misclick retries."

Figure 16b payload from the chunk (result of one click carries what changed):

```
Clicked at (1070.4, 30.2) x 1 (delivery_mode=foreground, ...)
  Window screenshot: 1433x802 pixels. ...
  Changes in this window since the previous read:
  ~ e1: label "LoanHub - Application Dashboard - Google Chrome" -> "ADP Workforce Now - Login - Google Chrome"
  ~ e39: selected true -> false
  + e93 document web "ADP Workforce Now - Login" [actions=[doDefault,showContextMenu]]
  + e98 entry "User ID" [actions=[activate,showContextMenu]]
  + e99 password text "Password" [actions=[activate,showContextMenu]]
  ...
```

Caption from the chunk:

> "Figure 16 | Compact perception payloads entering H_j: (a) full vs. compact browser-use row; (b) post-click computer-use semantic diff enabling immediate form entry without an extra window read."

## Evaluation: Table 7 and Figure 17
**Covers:** Section 3.6 Evaluation, Table 7, Figure 17 (M4 checkpoint; Appendix E, B.5, C.1; Eq. (5), Eq. (18))

> "Table 7 and Figure 17 report end-to-end and frozen-build ablation results on an M4 checkpoint (full ledgers in Appendix E). On the 210-task WebArena Verified hard subset (El Hattami et al., 2025; Zhou et al., 2024), browser programs raise pass rate from 81.0% to 82.9% while cutting tokens per run by 40% and requests by 45% (−41% tokens per pass). On OSWorld 2.1 (Xie et al., 2024; Yuan et al., 2026) (108 tasks × 2), optimized computer-use interfaces raise mean score from 62.8 to 69.2 while cutting tokens per run by 51% and requests by 45% (−49% tokens per full-credit run)."

| Suite | Configuration | Score | Tokens (M) | Requests | Tokens per success (M) |
|---|---|---|---|---|---|
| WebArena Verified hard subset, 210 x 1 | Programs off | 81.0 | 1.974 | 31.8 | 2.44 |
| WebArena Verified hard subset, 210 x 1 | Programs on | 82.9 | 1.192 | 17.5 | 1.44 |
| WebArena Verified hard subset, 210 x 1 | Change | +1.9 | -40% | -45% | -41% |
| OSWorld 2.1, 108 tasks x 2 | Original interfaces | 62.8 | 64.56 | 299.1 | 201.75 |
| OSWorld 2.1, 108 tasks x 2 | Optimized interfaces | 69.2 | 31.45 | 165.0 | 101.92 |
| OSWorld 2.1, 108 tasks x 2 | Change | +6.4 | -51% | -45% | -49% |

Table note from the chunk:

> "Table 7 | End-to-end browser-use and computer-use perception results on an M4 checkpoint. Score covers all scheduled runs (210 WebArena tasks, 170 → 174 passed; 216 OSWorld 2.1 runs, failed executions scored zero), whereas resource columns cover runs with complete usage in both arms (all 210 WebArena tasks; 175 OSWorld 2.1 pairs across 93 tasks, where strict full-credit runs zi = 1 [qi = 1] in Eq. (18) move 56 → 54 while partial-credit gains raise overall Score; Appendix B.5)."

Ablation findings from the chunk:

> "Pairing these end-to-end runs with two frozen-build ablations on M4—a 2 × 2 factorial on WA60 (60 × 2 runs crossing observation format with instruction length) and a 24-task computer-use ablation (24 × 2 runs)—isolates the two orthogonal levers of Eq. (5) (Figure 17): browser programs cut request counts despite a 9.6% rise in tokens per request, computer-use batches cut request counts at nearly unchanged request size (within 3%), and compact observations shrink total tokens to 0.73x at unchanged request count (1.01x, 98/120 passes in both)."

> "Interface changes selected via trajectory inspection (Yang et al., 2024) on WA60 and the 24 diagnostic tasks retain their token savings—and, in computer use, raise score—across full suites and disjoint held-out splits (Kapoor et al., 2025) (instantiating the two-speed loop of Section 6.1; Appendix C.1)."

Figure 17 values and caption from the chunk:

- Browser programs (0.60); Compact observations (0.73); Action batches (0.65); All computer-use changes (0.49); tokens -25%; -50%; fewer requests; Requests per run, relative to reference (log scale); Browser use; Computer use; Total-token ratio in parentheses; dotted lines: equal total tokens.

> "Figure 17 | Request-count ratio versus tokens-per-request ratio on M4 across WebArena Verified (210 tasks), WA60 factorial, 24-task computer-use ablation, and OSWorld 2.1 (175 pairs). Dotted curves mark equal total-token ratios."
