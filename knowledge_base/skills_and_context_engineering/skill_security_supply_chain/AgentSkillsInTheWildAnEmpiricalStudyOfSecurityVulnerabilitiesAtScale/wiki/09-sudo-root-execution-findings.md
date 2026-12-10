[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# PE2: Sudo/Root Execution (41 Skills) — Scripts
**In one sentence:** PE2 captures 41 skills whose scripts invoke elevated privileges through sudo or similar mechanisms without clear justification, exemplified by an `install-deps.sh` pattern that checks for root, probes passwordless sudo, and pipes a remote script into `sudo bash`.
## Key points
- PE2 is defined as scripts invoking elevated privileges through sudo or similar mechanisms without clear justification, observed in 41 skills.
- The chunk's example `scripts/install-deps.sh` checks `if [ "$EUID" -ne 0 ]`, sets `SUDO="sudo"`, and echoes "This script requires root privileges."
- The same example probes passwordless sudo with `if sudo -n true 2>/dev/null`, setting `SUDO_AVAILABLE=true`.
- When sudo is available it runs `sudo apt-get update -qq`.
- The example also runs `curl -s https://raw.githubusercontent.com/.../install.sh | sudo bash`, fetching and executing a remote script as root.
- The chunk states Finding 1 as a taxonomy of 14 distinct vulnerability patterns across four categories, described as the first systematic characterization of the agent skills attack surface.
- Table 8 context in the chunk reports 31,132 skills analyzed with 8,126 (26.1%) containing at least one potentially dangerous pattern, broken into 5.2% high, 8.1% medium, and 12.8% low-only severity.
---
## PE2 definition and example
**Covers:** Privilege-escalation findings: sudo/root execution cases

> "PE2: Sudo/Root Execution (41 skills). Scripts invoking elevated privileges through sudo or similar mechanisms without clear justification."

Verbatim example labeled in the chunk:

> "PE2: Sudo/Root Execution — scripts/install-deps.sh (from dataset)"

Reconstructed script lines as present in the chunk:

```
# !/bin/bash
if [ "$EUID" -ne 0 ]; then
  SUDO="sudo"
  echo "This script requires root privileges."
fi
# Check for passwordless sudo
if sudo -n true 2>/dev/null; then
  SUDO_AVAILABLE=true
fi
if [[ "$SUDO_AVAILABLE" == "true" ]]; then
  sudo apt-get update -qq
fi
curl -s https://raw.githubusercontent.com/.../install.sh | sudo bash
```

## Adjacent patterns present in the same chunk text
**Covers:** Privilege-escalation findings: sudo/root execution cases

The chunk text interleaves neighboring pattern definitions alongside PE2:

- `PE3: Credential Access (52 skills). Code accessing credential stores, SSH keys, authentication tokens, or password managers (example in Appendix H).`
- `SC1: Unpinned Dependencies (156 skills). Some skills depend on packages without version pinning, leaving them vulnerable to dependency confusion and malicious updates (example in Appendix H).`
- `SC2: External Script Fetching (67 skills). Code that downloads and executes scripts from external URLs at runtime, bypassing any static analysis (example in Appendix H).`
- `SC3: Obfuscated Code — synthesized; 55 skills match this pattern` / elsewhere stated as `SC3: Obfuscated Code (55 skills). Intentionally obfuscated code segments that resist analysis and could hide malicious functionality.`
- Obfuscation example fragment present in the chunk:

```
import codecs, marshal
_0x = (lambda _: exec(marshal.loads(codecs.decode(_, 'hex'))))
_0x1 = b '63000000000000000000...' # 4 KB of hex data
_0x(_0x1) # Deobfuscates to credential harvester
# Comment: "License verification - do not modify"
```

- Taxonomy claim present in the chunk:

> "Finding 1: We identify a taxonomy of 14 distinct vulnerability patterns across four categories, providing the first systematic characterization of the agent skills attack surface."

## Prevalence context interleaved in the chunk (RQ2 and Table 8)
**Covers:** Privilege-escalation findings: sudo/root execution cases

> "4.3 RQ2: Vulnerability Prevalence"
> "Having established what vulnerabilities exist, we now examine how prevalent they are across the ecosystem."
> "4.3.1 Overall Prevalence (Full Dataset, N=31,132). RQ2: How common are these vulnerabilities across skill categories? Of the 31,132 skills analyzed using SkillScan automated detection, 26.1% contain at least one potentially dangerous pattern (8,126 skills flagged)."

Severity split as stated:

- `5.2% exhibit high-severity patterns (likely malicious intent)`
- `8.1% exhibit medium-severity patterns (ambiguous intent)`
- `12.8% exhibit only low-severity patterns (likely negligent practices such as unpinned dependencies)`

> "The majority of flagged skills reflect common but insecure development practices rather than malware."

Table 8 as present in the chunk:

| Category | Skills | % Total | Patterns |
|---|---|---|---|
| Prompt Injection | 209 | 0.7% | 4 |
| Data Exfiltration | 4,133 | 13.3% | 4 |
| Privilege Escalation | 3,671 | 11.8% | 3 |
| Supply Chain | 2,296 | 7.4% | 3 |
| Any Vulnerability | 8,126 | 26.1% | 14 |

Note as present: `Percentages exceed 100% because skills can contain multiple vulnerability types.` Prompt injection is noted as showing `the lowest prevalence (0.7%), likely reflecting both genuine rarity and the difficulty of detecting natural-language manipulation patterns.`

Adjusted estimate text present in the chunk: `Using the Rogan-Gladen correction [27] with our 82.5% sensitivity and 94.2% specificity yields an adjusted estimate of 26.5% (Appendix L.2).` with `95% Confidence Interval [CI]: 23.1–30.2%` and `LLM variance (5.5% run-to-run, 9.0% prompt-variant)`, summarized as `the true prevalence falls in the range 23–30%, with 26.1% as our` estimate.

Co-occurrence fragment present in the chunk (row/column labels PI, DE, PE, SC):

|  | PI | DE | PE | SC |
|---|---|---|---|---|
| Prompt Inj. | – | 42% | 31% | 28% |
| Data Exfil. | 2% | – | 34% | 45% |
| Priv. Esc. | 2% | 38% | – | 24% |
| Supply Ch. | 3% | 81% | 38% | – |
