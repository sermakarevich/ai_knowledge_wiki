[[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Figure 54 Bans and Metropolis vs Memoryless Sampling on Codeforces 2239F and 2223E
**In one sentence:** On Codeforces problems 2239F "Colorful Works" and 2223E "Zhily and Permutation", ban prompts improve memoryless IID sampling for Muse Spark 1.3 and Metropolis walkers add further gains for Spark while adding little for Claude Opus 5.5 and GPT-6 Luna except GPT-6 Luna on 2223E.
## Key points
- Figure 54 compares plain-prompt versus ban IID sampling with Muse Spark 1.3 on 2239F and 2223E, plotting expected best reward of C distinct draws versus C and versus mean cumulative output tokens, plus mean and variance of valid-answer reward versus mean output tokens per request.
- Table 5 reports mean best reward R^(1,024) after 1,024 valid steps with speedup e^{R^} over the reference solution in parentheses, with IID rows averaged over 8 runs per prompt and Metropolis rows averaged over 8 walkers.
- The chunk states the second IID ban is Ban (64-bit words) on 2239F and Ban (nested vector) on 2223E, alongside Ban (cin/cout).
- For Claude Opus 5.5 on 2239F, Metropolis is ahead at intermediate compute with compute efficiency up to 7.1, but delta(1,024) is only -0.08 to 0.04.
- For GPT-6 Luna on 2239F, delta(1,024) is -0.36 to -0.00 and compute efficiency stays between 0.39 and 1.7.
- For Claude Opus 5.5 on 2223E, walkers rise from mean starting reward -0.15 to 0.10–0.34 after 1,024 steps versus 1.01 for 1,024 IID answers, so delta(C) is negative at every temperature from C=2 on.
- For GPT-6 Luna on 2223E, walkers end 0.17–0.31 above IID sampling and pass its best within 2,048 draws after 56 steps, with compute efficiency up to 38.
- Prompt section C.8.3 states a plain IID request is task context alone, a ban request adds a blank line and the ban, walkers start from plain requests, and every proposal request appends the feedback template filled with the current incumbent.
---
## Figure 54 — Bans in memoryless Codeforces sampling with Muse Spark 1.3
**Covers:** source pp. 104–112, Figure 54 through Figure 60, Table 5, and Prompt C.8.3

> "**Figure 54** Bans in memoryless Codeforces sampling with Muse Spark 1.3. Rows show 2239F and 2223E. Columns show the expected best reward of _C_ distinct draws from each pool of valid answers versus _C_ (a, e) and versus mean cumulative output tokens (b, f), and the mean (c, g) and variance (d, h) of the reward of a valid answer versus mean output tokens per request. The plain prompt uses solid curves and circles, the bans dashed and dotted curves and triangles. Bands and bars are 95% bootstrap intervals over runs."

![Figure 54 panel](images/source-p104-6.png)

![Figure 54 panel](images/source-p104-7.png)

![Figure 54 panel](images/source-p104-8.png)

Only these three image files are embedded because the chunk names them as Figure 54; later panel fragments in the chunk are axis ticks without readable plot content in text form.

## Table 5 — Mean best reward after 1,024 valid steps
**Covers:** Table 5 caption and body as extracted

> "**Table 5** Mean best reward _R_ ^ (1 _,_ 024) after 1,024 valid steps on the two Codeforces problems, with the speedup _eR_ ^ over the reference solution in parentheses; the best setting of each model and problem is in bold. IID rows give the mean over the 8 runs of each prompt of a run's best among its 1,024 valid answers; the second ban is Ban (64-bit words) on 2239F and Ban (nested vector) on 2223E; Metropolis rows give the mean over 8 walkers."

The extracted table body is garbled in column alignment, so values are reproduced as present without reassigning model-to-cell mapping beyond the header order "Muse Spark 1.3 / Claude Opus 5.5 / GPT-6 Luna":

| Row group | 2239F "Colorful Works" values as extracted | 2223E "Zhily and Permutation" values as extracted |
|---|---|---|
| IID, plain prompt / IID, Ban (cin/cout) / IID, second ban | 0.17 (1.2), 1.12 (3.1), 1.35 (3.9), 0.78 (2.2), 1.22 (3.4), **1.45 (4.3)**, 1.03 (2.8), **1.43 (4.2)**, 0.77 (2.2) | 0.55 (1.7), 1.01 (2.7), 0.60 (1.8), 0.96 (2.6), 1.13 (3.1), 0.88 (2.4), 0.70 (2.0), **1.16 (3.2)**, 0.54 (1.7) |
| Metropolis, T=0 / T=0.1 / T=0.3 / T=0.6 / T=1 | 1.60 (4.9), 1.17 (3.2), 1.35 (3.9), 1.82 (6.2), 1.15 (3.1), 1.27 (3.6), **1.86 (6.4)**, 1.04 (2.8), 1.16 (3.2), 1.73 (5.7), 1.17 (3.2), 1.19 (3.3), 1.72 (5.6), 1.16 (3.2), 1.00 (2.7) | **1.78 (5.9)**, 0.34 (1.4), **0.91 (2.5)**, 1.49 (4.5), 0.17 (1.2), 0.88 (2.4), 1.47 (4.3), 0.10 (1.1), 0.87 (2.4), 1.61 (5.0), 0.13 (1.1), 0.78 (2.2), 1.54 (4.7), 0.21 (1.2), 0.83 (2.3) |

## Stronger IID answers leave Metropolis less to add
**Covers:** text paragraph following Table 5

Verbatim claims from the chunk:

> "**For Claude Opus 5.5 and GPT-6 Luna it does not, except for GPT-6 Luna on 2223E.** Their stronger IID answers leave Metropolis less to add. On 2239F, Claude Opus 5.5's Metropolis is ahead at intermediate compute (compute efficiency up to 7.1) but _δ_ (1 _,_ 024) is only _−_ 0 _._ 08 to 0 _._ 04; for GPT-6 Luna _δ_ (1 _,_ 024) is _−_ 0 _._ 36 to _−_ 0 _._ 00 and the compute efficiency stays between 0.39 and 1.7. On 2223E, Claude Opus 5.5's walkers improve slowly: from a mean starting reward of _−_ 0 _._ 15 they reach 0 _._ 10–0 _._ 34 after 1,024 steps, against 1 _._ 01 for 1,024 IID answers, so _δ_ ( _C_ ) is negative at every temperature from _C_ = 2 on. GPT-6 Luna's walkers on 2223E end 0 _._ 17–0 _._ 31 above IID sampling and pass its best within 2,048 draws after 56 steps (compute efficiency up to 38)."

## Figures 55–60 — Proposal distributions, Metropolis dynamics, and harness vs memoryless sampling
**Covers:** Figures 55, 56, 57, 58, 59, 60 captions and garbled panel text

> "**Figure 55** Distribution of proposal rewards on 2239F "Colorful Works". Columns show Muse Spark 1.3, Claude Opus 5.5 and GPT-6 Luna. Rows show plain-prompt versus ban IID answers, and proposals of the Metropolis harness at the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (all walkers, without the shared starting programs). Densities are per unit of reward in bins of width 0.05, normalized over all valid answers of a series, including those outside the plotted range; the dashed line marks the reference solution's speed ( _R_ = 0)."

> "**Figure 56** Distribution of proposal rewards on 2223E "Zhily and Permutation". Columns show Muse Spark 1.3, Claude Opus 5.5 and GPT-6 Luna. Rows show plain-prompt versus ban IID answers, and proposals of the Metropolis harness at the coldest and hottest temperature, _T_ = 0 and _T_ = 1 (all walkers, without the shared starting programs). Densities are per unit of reward in bins of width 0.05, normalized over all valid answers of a series, including those outside the plotted range; the dashed line marks the reference solution's speed ( _R_ = 0)."

> "**Figure 57** Metropolis dynamics on 2239F "Colorful Works" as a function of valid steps, for each model (columns) and temperature (colors), 8 walkers per temperature. The first row shows the walkers' mean incumbent reward (solid) and mean best reward (dashed) at every temperature; the second row the gap between the two at every temperature (zero at _T_ = 0); the third row the share of proposals accepted over the trailing 16 steps."

> "**Figure 58** Metropolis harness versus memoryless sampling on 2239F "Colorful Works", for each model (columns). (a–c) Mean best reward _R_ ^ ( _C_ ) of Metropolis at each temperature _T_ (color) and of IID sampling with the plain prompt (black) and the two bans (gray); each curve is the mean over 8 walkers or runs of the best reward within the first _C_ valid steps. (d–f) Gap _δ_ ( _C_ ) = _R_ ^ Met( _C_ ) _−_ _R_ ^ IID( _C_ ) to the plain prompt. Bands in (a–f) are _±_ 1 standard error across walkers and runs. (g–i) Iso-reward compute efficiency _C_ IID( _R_ ^ ) _/C_ Met( _R_ ^ ), where for Metropolis each target reward _R_ ^ uses the temperature that reaches it first, and _C_ IID is the number of distinct draws from the pool of all 8,192 valid plain answers whose expected best reaches _R_ ^, up to the highest reward reached within 2,048 draws, from _C_ Met = 2 on (at _C_ Met = 1 the walkers are still at their starting programs); where Metropolis passes that reward, the triangle and arrow mark the lower bound 2 _,_ 048 _/C_ Met on the efficiency."

> "**Figure 59** Metropolis dynamics on 2223E "Zhily and Permutation" as a function of valid steps, for each model (columns) and temperature (colors), 8 walkers per temperature. The first row shows the walkers' mean incumbent reward (solid) and mean best reward (dashed) at every temperature; the second row the gap between the two at every temperature (zero at _T_ = 0); the third row the share of proposals accepted over the trailing 16 steps."

> "**Figure 60** Metropolis harness versus memoryless sampling on 2223E "Zhily and Permutation", for each model (columns). (a–c) Mean best reward _R_ ^ ( _C_ ) of Metropolis at each temperature _T_ (color) and of IID sampling with the plain prompt (black) and the two bans (gray); each curve is the mean over 8 walkers or runs of the best reward within the first _C_ valid steps. (d–f) Gap _δ_ ( _C_ ) = _R_ ^ Met( _C_ ) _−_ _R_ ^ IID( _C_ ) to the plain prompt. Bands in (a–f) are _±_ 1 standard error across walkers and runs. (g–i) Iso-reward compute efficiency _C_ IID( _R_ ^ ) _/C_ Met( _R_ ^ ), where for Metropolis each target reward _R_ ^ uses the temperature that reaches it first, and _C_ IID is the number of distinct draws from the pool of all 8,192 valid plain answers whose expected best reaches _R_ ^, up to the highest reward reached within 2,048 draws, from _C_ Met = 2 on (at _C_ Met = 1 the walkers are still at their starting programs); where Metropolis passes that reward, the triangle and arrow mark the lower bound 2 _,_ 048 _/C_ Met on the efficiency."

Remaining body text for these figures in the chunk is fragmented axis labels, legends, and page numbers (for example IID prompt labels "plain", "Ban (cin/cout)", "Ban (64-bit words)" / "Ban (nested vector)", Metropolis temperatures "_T_ = 0", "_T_ = 0.1", "_T_ = 0.3", "_T_ = 0.6", "_T_ = 1", "incumbent best so far", "Valid steps _t_", "Compute _C_", "Target reward"), without additional complete claims.

## Prompts C.8.3
**Covers:** section C.8.3 Prompts

> "Every request begins with the task context (Prompt C.8.1), which ends with the problem statement. A plain IID request is the task context alone. A ban request is the task context, a blank line and the ban (Prompts C.8.3 to C.8.5). A walker's starting program comes from plain requests; every proposal request of a walker appends the feedback template (Prompt C.8.2) to the task context, filled in with the walker's current incumbent."
