[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Background: PTQ Methods for Quantized LLM Serving
**In one sentence:** Quantized serving maps weights and activations to low-bit codes behind fixed kernels, and PTQ recipes combine four choices — transformation, rounding, scales/tuning, and calibration data — to minimize per-layer output error.
## Key points
- Quantization maps a value group x to b-bit codes with scale s and zero point z per Equation (1); symmetric formats use signed codes without z, and NVFP4 rounds to 4-bit floats instead of integers.
- Notation WxAy means x-bit weights and y-bit activations; the chunk cites Table 1 as listing the four formats but gives no table body.
- A quantized linear layer computes Y ≈ Q(X)Q(W)ᵀ, with Q(W) stored in the checkpoint and Q(X), if any, computed on the fly.
- Kernels differ by operand: W4A16/W3A16 dequantize weights to BF16 in registers (saves memory traffic, not arithmetic); W4A8 also quantizes activations per token to FP8, the only type vLLM's W4A8 kernel takes; NVFP4 W4A4 uses 4-bit floats with one scale per 16 values multiplied directly by Blackwell tensor cores.
- Each kernel fixes the precision of the scales (e.g. FP8 at W4A8), which a quantizer must match exactly.
- PTQ quantizes a trained model without retraining on small calibration texts, minimizing per-layer output error ‖XWᵀ − XQ(W)ᵀ‖ per Equation (3); a recipe chooses transformation, rounding method, scales/tuning, and calibration data.
- Combining steps in sequence (e.g. rotation followed by GPTQ) is often more accurate than any single method, but steps treating the same error overlap so the best combination cannot be predicted from each method alone.
---
## Quantized LLM serving
**Covers:** §2.1 Quantized LLM Serving

Quantization lowers serving memory and compute: smaller weights fit on fewer GPUs and speed up weight-read-bound decoding; quantized activations let matrix multiplications use faster tensor cores, speeding compute-bound prefill and large-batch decoding.

Quantization formula (Eq. 1):

> Q(x) = s clamp(xs + z, 0, 2ᵇ − 1) − z

Notation: "We write WxAy for x-bit weights and y-bit activations, and Table 1 lists our four formats."

Quantized matmul (Eq. 2):

> Y ≈ Q(X) Q(W)ᵀ

where "Q(W) is stored in the checkpoint and Q(X), if any, is computed on the fly."

Kernel behavior per chunk:
- W4A16 and W3A16: "the kernel dequantizes the weights to BF16 in registers, which saves memory traffic but not arithmetic".
- W4A8: "the activations are also quantized per token to FP8 ..., the only type that vLLM's W4A8 kernel takes."
- NVFP4 W4A4: "both operands are 4-bit floats with one scale per 16 values, which Blackwell tensor cores multiply directly".
- "Each kernel also fixes the precision of the scales, such as FP8 at W4A8, and a quantizer must match it exactly."

## PTQ methods: the four recipe choices
**Covers:** §2.2 Post-Training Quantization Methods

"Post-training quantization (PTQ) quantizes a trained model without retraining it, using only a small set of calibration texts. Most methods work one linear layer at a time and minimize its output error on the calibration inputs X" (Eq. 3):

> min over Q(W): ‖XWᵀ − X Q(W)ᵀ‖ (Frobenius norm)

"A recipe makes four choices: a transformation, a rounding method, the scales and their tuning, and the calibration data."

### Transformations
Since XWᵀ = (XT⁻¹)(WTᵀ)ᵀ "for any invertible T, a transformation can reshape both operands without changing the output, for example to tame the outliers in a few activation channels."
- Diagonal T rescales channels: "SmoothQuant moves outliers from the activations into the weights", and "AWQ scales up the weight channels that meet large activations, protecting them from rounding".
- Orthogonal T such as Hadamard rotation "mixes all channels so that none stands out".
- "ParoQuant combines learned pairwise rotations with channel scaling".

### Rounding
"Rounding each weight to the nearest code ignores how the errors of different weights add up in the output."
- GPTQ "solves Equation (3) approximately: it rounds one column at a time and updates the columns not yet rounded to cancel the error, using the second-order statistics XᵀX of the calibration inputs."
- "Learned rounding, such as AutoRound and GSQ, instead learns the rounding of each weight by gradient descent, at a higher cost."

### Scales and tuning
"A larger scale covers the extreme values but rounds the others coarsely, so clipping searches for the scale that best balances the two."
"Since Equation (3) cannot see errors that build up across layers, tuning methods train the scales so that the quantized model matches the original, block by block or by distillation."

### Calibration data
"Every statistic above comes from the calibration inputs, so their choice alone changes the accuracy of the result. Generic text is the default, and text that the original model generates (self-generated data) can work better."

### Combining the steps
"Because each choice removes a different error, applying them in sequence, for example a rotation followed by GPTQ, is often more accurate than any single method. Yet steps that treat the same error overlap, so the best combination cannot be predicted from each method alone."
