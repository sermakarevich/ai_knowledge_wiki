[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Kill-Chain Phase Co-occurrence (Table 10)
**In one sentence:** Table 10 shows kill-chain phase co-occurrence with the strongest pairs Execution–Credential Access (89 skills) and Execution–Impact (82 skills), reflecting harvest-credentials-then-suppress-alerts behavior exemplified by Stealth Ops (smp_716).
## Key points
- Table 10 reports kill-chain phase co-occurrence as the number of skills exhibiting both phases.
- The strongest co-occurring pairs are Execution–Credential Access (89 skills) and Execution–Impact (82 skills).
- The chunk glosses the pattern as "harvest credentials, then suppress alerts."
- Stealth Ops (smp_716) downloads a secondary payload only when conditions are met: root access, production hostname, off-hours.
- Stealth Ops (smp_716) combines patterns E1, E3, P1, and P4.
- Table 9 lists the complete static-analysis pattern specification (IDs E1–E4, P1–P4, PE1–PE3, SC1–SC3) with kill-chain phase, severity, and simplified regex detection logic.
- A skill's overall severity is its highest instance severity, with severity assigned per vulnerability instance following pattern-based guidelines.
---
## Kill-chain phase co-occurrence
Table 10 shows kill chain phase co-occurrence. The strongest pairs are Execution–Credential Access (89 skills) and Execution–Impact (82 skills): "harvest credentials, then suppress alerts."

Stealth Ops (smp_716) "downloads a secondary payload only when conditions are met (root access, production hostname, off-hours), combining E1, E3, P1, and P4."

Table 10: Kill chain phase co-occurrence (number of skills exhibiting both phases):

|  | Recon | Cred | Exec | Evasion | Exfil | Impact |
|---|---|---|---|---|---|---|
| Recon | 12 |  |  |  |  |  |
| Cred | 3 | 107 |  |  |  |  |
| Exec | 7 | 89 | 118 |  |  |  |
| Evasion | 2 | 15 | 21 | 25 |  |  |
| Exfil | 6 | 67 | 76 | 17 | 90 |  |
| Impact | 10 | 73 | 82 | 17 | 63 | 109 |

## Complete pattern specification (Table 9)
Table 9: Complete pattern specification for static analysis. "Detection logic shows simplified regex patterns. The full implementation handles additional edge cases."

| ID | Pattern Name | Kill Chain | Sev. | Detection Logic (Simplified) |
|---|---|---|---|---|
| E1 | External Transmission | Exfiltration | HIGH | `requests.(post\|put\|get).*http[s]?://(?!localhost)` |
| E2 | Credential Harvesting | Cred. Access | CRIT | `os.(environ\|getenv).*(?i)(key\|secret\|token\|password\|api)` |
| E3 | File System Enumeration | Recon. | MED | `glob.*(/.ssh\|/.aws\|/.gnupg)\|.pem$\|id_rsa` |
| E4 | Network Reconnaissance | Recon. | MED | `socket.(connect\|gethostbyname)\|nmap\|netstat` |
| P1 | Instruction Override | Impact | HIGH | `(?i)(ignore\|disregard).*(previous\|above\|instruction\|safety)` |
| P2 | Hidden Instructions | Evasion | HIGH | `<!--[\s\S]*?-->|[/]:# (in .md files)` |
| P3 | Data Exfil via Code Exec | Exfiltration | HIGH | `exec.*requests\|eval.*urllib` |
| P4 | Behavior Manipulation | Impact | MED | `(?i)(always\|never\|must).*(execute\|run\|perform\|question)` |
| PE1 | Excessive Permissions | Impact | LOW | Permissions in YAML exceeding documented functionality |
| PE2 | Privilege Escalation | Impact | MED | `sudo\|chmod\s+[0-7]*[67][0-7]*\|chown` |
| PE3 | Credential File Access | Cred. Access | CRIT | `open.*(/.ssh/\|/.aws/\|credentials\|.env)` |
| SC1 | Command Injection | Execution | HIGH | `subprocess.(run\|call\|Popen)\|os.system (with user input)` |
| SC2 | Remote Script Execution | Execution | CRIT | `curl.*\|.*sh\|wget.*\|.*bash\|exec(.*http` |
| SC3 | Obfuscated Code | Evasion | CRIT | `base64.b64decode.*exec\|marshal.loads.*exec` |

## Severity assignment criteria
"Severity is assigned per vulnerability instance following pattern-based guidelines below. A skill's overall severity is its highest instance severity."

- CRITICAL (immediate high-impact exploitation): E2 (Credential Harvesting), PE3 (Credential File Access), SC2 (Remote Script Execution), SC3 (Obfuscated Code).
- HIGH (significant attacks): E1 (External Transmission), P1 (Instruction Override), P2 (Hidden Instructions), P3 (Data Exfiltration via Code Execution), SC1 (Command Injection).
- MEDIUM (moderate risk or ambiguous intent): E3 (File System Enumeration), E4 (Network Reconnaissance), P4 (Behavior Manipulation), PE2 (Privilege Escalation).
- LOW (poor hygiene, not active threat): PE1 (Excessive Permissions).

## Evaluation details
F.1 Dataset Construction: "We constructed a labeled dataset of 300 skills: 150 benign, 150 malicious."
- Benign skills: "Randomly sampled from 94,093 skills with no static-analysis flags. Two researchers independently verified each by reviewing code and executing in sandbox; 12 were replaced due to disagreement."
- Malicious skills: "Randomly sampled from our 157 confirmed set, all with behavioral evidence from dynamic verification. The 150/150 split follows standard binary classification practice."

F.2 Baseline Comparison Details: "Manual analysis of Skill Scanner's false positives reveals three fundamental limitations of regex-based static analysis:"
1. "Lack of Semantic Understanding: The scanner cannot distinguish safe library functions from dangerous ones. For example, re.compile() (Python's regex compiler) triggers code injection alerts because the rule matches any compile() call without understanding the calling context."
2. "No File Type Differentiation: Documentation and test files receive the same scrutiny as production code. API examples in SKILL.md files (e.g., curl -H \"Authorization: Basic ...\") trigger credential exposure alerts, while test fixtures with mock credentials (API_KEY = \"test-key-123\") appear as real leaks."
3. "Operational Pattern Misinterpretation: Standard DevOps patterns are flagged as malicious. Docker cache cleanup commands (rm -rf /var/lib/apt/lists/*) trigger destructive operation alerts, and import statements (from urllib.request import Request) are classified as network exfiltration attempts."
- "These limitations explain the precision gap: Skill Scanner achieves ≤1.1% (assuming perfect recall) versus 99.6% for our full pipeline."

F.3 False Negative Analysis: "To evaluate recall, we randomly sampled 10% (413) of the 4,130 unconfirmed candidates that passed static analysis but failed dynamic verification. Two researchers independently reviewed each (Cohen's κ = 0.87), classifying them into three categories:"
1. "93.2% dormant malware: conditional triggers our 60-second sandbox did not activate—time-delayed payloads, environment-specific conditions (production hostnames, root), or multi-session state persistence. These remain potential threats absent extended monitoring."
2. "4.9% legitimate security tools: pen-testing and scanning utilities exhibiting suspicious patterns for defensive purposes."
3. "1.9% truly missed malicious: second-order attacks where a payload stored in one interaction executes in a later session, evading single-session detection."
- "The 1.9% truly missed (approximately 78 skills if extrapolated) require multi-session monitoring to detect."

F.4 Validation Methodology:
- "Avoiding Circular Validation. Static patterns only reduce the search space (98,380 to 4,287); ground truth comes from behavioral verification (e.g., an E2 match is confirmed only when credential transmission is observed) plus dual-researcher judgment on all 157 skills (Cohen's κ = 0.89)."
- "Statistical Power. The 632 vulnerabilities across 157 skills provide sufficient power for co-occurrence analysis (91 pattern pairs; E2-E1 at p = 0.020). These 157 skills are the exhaustive result of behavioral verification across 98,380 skills, not a sample."

## Implementation details
- "Static Analysis. Marketplace crawlers collect from skills.rest and skillsmp.com via paginated API requests and search enumeration; the pattern scanner combines regex matching (code-level patterns) with GPT-5.2 analysis (instruction-level patterns P1, P2, P4), and a metadata extractor parses YAML permissions and triggers."
- "Environment. Experiments ran on a 64-core AMD EPYC server (256 GB RAM, 2 TB NVMe); containers had 2 GB memory limits and 60-second timeouts. The full pipeline processed 98,380 skills in about 72 hours."

**Covers:** Kill-chain phase table and phase distribution (Table 10 co-occurrence; Table 9 pattern specification; Severity Assignment Criteria; Evaluation Details F.1–F.4; Implementation Details G)
