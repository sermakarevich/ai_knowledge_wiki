# **4.** **Outcome** **&** **Shared-Context** **Writeback:** Converted

**4.** **Outcome** **&** **Shared-Context** **Writeback:** Converted an isolated-replay artifact (blocked pre-merge, thus zero

post-merge rollbacks on `Slime` ) into a verified autograd guard contributing to the 6-merge paired whole-step
speedup (1 _._ 40 _×_ step / 1 _._ 53 _×_ non-env) and the 10-merge stack’s 6 _._ 58 _×_ Megatron actor replay (118 _._ 1 _→_ 17 _._ 94 s,
peak VRAM 70 _._ 4 _→_ 45 _._ 8 GiB, _−_ 24 _._ 6 GiB) and 2 _,_ 928 _._ 2 s whole-step.

28
