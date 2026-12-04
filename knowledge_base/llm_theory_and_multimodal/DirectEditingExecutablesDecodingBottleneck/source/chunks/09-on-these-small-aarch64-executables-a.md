# On these small AArch64 executables, a

On these small AArch64 executables, a model can edit the bytes directly. For RQ1, the listing raises
the runs solved for five of the six models, and one of them, DeepSeek-V4.1-Flash, solves nearly all its runs
with it; the sixth, Claude Opus 5.5, solves nearly all its runs with the bits only. Source information changes
the runs solved for these two models, in both cases with the bits only. For RQ2, the runs solved depend on
the kind of change: with the bits only, five models solve data tasks far more often than instruction tasks,
and with the listing, four models rarely solve tasks that insert new logic. For RQ3, most unsolved runs fail
before the hidden tests. Among those that reach the tests, the two models with the most such runs fail
mostly at locating with the bits only, and four models fail mostly at writing with the listing.
    The results separate two bottlenecks. The first, the decoding bottleneck, is turning the bits into in-
structions: the listing reduces it for five models and nearly closes it for DeepSeek-V4.1-Flash. The second
is producing a complete, applicable and correct edit once the instructions are given: with the listing, four
models leave most runs unsolved. The failures of Claude Opus 5.5 sit in single bits of an encoding and point
to the tasks that may stay hard, listed in Section 5.2.
    The results also suggest four elements of a method for direct editing, which Section 5.1 states: the listing
first, a byte-order check, edits measured against the compiler’s bytes and an output limit set high enough.
The elements come from observing every task of the study, so the next step is to test the method on tasks
that the observation did not use, on larger executables and on the tasks that may stay hard.

                                                       21
CRediT authorship contribution statement

   Camilo Chacón Sartori: Conceptualization, Methodology, Software, Investigation, Formal analysis,
Writing – original draft, Writing – review & editing.

Declaration of competing interest

   The author declares no known competing financial interests or personal relationships that could have
appeared to influence the work reported in this paper.

Funding

   This research did not receive any specific grant from funding agencies in the public, commercial, or
not-for-profit sectors.

Data availability

   The tasks with their hidden tests, the executables and their disassembler listings, the 6,000 stored runs,
the 250 control runs of Section 4.5 and all scripts are deposited in a public archive, anonymised for review,
at https://doi.org/10.5281/zenodo.24449739; the de-anonymised archive replaces it upon acceptance.
The code is released under the MIT licence and the data under CC BY 4.0. Supplementary Figure S3
shows the archive’s structure, the map from each table and figure of the paper to the file and the script
behind it, and the reproduction path: one command regenerates every result table and figure from the stored
runs, offline and with no API key, byte-identical to the copies the archive ships. With Python 3 alone it
regenerates all of them except Figure 12 and Supplementary Tables S2 to S7; with its option --stats it
regenerates these too, which need four Python packages at versions the archive pins and a disassembler that
reads AArch64.

Declaration of generative AI and AI-assisted technologies in the manuscript preparation pro-
cess

    During the preparation of this work the author used Claude (Anthropic) to write the code that runs and
analyses the experiments and draws the figures, and to polish the prose. After using this tool, the author
reviewed and edited the content as needed and takes full responsibility for the content of the published
article.

References

 [1] M. Wenzl, G. Merzdovnik, J. Ullrich, E. Weippl, From Hack to Elaborate Technique—A Survey on
     Binary Rewriting, ACM Computing Surveys 52 (2019) 1–37. doi:10.1145/3316415.

 [2] H. Dai, S. Priyadarshan, A. Imran, R. Wang, A. Bianchi, Scribe: Practical Static Binary Patching
     via Binary-Aware Recompilation of Decompiled Code, in: 2026 IEEE 11th European Symposium on
     Security and Privacy (EuroS&P), IEEE, 2026, pp. 1218–1234. doi:10.1109/eurosp68448.2026.00079.
 [3] G. J. Duck, X. Gao, A. Roychoudhury, Binary rewriting without control flow recovery, in: Proceedings
     of the 41st ACM SIGPLAN Conference on Programming Language Design and Implementation, ACM,
     2020, pp. 151–163. doi:10.1145/3385412.3385972.
 [4] E. Schulte, M. D. Brown, V. Folts, A Broad Comparative Evaluation of x86-64 Binary Rewriters,
     in: Proceedings of the 15th Workshop on Cyber Security Experimentation and Test, ACM, 2022, pp.
     129–144. doi:10.1145/3546096.3546112.
                                                     22
 [5] X. Ma, X. Du, C. Li, J. Meng, X. Fang, W. Ding, Z. Zheng, How Do Large Language Models Perform
     in Deep Learning Code Generation? An Empirical Study, ACM Transactions on Software Engineering
     and Methodology (2026). doi:10.1145/3816024.
 [6] F. Vallecillos-Ruiz, A. Grishina, M. Hort, L. Moonen, Assessing the Latent Automated Program Repair
     Capabilities of Large Language Models Using Round-Trip Translation, ACM Transactions on Software
     Engineering and Methodology 35 (2026) 1–37. doi:10.1145/3771922.
 [7] M. Abdollahi, K. R. Tasnia, S. K. Saha, J. Yang, S. Wang, H. Hemmati, Demystifying Errors in LLM
     Reasoning Traces: An Empirical Study of Code Execution Simulation, ACM Transactions on Software
     Engineering and Methodology (2026). doi:10.1145/3819239.

 [8] X. Shang, Z. Fu, S. Cheng, G. Chen, G. Li, L. Hu, W. Zhang, N. Yu, An empirical study on the
     effectiveness of large language models for binary code understanding, Empirical Software Engineering
     31 (2025). doi:10.1007/s10664-025-10748-5.
 [9] Q. Li, B. Li, C. Gao, S. Gao, Z. Li, Y. Xiao, C. Li, B. Luo, Empirical Study of Code Large Lan-
     guage Models for Binary Security Patch Detection, ACM Transactions on Software Engineering and
     Methodology (2026). doi:10.1145/3822506.
[10] H. Tan, Q. Luo, J. Li, Y. Zhang, LLM4Decompile: Decompiling Binary Code with Large Language
     Models, in: Proceedings of the 2024 Conference on Empirical Methods in Natural Language Processing,
     Association for Computational Linguistics, 2024, pp. 3473–3487. doi:10.18653/v1/2024.emnlp-main.
     203.

[11] Y. Cui, Z. Gao, S. Qin, Y. Wang, J. Wang, X. Luo, P. Zhou, C. Zhang, PCodeTrans: Translate
     Decompiled Pseudocode to Trace-Level Equivalent Source Code, in: Proceedings of the 41st IEEE/ACM
     International Conference on Automated Software Engineering, ACM, 2026, pp. 1715–1727. doi:10.
     1145/3832783.3837432.
[12] C. Cummins, V. Seeker, D. Grubisic, B. Roziere, J. Gehring, G. Synnaeve, H. Leather, LLM Compiler:
     Foundation Language Models for Compiler Optimization, in: Proceedings of the 34th ACM SIGPLAN
     International Conference on Compiler Construction, ACM, 2025, pp. 141–153. doi:10.1145/3708493.
     3712691.
[13] X. Shang, G. Chen, S. Cheng, B. Wu, L. Hu, G. Li, W. Zhang, N. Yu, BinMetric: A Comprehensive
     Binary Code Analysis Benchmark for Large Language Models, in: Proceedings of the Thirty-Fourth
     International Joint Conference on Artificial Intelligence, International Joint Conferences on Artificial
     Intelligence Organization, 2025, pp. 7715–7723. doi:10.24963/ijcai.2025/858.
[14] D. Xie, Z. Zhang, N. Jiang, X. Xu, L. Tan, X. Zhang, ReSym: Harnessing LLMs to Recover Variable
     and Data Structure Symbols from Stripped Binaries, in: Proceedings of the 2024 on ACM SIGSAC
     Conference on Computer and Communications Security, ACM, 2024, pp. 4554–4568. doi:10.1145/
     3658644.3670340.
[15] N. Jiang, C. Wang, K. Liu, X. Xu, L. Tan, X. Zhang, P. Babkin, Nova: Generative Language Models for
     Assembly Code with Hierarchical Attention and Contrastive Learning, in: International Conference on
     Learning Representations (ICLR 2025), 2025. URL: https://openreview.net/forum?id=4ytRL3HJrq.
[16] A. Wei, T. Suresh, H. Tan, Y. Xu, G. Singh, K. Wang, A. Aiken, SuperCoder: Assembly Program
     Superoptimization with Large Language Models, in: Third Conference on Language Modeling, 2026.
     URL: https://openreview.net/forum?id=VsaeinNuM7.
[17] S. Wu, X. Tan, Z. Wang, R. Wang, X. Li, M. Sun, Beyond Language Models: Byte Models are Digital
     World Simulators, arXiv preprint arXiv:2402.19155, 2024. doi:10.48550/arXiv.2402.19155.

                                                     23
[18] F. Störtz, C.-A. Stan, A. Dinu, S. Servia-Rodríguez, M. Gaman, C. Miron, E. Raff, Large Byte Model:
     Teaching Language Models About Compiled Code, arXiv preprint arXiv:2606.02834, 2026. doi:10.
     48550/arXiv.2606.02834.
[19] Q. McNemar, Note on the Sampling Error of the Difference Between Correlated Proportions or Per-
     centages, Psychometrika 12 (1947) 153–157. doi:10.1007/BF02295996.

[20] W. G. Cochran, The Comparison of Percentages in Matched Samples, Biometrika 37 (1950) 256–266.
     doi:10.1093/biomet/37.3-4.256.
[21] S. Holm, A Simple Sequentially Rejective Multiple Test Procedure, Scandinavian Journal of Statistics
     6 (1979) 65–70.

[22] F. Li, V. Paxson, A large-scale empirical study of security patches, in: Proceedings of the 2017
     ACM SIGSAC Conference on Computer and Communications Security, ACM, 2017, pp. 2201–2215.
     doi:10.1145/3133956.3134072.

                                                   24
