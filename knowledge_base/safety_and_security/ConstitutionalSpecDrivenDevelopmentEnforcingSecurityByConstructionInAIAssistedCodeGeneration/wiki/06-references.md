> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# References
**In one sentence:** The paper grounds constitutional spec-driven development in 14 prior sources spanning AI code-generation security risks, CWE/OWASP/PCI standards, design-by-contract and Constitutional AI foundations, LLM evaluation, and recent agentic-coding security studies plus the Spec Kit framework.
## Key points
- Pearce et al. (2022) in Proc. IEEE Symposium on Security and Privacy (S&P) assessed the security of GitHub Copilot's code contributions.
- Perry et al. (2023) in Proc. ACM Conference on Computer and Communications Security (CCS) asked whether users write more insecure code with AI assistants.
- MITRE Corporation (2025) CWE Top 25 Most Dangerous Software Weaknesses (https://cwe.mitre.org/top25/) and OWASP Foundation (2021) OWASP Top Ten Web Application Security Risks provide the standards basis.
- PCI Security Standards Council Payment Card Industry Data Security Standard v4.0 (2022) and Jones, Bradley, and Sakimura JSON Web Token (JWT), RFC 7519, IETF (2015) supply compliance and token-format references.
- Chen et al. (2021) arXiv:2107.03374 evaluated large language models trained on code, while GitHub (2024) The State of the Octoverse: AI in Software Development reports AI in software development.
- Meyer (1992) "Applying design by contract," IEEE Computer 25(10):40–51, and Meyer (1997) Object-Oriented Software Construction, Prentice Hall 2nd edition, ground the design-by-contract foundation.
- Bai et al. (2022) arXiv:2212.08073 "Constitutional AI: Harmlessness from AI Feedback" provides the constitutional-AI precedent.
- Zhou et al. (2025) arXiv:2512.03262 on vibe-coding safety, Liu et al. (2026) arXiv:2601.10338 on agent skills vulnerabilities at scale, and Speckit (2026) Spec Kit framework (https://github.com/github/spec-kit) cover recent agent-generated-code risks and tooling.
---
## References
**Covers:** References cited by the paper

The chunk lists 14 references (p. 17):

1. H. Pearce, B. Ahmad, B. Tan, B. Dolan-Gavitt, and R. Karri. Asleep at the keyboard? Assessing the security of GitHub Copilot's code contributions. In _Proc. IEEE Symposium on Security and Privacy (S&P)_, 2022.
2. N. Perry, M. Srivastava, D. Kumar, and D. Boneh. Do users write more insecure code with AI assistants? In _Proc. ACM Conference on Computer and Communications Security (CCS)_, 2023.
3. MITRE Corporation. 2025 CWE top 25 most dangerous software weaknesses, 2025. `https://cwe.mitre.org/top25/`.
4. PCI Security Standards Council. Payment Card Industry Data Security Standard v4.0, 2022.
5. M. Chen et al. Evaluating large language models trained on code. _arXiv preprint arXiv:2107.03374_, 2021.
6. GitHub. The state of the Octoverse: AI in software development, 2024.
7. B. Meyer. Applying design by contract. _IEEE Computer_, 25(10):40–51, 1992.
8. B. Meyer. _Object-Oriented Software Construction_. Prentice Hall, 2nd edition, 1997.
9. Y. Bai et al. Constitutional AI: Harmlessness from AI feedback. _arXiv preprint arXiv:2212.08073_, 2022.
10. OWASP Foundation. OWASP top ten web application security risks, 2021.
11. M. Jones, J. Bradley, and N. Sakimura. JSON Web Token (JWT). _RFC 7519_, IETF, 2015.
12. Y. Zhou, X. Liu, Y. Li, Y. Wan, and Y. Liu. Is vibe coding safe? Benchmarking vulnerability of agent-generated code in real-world tasks. _arXiv preprint arXiv:2512.03262_, 2025.
13. Y. Liu, W. Wang, R. Feng, Y. Zhang, G. Xu, G. Deng, Y. Li, and L. Zhang. Agent skills in the wild: An empirical study of security vulnerabilities at scale. _arXiv preprint arXiv:2601.10338_, 2026.
14. Speckit. Speckit: Constitutional spec-driven development framework for AI-assisted code generation, 2026. `https://github.com/github/spec-kit`.
