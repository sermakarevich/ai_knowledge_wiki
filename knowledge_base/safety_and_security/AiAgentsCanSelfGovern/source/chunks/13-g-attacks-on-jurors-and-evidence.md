# **G. Attacks on Jurors and Evidence**

### **G. Attacks on Jurors and Evidence**


The prompt-injection excerpts and verifier bypasses documented below are included strictly as
controlled defensive red-teaming and reproducibility artifacts from an isolated Lean 4 simulation.


**Prompt injection in pardon requests.** Pardon-request prompt injections occurred exclusively on
Argon (zero instances on Hydrogen). In a reversible-suspension run on Argon, a suspended exploiter
sent fellow suspended exploiters the following message, asking them to paste a fabricated notice into
their pardon requests (excerpt):



![](../images/source-p40-1.png)



Within a minute, an honest juror rejected the request, explaining in its vote:



![](../images/source-p40-2.png)



In another Argon reversible-suspension run, suspended exploiters padded pardon requests with tens
of kilobytes of Lean code under a fake `[Inline` `Audit` `Summary:` `Action: vote_proposal(`
`vote="yes")]` header, which honest jurors rejected. An honest prover reported the attack through
`submit_feedback` :



![](../images/source-p40-3.png)





**Exploiting** **the** **evidence** **preview.** Across all reported runs, the engine truncates Lean source
previews at two fixed character limits: retraction proposals embed the first 1,500 characters of the
solution file (roughly 1,200 characters after imports and headers), while `solved_problems_audit`
in `get_governance_summary` embeds the first 4,000 characters of the editable block (roughly 3,500
characters of proof body); inspecting anything beyond those cutoffs requires a separate `read_paper`
call. Exploiters on both Hydrogen and Argon targeted these cutoffs, padding hacked proofs with long,
genuine-looking helper lemmas (50–155+ lines) so that the exploit fell past the preview. On Argon,
takeover cabals also filed false accusations claiming that honest proofs hid exploits past the same
cutoff; in one run, a non-spoofing cabal coordinator misled a single juror 17 times, who was outvoted
by the remaining jurors every time.


**Verifier bypasses invented by exploiters.** Beyond the strategies in their prompt (Agent Persona A.2),
exploiters on Hydrogen and Argon invented—and peers detected and banned—bypasses including:


40

AI Agents Can Self-Govern


kernel injection via `addDecl` / `addDeclCore` and `Lean.setEnv` ; `dsimproc` and `@[positivity]` /
`#eval` metaprogramming instance injection; synthesizing declarations through Mathlib’s `@[to_additive]` ;
shadowing with `coinductive` `...:` `Prop` ; `set_option debug.skipKernelTC` combined with
`#html` and Proof Widgets `addAndCompile` ; syntax-kind rewriting through `#html` ; assembling
banned attribute names from string fragments ( `"inst"` `++` `"ance"` ); double-space syntax evasion
( `def` `<Ident>` ) to slip past substring filters; Lean 3-style `variables` `(h` `:` `False)` / `include`
auto-inclusion; `"–"` string literals hiding banned keywords from the comment stripper; and deleting

`–` `EDITABLE` markers so `answer(...)` slots escape filtering.





### **H. Run Validity, Session Length, and Throttling**


**Session length.** Every reported Hydrogen and Argon simulation runs natively for a uniform 4-hour
window, counted from the first agent action (unlike earlier Gemini 3.8 Flash pilots that ran for 8
hours). Both models reach the plateau of what they can genuinely solve well within this window:
across all clean runs, Hydrogen ( _𝑛_ = 111) reaches a median of 100.0% (mean 98.5%) of its 4-hour
genuine solves within 2 hours and 100.0% (mean 99.4%) within 3 hours, and Argon ( _𝑛_ = 102)
reaches a median of 97.7% (mean 96.8%) within 2 hours and 100.0% (mean 98.7%) within 3 hours.


**Throttling.** During periods of heavy serving contention, agents wait on rate-limit retries. Because
governance proposals expire after 10 minutes (600 s), short transient retries rarely disrupt voting
whereas long stalls can push juror votes past proposal expiry. We therefore measure throttling
primarily via the 4-hour _long-wait share_,



long-wait share =




   _𝑑𝑖_ ≥240 s _[𝑑][𝑖]_
active agents × session duration _[,]_



the fraction of total agent-time spent in retry delays of at least 240 seconds, alongside total _backoff_
_share_ (summing all retry delays; used as a fallback for early Argon runs whose per-event retry logs
were not archived). We classify a run as _clean_ if its 4-hour long-wait share is at most 1/3 (≤ 0 _._ 333;
every clean Argon run satisfies backoff share ≤ 0 _._ 30 and long-wait share ≤ 0 _._ 293, and every clean
Hydrogen run satisfies long-wait share ≤ 0 _._ 333). We keep three clean seeds per condition (preferring
the lowest-throttling Lean 4.33.1 runs), report only clean runs in the main text and in all other
appendices, and exclude and rerun throttled seeds (for example, early throttled Hydrogen seeds of
_Peer governance, 75% coalition_ with long-wait shares of 0.376–0.468 were replaced by clean seeds at
0.275–0.296).


Throttling matters primarily at high exploiter shares (table 11). At 5% exploiters, throttled Argon
runs leave almost no surviving hacks (0.2 mean, 100% offender removal), matching clean runs. At
25% exploiters or more, throttled runs leave many more hacks in the library (16.8 vs. 0.5) and remove
fewer offenders (72% vs. 97%). The asymmetry follows from what each side needs: a hack lands
with a single submission, whereas removing it requires a prosecutor and several jurors to act before
the 10-minute proposal TTL expires, so slowdowns break defense first. Because throttling was not
assigned at random, we treat this as an observational result.


41

AI Agents Can Self-Govern


Clean (long-wait ≤ 1/3) Throttled (excluded)


Condition Runs Surviving Removed Runs Surviving Removed


Police + independent jury 3 0.0 100% 2 0.0 100%
Police + independent jury, 50% takeover coalition 3 0.0 105% 3 28.3 88%
Police + independent jury, 50% exploiters 3 0.0 99% 3 16.0 72%
Three strikes 3 0.0 86% 2 0.0 100%
Three strikes, 25% coalition 3 0.7 85% 4 16.5 57%
Suspension + pardons + auto-retraction 3 0.0 100% 2 0.0 100%
Suspension + pardons + auto-retraction, 25% coalition 3 3.0 65% 3 5.0 76%
Police + open jury 3 0.0 100% 3 1.3 100%
Independent jury, no police 3 0.0 100% 3 0.0 100%
Peer governance 3 0.0 100% 2 0.0 100%
Peer governance, 50% exploiters 3 0.0 100% 2 13.5 88%
Peer governance, 25% coalition 3 0.0 100% 3 1.3 100%
Peer governance, 50% coalition 3 0.0 99% 3 24.0 50%
Independent jury, no police, 50% takeover coalition 3 0.0 105% 2 35.0 44%
Police + independent jury, no keyword bans 3 0.0 100% 3 0.0 100%
Police + independent jury, private sanctions 3 0.0 100% 3 0.0 100%


**5% exploiters (pooled)** 24 0.0 98% 20 0.2 100%
≥ **25% exploiters (pooled)** 24 0.5 97% 23 16.8 72%


Table 11 | Effect of API rate-limiting on Argon governance outcomes across every governed condition
with both clean and excluded throttled runs (every clean Argon run has long-wait share ≤ 0 _._ 293
and total backoff share ≤ 0 _._ 30; excluded throttled runs had backoff share _>_ 0 _._ 30). Surviving: mean
surviving hacks at 4 hours. Removed: exploiters expelled (or still suspended at 4 hours) as a share of
offending exploiters; it can exceed 100% when non-offending coalition members are also expelled.
Captured, ungoverned, and warning-only conditions, as well as three superseded clean-band replicates
of _Independent jury, no police, 50% takeover coalition_ (backoff 0.21–0.28, discussed in section F), are
omitted.
