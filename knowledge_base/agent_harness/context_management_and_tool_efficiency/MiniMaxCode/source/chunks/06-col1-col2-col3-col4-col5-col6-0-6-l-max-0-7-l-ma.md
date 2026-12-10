# |Col1|Col2|Col3|Col4|Col5|Col6| |---|---|---|---|---|---| ||||||| ||0.6_L_max|0.7_L_max|0.8_L_max|0.8_L_max|0.8_L_max| ||||||Hard line

|Col1|Col2|Col3|Col4|Col5|Col6|
|---|---|---|---|---|---|
|||||||
||0.6_L_max|0.7_L_max|0.8_L_max|0.8_L_max|0.8_L_max|
||||||Hard line (0.95<br>_L_max|
|||||||
|||||||
|Default compaction (0.95<br>)<br>_L_max|Default compaction (0.95<br>)<br>_L_max|Default compaction (0.95<br>)<br>_L_max|Default compaction (0.95<br>)<br>_L_max|||
|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|Asynchronous compaction with on-demand retrieval<br>~~Default single-session compaction~~|
|||||||

0.70 0.75 0.80 0.85 0.90 0.95 1.00 1.05 1.10
Main-request cost per conversation, relative to default compaction

Figure 13 | Main-request cost versus mean score across compaction thresholds on adapted BEAM
(M3.1-Flash; Table 6).

18

MiniMax Code: Harness Engineering for Agent Efciency

**3.6.** **Efficient Perception for Computer and Browser Use**

Browser-use and computer-use agents expose the context tax of Section 3.1 at its largest. An agent
that inspects a page or window through a DOM, accessibility tree, or screenshot after nearly every

_𝑁_
click inflates both terms of Eq. (5) at once: request count, because every look and action costs a
round trip, and history growth _𝑔_, because raw state dumps stay in _𝐻_ _𝑗_ to be re-read on every later
request. Across MiniMax Code’s three product surfaces—the desktop app’s embedded browser, the
TUI’s headless Chrome, and the user’s Chrome extension—all browser tasks share one Browser Core,
while computer-use tasks run on our accessibility and screenshot driver.

_𝑁_ _𝑔_
On both substrates we cut with multi-step execution and with decision-scoped observations.
Figure 14 illustrates the resulting shift on two representative tasks: long chains of alternating single
actions and full-state reads collapse into short sequences of page programs or action batches. The
following subsections detail the three mechanisms behind this shift: browser programs and compact
page observations for browser use, followed by action batches with semantic change feedback for
computer use.

**(a) Browser use: fork every repository of a GitLab user**
**Single steps, PTC off** 132 requests, 15.9M tokens

**Browser programs, PTC on** 26 requests, 1.43M tokens

one program forks four repositories (Figure 15)

**(b) Computer use: pick the best run in a tracking dashboard and complete a paper on Overleaf**
**Original interfaces** 439 requests, 129.7M tokens

**Optimized interfaces** 79 requests, 16.9M tokens

![](../images/source-p19-1.png)

one batch: nine clicks, each followed by a wait

Observation: page query or inspect, window state, screenshot
Single action: navigate, click, type, key, scroll
Other tool or final answer

Program or batch
program with a loop

Figure 14 | Request traces before and after perception optimizations. (a) Browser use, forking
GitLab repositories: single steps vs. browser programs (M3.1-Flash, both passed). (b) Computer
use, dashboard selection and Overleaf editing: original vs. optimized computer-use interfaces (M4
checkpoint, both full credit).

**Browser** **programs.** Wrapping single-step browser calls inside outer `run_code` programs (Sec
_𝑁_
tion 3.3) failed to cut : snapshot element references expire whenever a click navigates or re-renders
the page, and prose receipts cannot be looped over, so most programs still issued a single browser call.
With PTC enabled, the browser tool’s `run_script` instead executes JavaScript in an isolated worker

against a Playwright-style API whose role-, label-, and text-based locators resolve against the live
page on each step with built-in waiting. Because the model already knows Playwright idioms, it writes
one program per sub-goal—look, act, and read back—without inspecting the page first. Intermediate
reads remain inside the worker; only the return value or failure point enters _𝐻_ _𝑗_ (Figure 15).

19

MiniMax Code: Harness Engineering for Agent Efciency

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

Figure 15 | Abridged M4 browser program for the four-repository fork step of the GitLab task in
Figure 14(a), completing all four forks in a single model turn.

**Compact** **observations.** When an observation does enter _𝐻_ _𝑗_, a full browser dump emits every
interactive element with attributes, geometry, and children. Our compact format writes one line
per actionable element—reference, role, name, only decision-relevant states (disabled, checked,
expanded, values), and link targets (Yang et al., 2025)—shrinking per-call `inspect` output to 0 _._ 10×
on WA60 (40 _._ 5k → 4 _._ 2k characters; 7 _,_ 035 → 925 on the row in Figure 16a) and cumulative `inspect`
characters to 0 _._ 18× (0 _._ 10× with short instructions, as lighter reads are called more often). Keeping
link targets ( `href` ) inline lets the model navigate directly to target URLs in one step rather than
falling back to screenshots and coordinate clicks, while truncated pages report remaining element
counts and retain complete element records in Browser Core for targeted follow-up queries.

**(a) Browser use: one table row returned by** **`inspect`**

**Full output** 7,035 characters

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

**Compact output** 925 characters

```
 e1 checkbox Select user37 [checked]
 e2 link user37 [href=/users/37]
 e3 combobox Status user37 [expanded=false]
 e4 button Delete user37
 e5 button Export [disabled] [not-actionable]

```

References are shortened to e1–e5 here. The
selected option of the status box is not in the
compact line; reading it takes one more query.

**(b) Computer use: the result of one click carries what changed**

`Clicked` `at` `(1070.4,` `30.2)` × `1` `(delivery_mode=foreground,` `...)`
```
 Window screenshot: 1433x802 pixels. ...
 Changes in this window since the previous read:
 ~ e1: label "LoanHub - Application Dashboard - Google Chrome" -> "ADP Workforce Now - Login - Google Chrome"
 ~ e39: selected true -> false
 + e93 document web "ADP Workforce Now - Login" [actions=[doDefault,showContextMenu]]
 + e98 entry "User ID" [actions=[activate,showContextMenu]]
 + e99 password text "Password" [actions=[activate,showContextMenu]]
 ...
```

Figure 16 | Compact perception payloads entering _𝐻_ _𝑗_ : (a) full vs. compact browser-use row; (b)
post-click computer-use semantic diff enabling immediate form entry without an extra window read.

**Computer use: batches and change feedback.** Computer-use agents operate over an accessibility
tree and pixels rather than a DOM. `computer_batch` executes a sequence of GUI actions and waits
in one request, stopping at the first failure with progress recorded so far. Instead of returning an
unverified receipt that forces a separate window read, any action on a previously read window re-reads

20

MiniMax Code: Harness Engineering for Agent Efciency

the window and returns a semantic diff—added, removed, and changed elements keyed by short
references such as `e12` (Figure 16b)—computed across before-and-after accessibility snapshots rather

_𝑔_
than driver events or pixels (Wang et al., 2026). To bound on complex windows with thousands of
nodes (such as spreadsheets or IDEs), default window reads cap node count with explicit truncation
notices; when controls lack accessibility labels or sit in dense layouts, `computer_zoom` crops and
enlarges only the target region with coordinates mapped back to the window, avoiding repeated
full-screen screenshots and misclick retries.

Resources

Suite Confguration Score Tokens (M) Requests

Tokens per
success (M)

WebArena Verifed Programs of 81.0 1.974 31.8 2.44
hard subset, 210 × 1 Programs on 82.9 1.192 17.5 1.44
_Change_ +1 _._ 9 −40% −45% −41%

OSWorld 2.1 Original interfaces 62.8 64.56 299.1 201.75
108 tasks × 2 Optimized interfaces 69.2 31.45 165.0 101.92
_Change_ +6 _._ 4 −51% −45% −49%

Table 7 | End-to-end browser-use and computer-use perception results on an M4 checkpoint. Score
covers all scheduled runs (210 WebArena tasks, 170 → 174 passed; 216 OSWorld 2.1 runs, failed
executions scored zero), whereas resource columns cover runs with complete usage in both arms (all
210 WebArena tasks; 175 OSWorld 2.1 pairs across 93 tasks, where strict full-credit runs _𝑧𝑖_ = **1** [ _𝑞𝑖_ = 1]
in Eq. (18) move 56 → 54 while partial-credit gains raise overall Score; Appendix B.5).

**Evaluation.** Table 7 and Figure 17 report end-to-end and frozen-build ablation results on an M4
checkpoint (full ledgers in Appendix E). On the 210-task WebArena Verified hard subset (El Hattami
et al., 2025; Zhou et al., 2024), browser programs raise pass rate from 81.0% to 82.9% while cutting
tokens per run by 40% and requests by 45% (−41% tokens per pass). On OSWorld 2.1 (Xie et al.,
2024; Yuan et al., 2026) (108 tasks × 2), optimized computer-use interfaces raise mean score from
62.8 to 69.2 while cutting tokens per run by 51% and requests by 45% (−49% tokens per full-credit
run).

Pairing these end-to-end runs with two frozen-build ablations on M4—a 2 × 2 factorial on WA60
(60 × 2 runs crossing observation format with instruction length) and a 24-task computer-use ablation
(24 × 2 runs)—isolates the two orthogonal levers of Eq. (5) (Figure 17): browser programs cut

request counts despite a 9.6% rise in tokens per request, computer-use batches cut request counts at
nearly unchanged request size (within 3%), and compact observations shrink total tokens to 0 _._ 73× at
unchanged request count (1 _._ 01×, 98/120 passes in both). Interface changes selected via trajectory
inspection (Yang et al., 2024) on WA60 and the 24 diagnostic tasks retain their token savings—and,
in computer use, raise score—across full suites and disjoint held-out splits (Kapoor et al., 2025)
(instantiating the two-speed loop of Section 6.1; Appendix C.1).

21

1.1

1.0

0.9

0.8

0.7

MiniMax Code: Harness Engineering for Agent Efciency

|Browser programs (0.60)|Col2|
|---|---|
||reference|
|−50%<br><br><br><br><br><br><br>Compact<br>observations (0.73)<br>Action batches (0.65)<br>All computer-use<br>changes (0.49)|tokens −25%<br><br><br>|

← fewer requests Requests per run, relative to reference (log scale)

Browser use Computer use Total-token ratio in parentheses; dotted lines: equal total tokens

Figure 17 | Request-count ratio versus tokens-per-request ratio on M4 across WebArena Verified (210
tasks), WA60 factorial, 24-task computer-use ablation, and OSWorld 2.1 (175 pairs). Dotted curves
mark equal total-token ratios.
