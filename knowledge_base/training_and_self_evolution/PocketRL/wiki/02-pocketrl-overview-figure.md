> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# Figure 3: Overview of PocketRL
**In one sentence:** PocketRL combines ActGRA, which compresses gradients by projecting onto a basis fitted to layer activations, with shared 16-bit training/inference weights plus a 4-bit rounding remainder, cutting 7B training memory by 84%.
## Key points
- PocketRL has two key elements: ActGRA for gradient compression and shared 16-bit weights for training and inference with half a byte per weight for the rounding remainder.
- The paper claims a 47% to 88% lower cost per training step and 84% lower memory for 7B training, enabling 7B on one RTX 5090 and 27B on four RTX 5090s.
- PocketRL-7B is reported to match other released 7B models for $4.71, which is 8.7% of the $54 cost of the next-cheapest model.
- ActGRA projects gradient G onto r orthonormal directions Q (r << k), storing S = GQ with dr instead of dk entries, and computes S from projected activations Q^T x_t without forming G.
- Unlike LoGRA's random +/-1/sqrt(r) basis, ActGRA fits Q to activations via randomized range finder Z = (1/sqrt(N)) Omega X_fit, Z^T = QR, with N sampled token activations.
- Theory defines retention ratio rho(Q) = ||GQ||^2_F / ||G||^2_F; random basis keeps E[rho] = r/k on average, while fitted basis keeps more when activations are concentrated and reaches rho = 1 if rank(X) <= r.
- The Adam variant keeps first moment M on compressed S and one scalar second moment v_i per row, lifts update via U Q^T with scale c = k/r, uses dr + d + kr scalars vs 2dk, and refits Q every T steps with M <- M Q_old^T Q_new.
- The quantized remainder stores BF16 weight plus signed 4-bit count n_t (h(w_t)/16 units), for 2.5 bytes per weight total, and together with ActGRA and shared weights lowers 7B persistent memory from 113 GiB to 18 GiB.
---
## Figure 3 overview
**Covers:** Figure 3 panels (a)–(b) plus Section 2 intro

Verbatim caption claims in chunk:

> "Figure 3: Overview of PocketRL. (a) ActGRA projects each layer's gradient onto a basis Q fitted to its activations and lifts the update back into the full weight matrix. (b) Generation and training share the 16-bit inference weights. Training keeps a rounding remainder for each weight."

Verbatim summary of the two elements:

> "PocketRL consists of two key elements (Figure 3). The first is ActGRA, which compresses gradients by fitting projection directions to each layer's input activations, reducing the memory needed by the optimiser. The second is to use the same 16-bit weights for training and inference, with half a byte per weight to represent the rounding remainder so small updates are not lost."

Contributions listed in chunk:
- Open-source PocketRL RLVR code base; training-step cost down 47% to 88%.
- Memory use for 7B training down 84%; 7B on one RTX 5090, 27B on four RTX 5090s.
- ActGRA gradient compression retaining more than prior random projections, with theoretical analysis.
- PocketRL-7B accuracy comparable to other 7B models at less than 9% of comparable training cost; $4.71 vs $54 (8.7%, Figure 1).

## ActGRA — compressing the gradient
**Covers:** Section 2.1, Eqs. (1)–(2)

For linear layer W in R^{d x k}, gradient is sum over batch tokens t:

> "G = sum_t g_t x^T_t in R^{d x k}" (Eq. 1)

where x_t is input activation and g_t is output gradient. Standard Adam stores G plus two same-size moment buffers per matrix.

With basis Q in R^{k x r}, projected gradient coordinates:

> "S = GQ = sum_t g_t (Q^T x_t)^T in R^{d x r}" (Eq. 2)

Chunk states S needs only projected activations Q^T x_t, so G need not be formed; buffer holds dr instead of dk entries. LoGRA baseline samples each entry as "+1/sqrt(r) or -1/sqrt(r) with equal probability"; chunk says this "discards a large portion of the gradient on average."

## ActGRA — fitting the basis and theory
**Covers:** Section 2.1, Eq. (3), Propositions 1–2

Fitting method: stack N token activations into X_fit in R^{N x k}, draw r x N Gaussian Omega, compute:

> "Z = (1/sqrt(N)) Omega X_fit, Z^T = QR" (Eq. 3)

then use orthonormal Q for span of mixtures. Rationale in chunk: each row of G is a weighted sum of activations x_t and lies in their span; random mixtures emphasize directions with more squared activation norm; QR extracts that basis.

Retention ratio:

> "rho(Q) = ||GQ||^2_F / ||G||^2_F"

Proposition 1 (random basis): uniformly distributed r-dim subspace gives E[rho(Q)] = r/k, so r << k discards most squared norm on average.

Proposition 2 setup: stack all batch activations X in R^{N x k} and output gradients Gamma in R^{N x d}, so G = Gamma^T X; bound uses ||Gamma||_op and singular values sigma_j(X), with integer 1 <= q <= r-2. Chunk gives lower bound:

> "E[rho(Q)] >= 1 - (||Gamma||^2_op / ||G||^2_F) * ((r-1)/(r-q-1)) * sum_{j>q} sigma_j(X)^2"

Special case: "If rank(X) <= r, then rho(Q) = 1 almost surely." Intuition quoted: concentrated activations plus output gradients giving little weight to missed directions lets ActGRA retain most squared norm. Proofs in Appendix A; measurements in Section 3.3.

## ActGRA — optimizer update and refitting
**Covers:** Section 2.1, Eqs. (4)–(6)

Compressed Adam (Eq. 4):

> "M <- beta1 M + (1-beta1) S, v_i <- beta2 v_i + (1-beta2) (1/r) sum_{j=1}^r S_{ij}^2"

First moment on S; second moment follows LoGRA RowAdam with one scalar v_i per row. Bias-corrected M-hat, v-hat form U in R^{d x r}; update (Eq. 5):

> "W <- W - eta c U Q^T, U_i = M-hat_i / sqrt(v-hat_i + epsilon)"

with learning rate eta and c = k/r. Cost per matrix: dr + d + kr scalars vs 2dk for standard Adam.

Refit every T updates via Eq. (3) to get Q_new; carry momentum via Flora-style projection (Eq. 6):

> "M <- M Q_old^T Q_new"

v_i carried unchanged (no basis coordinates). Chunk notes any orthonormal basis for same fitted subspace gives same update, including after refit (Appendix A.3).

## Training with quantized rounding remainder
**Covers:** Section 2.2, Eq. (7), Table 1 memory claim

Problem: small RLVR updates can vanish under BF16 rounding; standard fix is FP32 master copy. PocketRL keeps BF16 w_t plus signed 4-bit count n_t in units h(w_t)/16, where h(w) is BF16 gap at magnitude w; n_0 = 0. Step-t update u_t (Eq. 7):

> "u_t = w_t + (n_t/16) h(w_t) + Delta w_t, w_{t+1} = round_BF16(u_t)"

Leftover u_t - w_{t+1} converted to units h(w_{t+1})/16 and stochastically rounded:

> "n_{t+1} = sround(16 (u_t - w_{t+1}) / h(w_{t+1}))"

Total 2.5 bytes per weight (16-bit + 4-bit). Chunk closing claim:

> "We combine ActGRA and this quantized rounding remainder in the PocketRL code base. Training and inference share the same weights to save further memory. Together, they lower the persistent memory cost of training a 7B model by 84%, from 113 GiB to 18 GiB (Table 1)."

**Covers:** Figure 3 overview diagram of the PocketRL approach (chunk 02-figure-3-overview-of-pocketrl-a; Sections 2–2.2, Eqs. 1–7, Table 1 reference).
