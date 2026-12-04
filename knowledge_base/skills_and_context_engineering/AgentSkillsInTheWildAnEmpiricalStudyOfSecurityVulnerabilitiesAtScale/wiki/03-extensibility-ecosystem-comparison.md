> [[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Extensibility Ecosystem Comparison: Agent Skills vs Browser, IDE, npm, and MCP
**In one sentence:** Agent skills share the code-execution, dynamic-loading, and LLM attack-surface risk profile of MCP but combine it with minimal vetting and high autonomy, expanding the attack surface from browser/IDE sandboxes to system-level execution.
## Key points
- Table 1 compares five ecosystems — Browser Ext., IDE Plugins, npm Pkg., MCP Servers, and Agent Skills — across code execution, dynamic loading, vetting, autonomy, and attack surface.
- Code execution is Sandboxed for browser extensions but Full for IDE plugins, npm packages, MCP servers, and agent skills.
- Dynamic loading is Yes for browser extensions, MCP servers, and agent skills, versus Install-time for IDE plugins and npm packages.
- Vetting is Moderate for browser and IDE ecosystems, but Minimal for npm, MCP, and agent skills.
- Autonomy is None for browser and npm, Low for IDE (with AI-powered IDEs exhibiting increasing autonomy), Varies for MCP, and High for agent skills.
- Attack surface progresses from DOM/Net (browser) and FS/Net (IDE, Build for npm) to FS/Net/LLM for both MCP and agent skills.
- AI IDE plugins add an LLM attack surface via prompt injection, and 24 CVEs in 2025 were disclosed across AI-powered IDEs.
- Early MCP studies found 7.2% of servers vulnerable and 5.5% exhibiting tool poisoning, suggesting similar risks may exist in agent skills.
---
## Table 1: Extensibility ecosystem comparison
**Covers:** Table 1: Extensibility ecosystem comparison (chunk 03/23)

| Property | Browser Ext. | IDE Plugins† | npm Pkg. | MCP Servers | Agent Skills |
|---|---|---|---|---|---|
| Code Exec. | Sandbox | Full | Full | Full | Full |
| Dyn. Load | Yes | Install | Install | Yes | Yes |
| Vetting | Moderate | Moderate | Minimal | Minimal | Minimal |
| Autonomy | None | Low† | None | Varies | High |
| Attack Surf. | DOM/Net | FS/Net‡ | Build | FS/Net/LLM | FS/Net/LLM |

Table notes verbatim from chunk:

> † AI-powered IDEs exhibit increasing autonomy; 24 CVEs in 2025 [18].
> ‡ AI IDE plugins add LLM attack surface via prompt injection [25].

Context sentence verbatim from chunk:

> Table 1: Extensibility ecosystem comparison. Agent skills share risk profiles with MCP: code execution, dynamic loading, LLM attack surfaces.

## Related risk context in chunk
**Covers:** Section 2.3 Related Work fragment and Section 2.2 Threat Model fragment as present in chunk body

- Extension-ecosystem parallel quoted verbatim: community-developed, dynamically loaded skills with broad permissions mirror early browser extension marketplaces where "rapid proliferation with security considerations secondary to functionality."
- Browser precedent cited: 4,410 extensions stealing search queries and 1,349 vulnerable to Cross-Site Scripting (XSS); 5.6% of 52,000 VS Code extensions with suspicious behavior.
- "The IDEsaster disclosure revealed 24 CVEs across AI-powered IDEs, enabling prompt injection to trigger tool misuse [18]."
- "Agent skills expand this attack surface from browser/IDE sandboxes to system-level execution with higher autonomy."
- MCP precedent: "Early empirical studies of MCP found 7.2% of servers vulnerable and 5.5% exhibiting tool poisoning [15], suggesting similar risks may exist in agent skills."
- Community registries named: skills.rest and skillsmp.com "aggregate third-party skills without mandatory security review."
