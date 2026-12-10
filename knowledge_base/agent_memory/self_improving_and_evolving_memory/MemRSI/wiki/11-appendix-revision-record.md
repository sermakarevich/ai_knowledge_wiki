> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Revision Record and Case Studies: What the Evolved Manager Retains
**In one sentence:** Table 7 classifies each 9B harness revision as a signal revision (what is scored) or an optimization revision (how feedback is grouped or weighted), and three case studies show the evolved MemRSI manager (E4) beats SC-GRPO (E0) by storing more of each observation — screen names, program images, and per-photo records.
## Key points
- Table 7 classifies each 9B attempt by what it changes relative to its parent: a signal revision changes what is scored, an optimization revision changes how feedback is grouped or weighted, and attempts ending before scoring are classified by their proposal.
- Construction revisions expanded coverage of source rounds and images through provenance closure but also introduced redundant records.
- Retrieval revisions changed the evidence supplied to answer calls during reward computation, and their local search gains did not persist in formal QA (Fig. 7b); formal evaluation keeps frozen GME Top-10 retrieval and merged original-round evidence throughout.
- All three case studies hold environment, retrieval, and answer agent fixed and vary only the manager, comparing SC-GRPO (E0, the starting policy) against MemRSI (E4, trained on Mem-Gallery).
- On an unseen MemEye history linking two glucose dashboards five sessions apart, E0 and MemRSI-Env fail in 0 of 4 option orders while MemRSI answers 4 of 4 correctly by retaining the screen name, a delayed value credited by E2 measuring each write on the final bank (Fig. 7a).
- On a held-out Mem-Gallery program-recovery question, E0 returns 3 plots but 0 of 4 programs and picks the exponential plot, while MemRSI returns 3 plots and 4 of 4 programs and picks the logarithm program (IMG_007) by storing each program as a visual record with its code image.
- On 21 questions about a 17-photo nature-trail session, E0 answers 15 correctly and MemRSI answers all 21, because E0 stores 1 session summary while MemRSI stores 19 notes — one record per photo plus a trip summary and a plan.
---
## Revision record (Table 7)
**Covers:** appendix revision record, Table 7 classification rule

Table 7 classifies each 9B attempt by what it changes relative to its parent:

- a signal revision changes what is scored;
- an optimization revision changes how that feedback is grouped or weighted;
- attempts that end before scoring are classified by their proposal.

## Memory-side search diagnostics
**Covers:** memory-side search diagnostics paragraph

- Construction revisions expanded coverage of source rounds and images through provenance closure, which also introduced redundant records.
- Retrieval revisions changed the evidence supplied to answer calls during reward computation, and their local search gains did not persist in formal QA (Fig. 7b).
- Formal evaluation keeps frozen GME Top-10 retrieval and merged original-round evidence throughout these searches.

## Case studies setup (Section C)
**Covers:** Section C intro, comparison protocol

This section examines what the evolved manager retains compared with SC-GRPO (E0), the policy that recursive evolution starts from. Quoted setup:

- "Fig. 12 follows one question on an unseen MemEye history through the stored note, the retrieved evidence, and the answer, Fig. 13 compares what the two policies store for a Mem-Gallery question, and Fig. 14 follows every question about one photo-rich Mem-Gallery session."
- "In all three cases, the stages share the same environment, retrieval, and answer agent, only the manager differs, and MemRSI is the policy trained on Mem-Gallery."

## Evidence recovery on an unseen history (Fig. 12)
**Covers:** Section C evidence-recovery case, Fig. 12

Setup: in this MemEye history, the user (Maya) shares three similar glucose dashboards in Session 6 ("supporting trend" 81% in range, "daily card grid" 90% in range, "later-night trend" 85% in range) and a follow-up dashboard in Session 11 (81% in range). The question asks which Session-6 screen has the same time in range as the follow-up, which requires linking two images five sessions apart.

Question and answers (correct answer A. Supporting trend):

- Question: "Which Session-6 screen has the same time in range as the follow-up dashboard?"
- Options: "A. Supporting trend / B. Daily card grid / C. Later-night trend / D. None of the three"
- Asked in four option orders.

Results:

| Manager | Note stored for supporting trend (1) | Retrieved matching screens (2) | Answer (3) |
|---|---|---|---|
| SC-GRPO E0 | "…a daily dashboard visualizing glucose trends, time in range…" — screen name dropped | follow-up + supporting trend not retrieved (only the follow-up) | "D. None of the three" — correct in 0 of 4 option orders |
| MemRSI E4 | "…the user's supporting trend dashboard visualizing glucose trends, time in range…" — screen name kept | follow-up + supporting trend (both screens) | "A. Supporting trend" — correct in 4 of 4 option orders |

The chunk adds that MemRSI-Env also fails across all four option orders, like E0.

Mechanism stated in the chunk: the answer options name the screens, and the question with its options is the retrieval query, so a note that keeps a screen's name can be retrieved for it. E0 stores the matching screen as a generic daily dashboard without its name, and of the two matching screens retrieval returns only the follow-up. MemRSI keeps the screen name, so retrieval returns both screens and the answer agent can compare them.

Delayed credit and generalization: "Keeping the name pays off only five sessions later, which is the kind of delayed value that E2 credits by measuring each write on the final bank (Fig. 7a). The policy was never trained on MemEye, and the behavior that preserves the name was learned on Mem-Gallery."

## Program recovery (Fig. 13)
**Covers:** Section C program-recovery case, Fig. 13

Setup: Liam shares four plotting programs and the plots of the first three in Session 11 (Mem-Gallery, held-out); the logarithm program (IMG_007) has no shared plot. The question shows the missing logarithm plot and asks which program draws it:

- Question: "Which program in the shared images draws this plot?"
- Correct answer: IMG_007.
- Retrieval matches the question text and the plot against the stored notes and their images.

| Manager | Note stored for logarithm program (1) | Retrieval returns (2) | Answer (3) |
|---|---|---|---|
| SC-GRPO E0 | TEXT-ONLY FACT, IMG_007: "Liam shared a Python script named plot.py that defines a function_chart function to plot a logarithmic curve…" — program image not attached | 3 plots, 0 of 4 programs | IMG_006, the exponential plot |
| MemRSI E4 | VISUAL RECORD, IMG_007: "IMG_007 shows Liam's Python plotting script… a logarithmic curve using np.log(x)…" — program image attached | 3 plots, 4 of 4 programs | IMG_007, the logarithm program |

Stated mechanism: E0 attaches images to the three plots but stores each program as a text-only fact without its image, so retrieval returns the three plots but none of the four programs; MemRSI stores each program as a visual record with its code image, retrieval returns all four programs, and the answer agent identifies the logarithm program.

## Photo-level records (Fig. 14)
**Covers:** Section C photo-level case, Fig. 14 (chunk ends mid-table after the sparrow row)

Setup: another held-out Mem-Gallery history (user also named Liam). In Session 16, he shares 17 photos from a nature trail: five Mexican Petunias, four Blanket Flowers, and two lookalike sparrow species with four photos each (Baird's Sparrow ×4, Field Sparrow ×4).

Notes stored for Session 16:

- SC-GRPO E0, 1 note — SESSION SUMMARY: "On 2024-12-22, Liam took his baby on a short family trip to a nature trail. They observed and photographed various wildlife, including Mexican Petunia and Blanket Flower, a butterfly, a Baird's Sparrow, and a Field Sparrow, which the baby pointed at." — no record for any single photo.
- MemRSI E4, 19 notes — one record for each of the 17 photos (each with its image and what the conversation says about it, e.g. IMG_005 "a pale pinkish white Mexican Petunia", IMG_008 "a close-up of a single Blanket Flower with petals like tiny flames", IMG_010 "a small brown-and-tan Baird's Sparrow"), plus a trip summary and a plan.

Questions about Session 16 (as far as the chunk body goes):

| Question | Correct answer | SC-GRPO E0 | MemRSI E4 |
|---|---|---|---|
| How many Mexican Petunia photos did Liam share? | 5 | 1 | 5 |
| How many Blanket Flower photos did Liam share? | 4 | 2 | 4 |
| Which image shows the pale pinkish white Mexican Petunia? | IMG_005 | none found | IMG_005 |
| Which image shows a close-up of Blanket Flower with flame-like petals? | IMG_008 | none found | IMG_008 |
| Which species is the bird in this photo? (four new photos) | Baird's Sparrow | 2 of 4 | 4 of 4 |

Overall: "Over all 21 questions about the session, E0 answers 15 correctly and MemRSI answers all 21." Stated lesson: "In all three cases, the evolved manager stores more of each observation (its name, its image, or a record of its own), and the later questions depend on exactly this information." The chunk states the summary "is enough to name what Liam saw but not to answer questions about individual photos: E0 undercounts both flowers, finds no image for either described photo, and identifies the sparrow in only two of four new photos." Note: the chunk file ends at the sparrow row, so any further Fig. 14 rows are not covered here.
