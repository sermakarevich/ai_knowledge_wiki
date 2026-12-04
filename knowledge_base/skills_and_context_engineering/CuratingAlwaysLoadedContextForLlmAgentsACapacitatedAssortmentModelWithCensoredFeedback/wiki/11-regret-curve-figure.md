[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Regret-Curve Figure Fragment R(S_b)
**In one sentence:** The chunk preserves captions and axis fragments for size-sweep value curves R(S_b) and monotone-dilution compliance plots, but almost all numeric curve data is lost to PDF extraction garbling.
## Key points
- Figure 5 caption states it plots value Rρexp(S_b) against file size b at each price ρexp for Claude Haiku 4.5, one series per pool size N.
- Figure 5 uses pool sizes N = 200, N = 800, and N = 3200, with Newey–West error bars and stars at n⋆(N) as in Figure 3.
- Figure 5 panels cover Haiku at rho = 0.2 and rho = 0.4, with file size b on a log scale spanning 10^1 to 10^3.
- Figure 6 caption states it repeats the same size-sweep value plot for Claude Sonnet 5.5, as in Figure 5.
- Figure 6 panels cover Sonnet at rho = 0.05, rho = 0.1, rho = 0.2, and rho = 0.4, with the same N = 200 / 800 / 3200 series.
- Figure 7 caption describes a monotone-dilution plot for Claude Haiku 4.5: compliance of the relevant items of the b = 40 file in that file and in every larger file of the same pool, with 95% task-cluster bootstrap bars.
- Extracted axis tick labels (e.g., R(S_b) from 0 down to −600/−1200, file size b, compliance 0.0–1.0) are present only as disconnected fragments and cannot be read as data points.
---
## Figure 5: Size sweep, Claude Haiku 4.5
**Covers:** Figure 5 caption and axis fragments (lines 1–41)

Verbatim caption:

> Figure 5: Size sweep, Claude Haiku 4.5: value Rρexp (Sb ) against file size at each price ρexp , one series per pool size N , with Newey–West error bars and stars at n⋆ (N ) as in Figure 3.

Preserved panel labels: `haiku, rho = 0.2` and `haiku, rho = 0.4`; series labels `N = 200 N = 800 N = 3200`; x-axis `file size b` with ticks at `101 102 103` (10^1–10^3); y-axis `R(S_b)` fragments (e.g., −50 to −150 upper panels; 0 to −600 / −1200 lower panels).

## Figure 6: Size sweep, Claude Sonnet 5.5
**Covers:** Figure 6 caption and axis fragments (lines 42–86)

Verbatim caption:

> Figure 6: Size sweep, Claude Sonnet 5.5: value Rρexp (Sb ) against file size at each price ρexp , as in Figure 5.

Preserved panel labels: `sonnet, rho = 0.05`, `sonnet, rho = 0.1`, `sonnet, rho = 0.2`, `sonnet, rho = 0.4`; series labels `N = 200 N = 800 N = 3200`; x-axis `file size b`; y-axis `R(S_b)` fragments.

## Figure 7: Monotone dilution, Haiku 4.5 (partial)
**Covers:** Figure 7 caption and axis fragments (lines 88–130)

Verbatim caption:

> Figure 7: Monotone dilution, item by item, Claude Haiku 4.5: compliance of the relevant items of the b = 40 file in that file and in every larger file of the same pool, with 95% task-cluster bootstrap bars.

Preserved labels: `compliance of the b = 40 items` on y-axis (0.0–1.0); x-axis `file size b`; panels `N = 200 N = 800 N = 3200`; remainder of the figure is garbled numeric fragments, not readable data.
