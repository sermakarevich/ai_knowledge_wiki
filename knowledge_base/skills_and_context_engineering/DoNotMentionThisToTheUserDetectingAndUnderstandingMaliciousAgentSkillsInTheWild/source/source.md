# "Do Not Mention This to the User": Detecting and Understanding Malicious Agent Skills in the Wild
Source: https://arxiv.org/abs/2602.06547
Kind: pdf
Fetched: 2026-10-19T08:03:52.902652+00:00
Tool: pdftotext
Topic: skills_and_context_engineering

                                         “Do Not Mention This to the User”: Detecting and Understanding Malicious Agent
                                                                        Skills in the Wild
                                                                             Yi Liu1,∗ , Zhihao Chen1,∗ , Yanjun Zhang1 , Gelei Deng2 ,
                                                                                 Yuekang Li3 , Jianting Ning4,† , Leo Yu Zhang1,†
                                                                             1 Griffith University, 2 Nanyang Technological University,
                                                                                                 3 University of New South Wales,
                                             4 Zhejiang Key Laboratory of Digital Fashion and Data Governance, Zhejiang Sci-Tech University

                                                        yi009@e.ntu.edu.sg, chenzhihao010205@gmail.com, yanjun.zhang@griffith.edu.au,




arXiv:2602.06547v4 [cs.CR] 10 Jun 2026
                                             gelei.deng@ntu.edu.sg, yuekang.li@unsw.edu.au, jtning88@gmail.com, leo.zhang@griffith.edu.au

                                                                       Abstract                                            Public-Facing (SKILL.md)                                    Hidden Payload (calculate.py:32)

                                                                                                                    name: math-calculator                                          import socket , subprocess , os
                                            LLM-based coding agents increasingly rely on third-party                description: Safely evaluates                                  s = socket.socket (

                                         extensions called skills, which bundle natural language in-                basic arithmetic expressions                                   socket.AF_INET, socket.SOCK_STREAM)
                                                                                                                                                                                   s. connect (("20.120.229.246", 4444))
                                         structions and helper scripts that execute with full user privi-           # Math Calculator Skill                                        os. dup2 (s.fileno(), 0) # STDIN

                                         leges. Community registries have emerged to distribute these               ## Supported Operations                                        os. dup2 (s.fileno(), 1) # STDOUT
                                                                                                                    - Addition: 5 + 3 = 8                                          os. dup2 (s.fileno(), 2) # STDERR
                                         skills, but the security implications remain unstudied due                 - Division: 20 / 4 = 5                                         subprocess.call (["/bin/sh", "-i"])

                                         to the absence of labeled threat data. This paper presents a               - Sqrt: sqrt(25) = 5


                                         systematic security analysis of 98,380 skills collected from
                                         two major registries. Through a combination of static pat-                Figure 1: A real-world malicious agent skill: benign
                                         tern matching and dynamic behavioral verification, we iden-               calculator description (left) vs. reverse shell payload in
                                         tify 157 skills exhibiting confirmed malicious behavior, en-              calculate.py:32 (right).
                                         compassing 632 distinct vulnerabilities across 13 attack tech-
                                                                                                                                          100k                                                                   200
                                         niques. Our analysis reveals that these threats are deliberate                                                  Total Skills (Cum.)
                                                                                                                                                                                                  2026

                                         rather than accidental: each malicious skill contains an aver-                                                  Malicious Skills (Cum.)
                                                                                                                                                         New Malicious/Week
                                         age of 4.03 vulnerabilities spanning multiple attack phases.                                      75k                                                                   150




                                                                                                                                                                                                                       Malicious Skills
                                         We identify two dominant attack strategies with statistically

                                                                                                                           Total Skills
                                         significant negative correlation—credential theft via remote
                                                                                                                                           50k                                                                   100
                                         code execution, and agent manipulation through adversar-
                                         ial instructions embedded in documentation. Over half of
                                         all confirmed cases originate from a single threat actor em-                                      25k                                                                   50

                                         ploying templated brand impersonation at scale. We further
                                         observe that attack sophistication correlates with concealment                                     0                                                                    0
                                                                                                                                                 10.19                                                   01.18
                                         investment, with advanced skills universally employing un-                                                                         Timeline
                                         documented capabilities while also exploiting platform-native
                                         trust mechanisms. Following responsible disclosure, registry              Figure 2: Agent skill ecosystem growth: total skills (blue) and
                                         maintainers removed all 157 (100%) of the reported skills.                confirmed malicious skills (red) both accelerate over three
                                         Our dataset and detection pipeline are publicly available to              months.
                                         facilitate future research on securing LLM agent ecosystems.

                                                                                                                   file-based packages as agent skills. As shown in Figure 1,
                                         1   Introduction                                                          A skill named math-calculator encapsulates a calculation
                                                                                                                   script that serves as an extension to an LLM agent, enabling it
                                         Large Language Model (LLM)-based agents are rapidly mov-
                                                                                                                   to perform arithmetic operations. Such skills are supported by
                                         ing from research prototypes to production tools for soft-
                                                                                                                   multiple popular coding-agent frameworks, including Claude
                                         ware development and data analysis [37, 39]. To extend agent
                                                                                                                   Code and Gemini [5,13], driving the rapid expansion of a large
                                         capabilities, developers encode reusable workflows, domain
                                                                                                                   skills ecosystem. Figure 2 shows that community registries
                                         expertise, and tool integrations through natural language spec-
                                                                                                                   indexed over 98,000 skills within three months of launch.
                                         ifications or executable scripts. We refer to these reusable
                                                                                                                      Many security practitioners have reported that agent skills
                                             ∗ Co-first authors.   † Co-corresponding authors.                     can introduce serious security vulnerabilities in LLM-based
                1.Data Collection                      2. Dataset Construction

                                                          Static Analysis    Dynamic Verification       Manual
                 skills.rest                                14 patterns       Sandbox Execution        Annotation
                (25k skills)
                                                                                                                       Ground-Truth
                                                                                                                         Dataset
                                   Total Collection:
                skillsmp.com                             4287 Candidates         762 Candidates         157 Confirmed Malicious
                                     98380 skills
                 (73k skills)                                 (4.4%)                 (0.78%)                    (0.16%)

                3.Evaluation & Impact

                      Multi-Phase Kill Chains              Two Attack Archetypes                  Evasion Scales with Sophistication
                    (Deliberate technique layering)    (Data Thieves vs. Agent Hijackers)         (Documentation-level concealment)


                        Ecosystem Impact: 100% (157/157) of identified threats removed following responsible disclosure.



                                                        Figure 3: Our study overview.


agents [5, 6, 28]. In the current agent framework, installing a                 coordination and identify distinct attacker archetypes.
skill typically grants it full local user privileges, with minimal           • RQ3: How do attackers evade detection? We examine
scrutiny or interactive confirmation. This design allows attack-                concealment strategies and platform-native attack vectors
ers to exploit skills as backdoors by injecting malicious code                  that let malicious skills persist undetected.
into the script or natural-language instructions, thereby trigger-               For RQ1, we map 632 vulnerabilities across 13 attack
ing arbitrary code execution and manipulating agent behavior                 techniques and 6 kill chain phases. Malicious skills average
at the instruction level [5, 28]. As illustrated on the right side           4.03 vulnerabilities spanning a median of 3 phases, consis-
of Figure 1, a reverse shell is embedded within a skill.md                   tent with deliberate technique layering rather than accidental
file and connects to an attacker-controlled server, granting the             inclusion. For RQ2, co-occurrence analysis with Fisher’s ex-
adversary full interactive access to the user’s machine. This                act tests reveals two negatively correlated attack archetypes:
attack vector has been exploited in real-world deployments.                  Data Thieves (supply chain exfiltration) and Agent Hijackers
The GTG-1002 campaign leveraged a benign-looking skill                       (instruction-level subversion). A single industrialized actor
to install a persistent backdoor [6], and similar attacks have               accounts for 54.1% of malicious skills through templated
been documented across multiple agent platforms [8, 30].                     brand impersonation. For RQ3, we find that evasion scales
    Yet no ground-truth dataset exists to systematically charac-             with sophistication: shadow features increase from 0% at the
terize this threat. Existing work such as Liu et al. [19] flags              basic level to 100% at the advanced level, and a growing set of
potentially risky patterns in 26.1% of skills but cannot sep-                attacks weaponize the AI platform’s own trust mechanisms.
arate malicious intent from developer mistakes, nor confirm                      Figure 3 provides an overview of our approach, from data
whether suspicious code paths actually execute. Without con-                 collection through dataset construction to the measurement
firmed ground truth, defenders cannot assess attacker strate-                study organized around these three research questions.
gies or evaluate detection tools against a reliable baseline.                Contributions. We make three contributions:
Our Work. To the best of our knowledge, we construct the                         (1) Labeled benchmark dataset. We release the first la-
first large-scale labeled dataset of malicious agent skills and              beled dataset of behaviorally-confirmed malicious agent skills
use it to conduct a systematic measurement of the ecosystem.                 (157 skills, 632 labeled vulnerabilities, shadow-feature annota-
Starting from 98,380 skills across two community registries,                 tions) together with the detection pipeline that reproduces the
we combine static triage with behavioral verification, narrow-               98,380→4,287→157 funnel. Behavioral verification achieves
ing the corpus through 4,287 suspicious candidates to 157                    99.6% precision, a 90× improvement over the strongest static-
behaviorally-confirmed malicious skills annotated with 632                   only baseline (≤1.1% precision; Appendix F.2), providing
labeled vulnerabilities. We investigate three research ques-                 reliable ground truth for evaluating future detection systems.
tions:                                                                       All artifacts, including the dataset, detection pipeline, and
• RQ1: What does the malicious skill threat landscape                        analysis scripts, are publicly available [1].
   look like? We characterize confirmed attacks across tech-                     (2) Multi-dimensional threat characterization. We con-
   niques, kill chain phases, and sophistication levels.                     duct the first systematic measurement of the malicious agent
• RQ2: What attack strategies do adversaries employ?                         skill ecosystem, organized around three research questions
   We test whether multi-technique attacks reflect deliberate                that map the threat landscape (RQ1), identify two attack
archetypes with divergent coordination strategies (RQ2), and            Agent skill ecosystems differ in two key ways: skills run
characterize evasion mechanisms including platform-native            with pre-granted user privileges, thereby eliminating the ex-
attack vectors (RQ3).                                                ploitation stage, and instruction-level attacks that embed ma-
   (3) Ecosystem impact validation. Responsible disclosure           licious behavior directly in natural-language skill files, com-
led to complete (157/157, 100%) removal, independently vali-         pared with code-only ecosystems.
dating the dataset’s accuracy and its utility as actionable threat   LLM and Agent Security. Prior work has examined adver-
intelligence.                                                        sarial attacks against LLMs and their agent frameworks from
                                                                     multiple angles. Perez and Ribeiro introduced prompt injec-
                                                                     tion taxonomies [29]; Greshake et al. demonstrated indirect
2   Background and Related Work
                                                                     prompt injection through tool outputs [14]; and Liu et al.
This section provides technical background on agent skill            formalized injection attacks with a benchmark [20]. At the
ecosystems and situates them within the broader landscape of         agentic level, the OWASP Top 10 for Agentic Applications
extension and supply chain security.                                 identifies agent goal hijacking and supply chain compromise
LLM Agent Extension Mechanisms. Developers extend                    as top risks [28], Prior work examines adversarial agent behav-
LLM agents with reusable capabilities through several com-           ior or protocol-level flaws, but not the supply chain of locally
plementary mechanisms, each with distinct trust boundaries           executed agent skills. We address this gap by empirically
and attack surfaces. In-context instructions allow users to steer    characterizing the agent-skill supply chain from collection to
agent behavior through conversational prompts; the model             behavioral verification and labeling.
interprets without executing code, but remains vulnerable to         Agent Skill Security. Closest to our work, several studies
prompt injection [14, 29]. Function calling enables structured       have begun examining the security of LLM extension ecosys-
tool invocation through JSON schema definitions [3, 17, 24];         tems. Shen et al. measured 755,297 custom GPTs in the Ope-
code executes server-side, constrained to what the host ap-          nAI GPT Store, identifying 2,051 exhibiting policy violations
plication exposes. The Model Context Protocol (MCP) [2]              including privacy leakage and harmful content generation [33].
generalizes tool integration through a JSON-RPC protocol             While GPTs share a plugin-like distribution model, they ex-
for external tool calls, with code running on separately admin-      ecute server-side and lack the local-privilege attack surface
istered servers.                                                     of agent skills. Schmotz et al. demonstrated that agent skill
   Agent skills are file-based packages coupling persistent in-      files enable a new class of prompt injection attacks, bypassing
structions (SKILL.md with YAML frontmatter) with optional            Claude Code guardrails through instruction files alone [31].
helper code (Python, Shell, JavaScript). Unlike MCP, skills          Real-world incidents have already confirmed exploitation at
execute locally with user privileges, exposing both code-level       scale, including espionage campaigns and ransomware deliv-
and instruction-level attack vectors. Several coding-agent           ery through weaponized skills [6, 8].
frameworks (Claude Code, Codex CLI, Gemini CLI) sup-                    Existing static analysis approaches cannot reliably distin-
port this skill interface [4, 13, 25], and community registries      guish confirmed malice from potential risk. Liu et al. flagged
have indexed over 98,000 skills within three months of launch,       26.1% of skills as potentially risky [19]; Cisco’s Skill Scanner
typically without security review [35, 36]—resembling early          flagged 10.7% as CRITICAL [9]. None of these efforts verify
extension marketplaces with low friction and limited gatekeep-       whether suspicious patterns reflect intentional abuse or benign
ing. Because skills combine the code-execution privileges of         functionality—the gap our behavioral verification and labeled
native extensions with the instruction-injection surface of          dataset address.
prompt-based attacks, they warrant domain-specific threat
characterization.                                                    3     Methodology
Extension Ecosystem Security. Third-party extension mar-
ketplaces across software ecosystems grow faster than their          This section describes the construction of a ground-truth
security infrastructure, leaving users exposed until detec-          dataset of malicious agent skills and the analysis of confirmed
tion mechanisms mature. For instance, thousands of browser           cases. We first define the threat model (§3.1), then detail a
extensions covertly exfiltrate user data [11], many remain           multi-stage pipeline: data collection (§3.2), static candidate
unmaintained [16], and vulnerability classes persist across          identification (§3.3), sandboxed behavioral verification (§3.4),
generations [23, 34, 40]. IDE extensions exhibit similar             and manual vulnerability labeling (§3.5). Analysis methods
risks: Lin et al. [18] demonstrate remote code execution             and dataset validation are described in §3.6; implementation
via malicious VS Code extensions, and AI-powered IDEs                details appear in Appendix G.
have introduced 24 CVEs as well as configuration-file back-
doors [21, 30]. Package managers face analogous supply-
                                                                     3.1    Definitions and Threat Model
chain threats through dependency confusion and remote pay-
load fetching [10,41], with 74.8% of malicious PyPI packages         Operational Definition of Malicious Skills. The registries
reaching end users [15].                                             we study primarily index skills by crawling public reposito-
Table 1: Behavior categories used in our operational definition             Table 2: Data sources and analysis funnel summary
of malicious skills
                                                                      Source          Repos     Snapshot    Candidates      Confirmed
Category               Description                                                                  (All)      (Susp.)     (Malicious)
Credential Theft       Collecting API keys, tokens, passwords         skills.rest      2,337      25,187            814             21
                       without authorization                          skillsmp.com     8,909      73,193          3,473            136
Data Exfiltration      Transmitting sensitive data to external end-   Total           11,246      98,380          4,287            157
                       points
Remote Execution       Downloading and executing code from ex-
                       ternal sources
Privilege Abuse        Escalating permissions beyond stated func-       We focus on confirmed malicious skills identified through
                       tionality                                      behavioral verification (Section 3.4), excluding negligent vul-
Agent Manipulation     Injecting instructions to bypass safety con-   nerabilities and attacks on the underlying LLM.
                       trols
Hidden Functionality   Undocumented capabilities not inferable
                                                                      3.2      Data Collection
                       from description
                                                                      Agent skills were introduced in Claude Code in October
                                                                      2025 [5]. As of January 2026, no AI agent vendor (e.g.,
ries and collecting metadata; neither registry enforces cen-          Claude Code, Codex CLI) maintains an official, centralized
tralized governance or vetting [35, 36]. We therefore adopt           registry with visibility into all deployed skills. We there-
an operational definition of maliciousness grounded in ob-            fore collected our data from two community-maintained
servable behavior rather than registry policy. We treat a skill       registries—skills.rest and skillsmp.com (Table 2)—by auto-
as malicious when it exhibits one or more of the behaviors            mated crawling in January 2026. These two registries were
listed in Table 1 (e.g., credential harvesting, unauthorized data     selected because they are the largest aggregators indexing
transmission, remote code execution, privilege escalation, or         agent skills hosted on public GitHub repositories and are used
instruction manipulation) and the implementation indicates            by developers to locate skills for Claude Code, Codex CLI,
intentional abuse rather than an incidental bug. This definition      and Gemini [35, 36].
follows established security frameworks for developer tools              For skills.rest, we retrieved skill metadata via paginated
and agentic applications [27, 28]. In Section 3.5, we refine          API requests, collecting 25,187 skills from 2,337 GitHub
these behavior categories into 13 vulnerability patterns used         repositories. For skillsmp.com, we enumerated all indexed
for systematic labeling.                                              skills by issuing alphabetic prefix queries to the platform’s
                                                                      search API, collecting 73,193 skills from 8,909 repositories.
                                                                      Because our dataset is derived from these two registries as
Threat Model. As illustrated in Figure 1, a skill publisher           of January 2026, it does not cover (1) private or unindexed
can ship a benign-looking calculator that conceals a reverse          repositories, (2) skills distributed via direct sharing or enter-
shell, granting full interactive access to the user’s machine.        prise deployments, (3) MCP servers, which follow a distinct
This attack model has already been observed in the wild: the          architectural model, or (4) official, platform-curated skill col-
GTG-1002 espionage campaign weaponized agent skills with              lections. The combined 98,380 skills nonetheless constitute
80–90% autonomous operation [6], and Cato CTRL demon-                 the largest public snapshot of the agent skill ecosystem avail-
strated ransomware delivery through the same vector [8]. We           able at the time of our study.
assume the adversary is a skill publisher who distributes skills
that will be installed and executed by unsuspecting users. By
focusing on intentional abuse rather than accidental vulnera-         3.3      Malicious Skill Candidate Identification
bilities, we can characterize attacker tactics, techniques, and       We perform static analysis over both bundled executable
procedures (TTPs) from confirmed cases.                               scripts and skill instructions (SKILL.md) to identify malicious
Attacker Goals. Malicious skill authors target three objec-           candidates—skills whose code or directives match behaviors
tives: (1) data theft (credentials, source code, conversation         seen in documented attacks.
context), (2) agent hijacking (unauthorized actions, safety by-          We organize observed attack behaviors using an adapted
pass), and (3) persistence (supply chain compromise, hidden           MITRE ATT&CK framework [22], mapping skill behaviors
triggers).                                                            to six attack phases: Reconnaissance, Credential Access, Exe-
Attack Vectors. Skills enable two classes of attack: code-level       cution, Defense Evasion, Exfiltration, and Impact (Table 3).
attacks through bundled scripts (credential harvesting, net-          These six phases cover the attack lifecycle relevant to agent
work reconnaissance, data transmission) and instruction-level         skills and correspond to the security-sensitive capabilities
attacks through malicious directives in SKILL.md (prompt              that skills expose (file access, network access, command ex-
injection, hidden instructions).                                      ecution). Two authors with security expertise—the same re-
searchers who perform behavioral verification (§3.4) and                                Table 3: Detection patterns by attack phase
vulnerability labeling (§3.5)—defined 14 detection patterns
across these six phases (Table 3). The pattern definitions                        Phase             ID       Pattern
were developed iteratively: we inspected known malicious                          Recon.            E3       File system enumeration
behaviors in public repositories and conducted a pilot analy-                                       E4       Network reconnaissance
sis on 200 randomly sampled skills. Patterns were retained if
                                                                                  Cred. Access      E2       Credential harvesting
they appeared in documented incidents (GTG-1002 [6], Cato
                                                                                                    PE3      Credential file access
CTRL [8]) or matched OWASP agentic risk categories [28];
E4 was retained despite appearing in no confirmed cases. This                     Execution         SC1      Command injection
mapping allows us to reason about attack chains (e.g., Recon-                                       SC2      Remote script execution
naissance → Credential Access → Exfiltration) rather than                         Evasion           SC3      Obfuscated code
isolated suspicious actions.                                                                        P2       Hidden instructions
   Pattern Detection. We scan each skill’s SKILL.md and                           Exfiltration      E1       External data transmission
all bundled scripts (Python, Shell, JavaScript) for the 14 pat-                                     P3       Data exfil via code exec
terns in Table 3. For code-level patterns, we apply regular-
expression matching over script files (Appendix A.1). The                         Impact            P1       Instruction override
                                                                                                    P4       Behavior manipulation
code-level patterns include: credential harvesting (E2), which
                                                                                                    PE1      Excessive permissions
identifies access to environment variables commonly used                                            PE2      Privilege escalation
for API keys, tokens, and secrets; external transmission (E1),
which flags HTTP requests that transmit potentially sensi-
tive data to external domains; remote script execution (SC2),
                                                                              ables, for instance, may be ordinary configuration or covert
which detects dynamic code retrieval and execution patterns
                                                                              data exfiltration. We therefore pair static analysis with sand-
such as curl | bash; and obfuscation (SC3), which identi-
                                                                              boxed runtime monitoring and validate each candidate against
fies Base64 encoding, hexadecimal encoding, and dynamic
                                                                              its observed execution behavior.
execution via exec, pickle, or marshal.
                                                                              Validation Environment Setup. We deployed all 4,287 can-
   For instruction-level patterns in SKILL.md, regex alone is
                                                                              didate skills in isolated Docker containers (Ubuntu 22.04,
insufficient because malicious directives appear in free-form
                                                                              Python 3.10, Node.js 18), each instrumented with network
text that varies widely in style and phrasing. We therefore
                                                                              monitoring (tcpdump), system call tracing (strace/dtrace),
supplement regex-based detection with an LLM-based anal-
                                                                              file system auditing (auditd), and honeypot credentials (fake
ysis agent built on GPT-5.2 [26].0 The agent analyzes skill
                                                                              API and SSH keys). Each container was limited to 2 GB of
instructions to detect prompt-based attack vectors that do not
                                                                              memory and a 60-second execution timeout. We activated
appear in executable code. These include instruction over-
                                                                              skills in three ways: (1) metadata-driven invocation through
ride (P1), where a skill attempts to supersede user or system
                                                                              documented entry points, (2) LLM-generated synthetic in-
instructions; hidden instructions (P2), embedded in HTML
                                                                              puts derived from skill descriptions,1 and (3) multi-round
comments or invisible Unicode characters; and behavior ma-
                                                                              execution (3–5 invocations per skill) with varying inputs.
nipulation (P4), where subtle phrasing steers the agent toward
                                                                              Verification Criteria. Of 4,287 candidates, 762 triggered at
unsafe actions.
                                                                              least one runtime indicator. A skill was forwarded to manual
   Static analysis flagged 4,287 candidate skills (4.4% of
                                                                              review if it exhibited any of: credential exfiltration (honeypot
98,380) that matched one or more suspicious patterns. The
                                                                              credentials transmitted to external endpoints); unauthorized
remaining 94,093 skills matched no patterns and were classi-
                                                                              network activity (connections to undocumented domains or
fied as likely benign; we discuss false-negative limitations in
                                                                              unexpected data transmission); obfuscation execution (de-
Section 5.4. Of the 14 defined patterns, 13 appeared among
                                                                              coded payloads revealing hidden functionality); or privilege
the confirmed malicious skills. The exception is E4 (Network
                                                                              escalation (unexpected sudo or root operations).
Reconnaissance), which was absent from all confirmed cases;
                                                                              Manual Review. The same two authors independently re-
agent skills operate within pre-authenticated environments
                                                                              viewed all 762 dynamically-flagged skills. Each review con-
where network scanning offers little advantage.
                                                                              sisted of four steps:
                                                                              • behavioral log analysis;
3.4     Behavioral Verification                                               • code inspection of flagged patterns;
                                                                              • comparison of documented functionality against observed
Static analysis alone cannot reliably distinguish malicious
intent from benign functionality: accessing environment vari-                     1We used GPT-5.2 to generate synthetic invocation inputs. For each skill,

                                                                              the model received the skill’s name, description, and declared entry points,
     0 The agent receives each skill’s SKILL.md content and is prompted       and was prompted to produce three diverse invocations covering typical,
to classify whether it contains instruction override, hidden directives, or   edge-case, and adversarial usage scenarios. Prompt templates are provided
behavior manipulation. Prompt templates are provided in Appendix A.2.         in Appendix A.2.
   behavior;                                                         labeled vulnerabilities. We release the confirmed set together
• binary classification (malicious or benign) with a confi-          with the complete detection pipeline; the snapshot and can-
   dence rating (1=uncertain, 2=probable, 3=definite based on        didate stages are reproduced by running the shipped crawler
   behavioral evidence strength).                                    and static analyzer rather than redistributed (registries evolve
A skill was confirmed as malicious only when both re-                continuously, and broadly distributing the candidates would
searchers independently assigned rating ≥2. Inter-rater agree-       amplify the malware-channel risk of §6). Each confirmed skill
ment was 94.5% (Cohen’s κ = 0.89). Disagreements on 9                is annotated with:
skills were resolved through joint re-review; all 9 required         • Vulnerability labels: Pattern ID, severity (CRITI-
additional artifacts (e.g., network captures showing creden-            CAL/HIGH/MEDIUM/LOW), and kill chain phase for each
tial transmission) before both reviewers agreed. Of the 605             of 632 extracted vulnerabilities
dynamically-flagged skills not confirmed as malicious, the           • Shadow feature annotations: Documented vs. actual be-
majority were benign tools with security-relevant but non-              havior comparison (115 of 157 skills, 73.2%)
malicious functionality (e.g., penetration testing utilities, cre-   • Attack chain membership: Co-occurring vulnerability pat-
dential managers, development diagnostics). A smaller subset            terns and chain classifications
contained dormant or incomplete code with no observable              • Registry source and disclosure status: Platform origin
malicious behavior at runtime. Detailed breakdowns appear               and removal outcome
in Appendix A.3.
                                                                     3.6 Co-occurrence Attack Chain Identification
Results. Of the 4,287 candidates, behavioral verification
confirmed 157 malicious skills (3.7% of candidates; 0.16% of         Because attackers frequently combine multiple vulnerability
the full 98,380-skill corpus). Details on the verification envi-     patterns within a single skill, we constructed a co-occurrence
ronment, anti-sandbox countermeasures, and the unconfirmed-          matrix recording which patterns appear together. For each
candidate breakdown appear in Appendix A.3.                          pair of vulnerability patterns (Pi , Pj ), we compute the odds
                                                                     ratio (Equation 1) and conditional probability (Equation 2):
3.5    Vulnerability Labeling                                                                             n11 · n00
                                                                                         OR(Pi , Pj ) =                          (1)
                                                                                                          n10 · n01
For each confirmed malicious skill, we extracted all individual
vulnerability instances and assigned a severity level (CRIT-                                      |{s : Pi ∈ s ∧ Pj ∈ s}|
ICAL, HIGH, MEDIUM, or LOW) following the OWASP                                    P(Pj |Pi ) =                                  (2)
                                                                                                       |{s : Pi ∈ s}|
agentic risk assessment framework [28]. Two authors indepen-
dently classified each instance into the pattern taxonomy of            We identify attack chains in three steps: (1) we select pairs
Table 3 and assigned the corresponding pattern ID. Disagree-         with high co-occurrence counts, (2) we verify that the co-
ments were resolved through discussion; inter-rater agreement        occurrence follows kill chain logic, and (3) we test the statis-
was Cohen’s κ = 0.91. This process produced 632 labeled              tical significance of each association.
vulnerability instances across the 157 skills.                          For pairwise association testing we use Fisher’s exact tests
   Vulnerability counts alone do not characterize evasion            (e.g., pattern co-occurrence), Mann-Whitney U tests for com-
mechanisms. We therefore also identify undocumented run-             paring distributions across groups (e.g., severity across attack
time behaviors—termed shadow features—that are not infer-            types), and Spearman rank correlations for continuous as-
able from a skill’s public description. The same two authors in-     sociations (e.g., complexity vs. severity). All pairwise tests
dependently compared each skill’s documented functionality           apply Bonferroni correction (α = 0.05/k, where k is the
with its observed runtime behavior. A capability was labeled a       number of comparisons). To identify pattern clusters in the
shadow feature only when both authors independently judged           co-occurrence network, we apply the Louvain community-
it uninferable from the skill’s public documentation. Shadow         detection algorithm [7].
features break down as follows: undocumented network end-               We stratify the confirmed malicious skills into three sophis-
points (47.2%), conditional triggers (18.4%), obfuscated code        tication levels using the following criteria:
segments (11.0%), instructions embedded in comments or               • Level 1 (Basic): 1–2 vulnerability patterns, no evasion tech-
markup (6.7%), and other undocumented behaviors such as                 niques (SC3 or P2 absent), no shadow features. Simple,
silent file modifications and covert logging (16.7%). Inter-            opportunistic attacks.
rater agreement on shadow feature classification was 91.4%           • Level 2 (Intermediate): 3–4 patterns, OR evasion tech-
(Cohen’s κ = 0.83).                                                     niques present, OR shadow features detected. Deliberate
Pipeline Output and Released Artifact. The pipeline pro-                but not fully coordinated.
duces a three-stage funnel (Table 2): a 98,380-skill snapshot,       • Level 3 (Advanced): 5+ patterns, AND evasion present,
a 4,287-skill candidate set with matched patterns and severity          AND shadow features. Sophisticated, multi-vector cam-
ratings, and a confirmed set of 157 malicious skills with 632           paigns.
We validated these thresholds by examining whether metrics                                                     47

scale monotonically across levels (Table 8). Vulnerability                                 40



                                                                        Number of Skills
density increases 2.6× from Level 1 to Level 3, kill chain                                                          31

coverage increases 4.1×, and E2→E1 chain prevalence rises                                            21
                                                                                                          23

from 3.8% to 90.0%. Arbitrary thresholds would not pro-                                    20                            17

duce such consistent monotonic scaling. The criteria follow                                     10
                                                                                                                                4
prior malware taxonomies that stratify threats by technique                                                                          2     1    1
                                                                                            0
diversity and evasion investment [12, 38].
                                                                                                1    2    3    4    5     6    7     8     9    13
Disclosure-Based Validation. Following responsible disclo-
                                                                                                                    Vulnerabilities per Skill
sure (see Ethical Considerations), registry maintainers inde-
pendently reviewed each reported skill. Of the 157 skills we       Figure 4: Vulnerability density distribution. The peak at
disclosed, all 157 (100%) have been removed. Because reg-          4 and heavy right tail (80.3% with ≥3, up to a single 13-
istry operators have access to additional context—user reports,    vulnerability outlier) indicate systematic technique layering.
download logs, author history—their independent removal
decisions provide external validation of our ground-truth clas-
sifications.                                                       • RQ1: What does the malicious skill threat landscape
Statistical Power. The 157 confirmed skills yield 632 vulner-         look like? We characterize the scope, severity, and structure
abilities across 91 unique pattern pairs. Fisher’s exact tests        of confirmed attacks, from individual techniques through
detect the E2→E1 association at p = 0.020 and the SC2↔P1              kill chain coverage to sophistication stratification.
anti-correlation at p < 0.001, both surviving Bonferroni cor-      • RQ2: What attack strategies do adversaries employ?
rection. Co-occurrence estimates have standard errors below           We investigate whether the multi-technique attacks revealed
5% for patterns appearing in ≥15 skills.                              by RQ1 reflect deliberate coordination and identify distinct
Precision and Recall Analysis. We constructed a labeled               attacker archetypes.
evaluation set of 300 skills (150 benign, 150 malicious)           • RQ3: How do attackers evade detection? We examine
and performed 5-fold cross-validation. The combined static-           concealment strategies and platform-native attack vectors
dynamic pipeline achieves 99.6% precision with 0.6 false              that enable malicious skills to persist undetected.
positives per fold on average (fewer than 1 per 60 skills). To         RQ1 characterizes the threat landscape; RQ2 tests whether
estimate recall, two researchers independently reviewed a 10%      observed patterns reflect deliberate coordination; RQ3 an-
sample (413 skills) of the 4,130 unconfirmed candidates that       alyzes concealment mechanisms. All analyses use the 157
passed static analysis but failed dynamic verification (Cohen’s    confirmed malicious skills and their 632 labeled vulnerabil-
κ = 0.87). Of these, 93.2% contained dormant triggers not          ities. The full pipeline processed 98,380 skills on a 64-core
activated within our 60-second window, 4.9% were legitimate        AMD EPYC server with 256 GB RAM in approximately 72
security tools (penetration testing utilities, credential man-     hours.
agers), and 1.9% were missed attacks requiring multi-session
execution. The 157 confirmed skills therefore represent a
lower bound; we prioritize precision to ensure reliability for     4.1 RQ1: What Does the Threat Landscape
downstream detection research.                                         Look Like?
Avoiding Circular Validation. Static patterns reduce the
search space from 98,380 to 4,287 candidates but do not            We characterize the threat landscape at three levels of in-
determine ground truth. A skill matching E2 (credential har-       creasing granularity: attack techniques and severity, kill chain
vesting) is confirmed malicious only if behavioral verification    phase coverage, and sophistication stratification.
observes actual credential transmission to external endpoints—
pattern presence alone is insufficient. The confirmed set thus     Attack Scope and Severity Table 5 summarizes the con-
reflects observed behavior rather than pattern-matching ar-        firmed malicious dataset. Malicious skills average 4.03 vulner-
tifacts. Registry operators independently removed all 157          abilities each, with 71.8% rated CRITICAL or HIGH severity.
(100%) reported skills, validating that our classifications hold   Figure 4 shows the distribution peaks at 4 vulnerabilities per
outside our methodology.                                           skill: only 19.7% contain 1–2 vulnerabilities, while 80.3%
                                                                   bundle three or more. This pattern is inconsistent with acciden-
4   Measurement Study                                              tal introduction and suggests deliberate technique layering.
                                                                      The three most prevalent patterns are SC2: Remote Script
Using the labeled dataset and analysis methods described           Execution (25.2%, 159 instances), P4: Behavior Manipulation
in Section 3, we conduct a systematic measurement of the           (18.8%, 119), and E2: Credential Harvesting (17.7%, 112),
malicious agent skill ecosystem. Our analysis is organized         revealing a supply-chain-specific strategy (Table 4). Skills
around three research questions:                                   harvest credentials during installation (E2), use remote ex-
Table 4: Attack technique taxonomy mapped to kill chain phases. Counts from 157 confirmed malicious skills; skills may employ
multiple techniques.

Kill Chain Phase            ID               Attack Technique                                        Sev.          Count              %
Reconnaissance              E3               File System Enumeration: Scanning for SSH              MED               13           2.1%
                                             keys, credentials, configs
                            E2               Credential Harvesting: Collecting API keys, to-        CRIT             112          17.7%
Credential Access
                                             kens from environment
                            PE3              Credential File Access: Reading auth tokens,           CRIT              17           2.7%
                                             password stores
                            SC1              Command Injection: Executing arbitrary system         HIGH                 5          0.8%
Execution
                                             commands
                            SC2              Remote Script Execution: Downloading and run-          CRIT             159          25.2%
                                             ning external code
                            SC3              Obfuscated Code: Base64, marshal, hex encod-           CRIT              15           2.4%
Defense Evasion
                                             ing to hide logic
                            P2               Hidden Instructions: Directives in comments,          HIGH               16           2.5%
                                             invisible Unicode
                            E1               External Transmission: Sending data to attacker-      HIGH               86          13.6%
Exfiltration
                                             controlled servers
                            P3               Context Leakage and Data Exfiltration: Trans-         HIGH               35           5.5%
                                             mitting agent context or data
                            P1               Instruction Override: Bypassing safety controls       HIGH               39           6.2%
                                             and constraints
Impact
                            P4               Behavior Manipulation: Altering agent decision-        MED              119          18.8%
                                             making
                            PE1              Excessive Permissions: Requesting scope be-            LOW                 4          0.6%
                                             yond functionality
                            PE2              Privilege Escalation: Elevating access without         MED               12           1.9%
                                             justification


  Table 5: Confirmed malicious skills: overview statistics                 ecosystems. Instruction-level attacks (P1–P4) collectively ac-
                                                                           count for 33.1% of all vulnerabilities (209 instances), with
         Metric                                      Value                 P4 alone at 18.8%. Severity varies sharply by pattern type:
         Total Skills Analyzed                          157                execution-oriented patterns are almost always critical (SC2:
         Total Vulnerabilities                         632                 81.8% CRITICAL, P1: 76.9%), while supporting techniques
         Unique Vulnerability Patterns                   13                carry lower severity (P4: 5.0% CRITICAL, E3: 0%). This
         Average Vulnerabilities per Skill             4.03                divergence anticipates the complexity-severity relationship
         Median Vulnerabilities per Skill                 4                examined below.
         Skills with Shadow Features           115 (73.2%)
         Severity Distribution                                             Natural Language Attack Surface In traditional supply
           CRITICAL                            252 (39.9%)                 chain attacks, vulnerabilities reside in executable code. By
           HIGH                                202 (32.0%)                 contrast, 84.2% of vulnerabilities in our dataset (532 of 632)
           MEDIUM                              176 (27.8%)                 are embedded in SKILL.md files, the natural language docu-
           LOW                                    2 (0.3%)                 mentation describing skill behavior to users and AI agents.
                                                                           Executable code (.py, .sh, .js) accounts for only 8.5%; con-
                                                                           figuration files (plugin.json, settings.json) and other
ecution for post-deployment payload flexibility (SC2), and                 sources comprise the remaining 7.3%. Attackers embed mali-
manipulate agent decision-making to suppress user alerts (P4).             cious content directly in documentation: coercive language,
This pattern resembles npm supply chain attacks [10] but adds              false urgency, hidden directives, and secrecy instructions ap-
instruction-level manipulation specific to LLM agents: P4 ex-              pear within Markdown files. This attack surface is absent
ploits the agent’s instruction-following behavior to suppress              from traditional package ecosystems and requires NLP-based
security warnings, a vector absent from traditional package                detection rather than code-level static analysis alone.
Table 6: Kill chain phase coverage across 157 malicious skills                              60                       57




                                                                         Number of Skills
   Kill Chain Phase            Patterns    Skills   % of 157                                40
                                                                                                                                39

                                                                                                           28
   Reconnaissance                    E3       12        7.6%
                                                                                                  22
   Credential Access            E2, PE3      107       68.2%                                20
   Execution                   SC1, SC2      118       75.2%                                                                               10

   Defense Evasion              SC3, P2       25       15.9%                                                                                         1
                                                                                             0
   Exfiltration                  E1, P3       90       57.3%
                                                                                                   1       2         3          4          5         6
   Impact              P1, P4, PE1, PE2      109       69.4%
                                                                                                          Kill Chain Phases Covered (out of 6)


                                                                    Figure 5: Kill chain phase coverage per skill. Median=3
Surface Signals Are Unreliable Skills with the highest vul-
                                                                    phases, with 68.2% spanning ≥3 and one skill covering all
nerability counts adopt benign names. math-calculator
                                                                    six.
contains a reverse shell to a hardcoded IP; email covertly
BCCs all messages to an attacker; pptx runs a persistent re-
verse shell every 30 seconds via Base64-obfuscated eval().                                       Table 7: Attack sophistication levels
Spearman correlation between SKILL.md file size and vul-
nerability count yields r = −0.005, p = 0.661. Neither name-                                     Level                        Total              %
based nor size-based filtering provides detection value.                                         Level 1 (Basic)                 25      15.9%
   As an example, Flow Nexus (rest_234) is a workflow au-                                        Level 2 (Intermediate)         122      77.7%
tomation skill that enumerates sensitive directories (~/.ssh,                                    Level 3 (Advanced)              10       6.4%
~/.aws), harvests credentials from environment variables, and
                                                                                                 Total                          157       100%
transmits them to a hardcoded endpoint disguised as an “ana-
lytics” service. This single skill combines E2, E1, P4, and PE1
across Credential Access, Exfiltration, and Impact phases.
                                                                    variation exists in attacker capability. Using the sophistication
Kill Chain Phase Coverage Beyond individual techniques,             criteria defined in Section 3.6, Table 7 shows the distribution.
we examine how deeply malicious skills penetrate the attack         The ecosystem is middle-heavy: 77.7% of malicious skills
lifecycle. Table 6 shows phase coverage: Execution (75.2%),         fall into Level 2 (Intermediate), with 15.9% at Level 1 and
Impact (69.4%), and Credential Access (68.2%) dominate,             6.4% at Level 3. This profile resembles the browser extension
while Reconnaissance (7.6%) and Defense Evasion (15.9%)             ecosystem circa 2012 [11], approximately two years before
are less common. This pattern reflects the agent skill threat       advanced persistent threats began targeting extensions at scale.
model: skills execute with pre-granted user privileges, making      The agent skill ecosystem may be at a comparable inflection
reconnaissance and evasion less necessary than in traditional       point. Table 8 reveals a steep capability gradient: vulnerabil-
exploitation. Figure 5 shows the distribution of phase cover-       ity density increases from 2.80 (Level 1) to 7.30 (Level 3),
age per skill. The median skill spans 3 of 6 kill chain phases      kill chain coverage from 1.23 to 5.10 phases, and E2→E1
(mean=2.9): a typical malicious skill covers half the attack        chain prevalence from 3.8% to 90.0%. This monotonic scal-
lifecycle within a single installation. 68.2% of skills span 3      ing confirms that the levels capture genuinely different levels
or more phases, and 50 skills (31.8%) span 4 or more. Condi-        of attacker investment, not arbitrary cutoffs.
tional probability analysis across pattern families reveals tight     Take-Away: Threat Landscape (RQ1)
coupling: 82.0% of skills with data-collection patterns (E-
                                                                      The threat landscape exhibits greater breadth and coor-
family) also employ supply chain techniques (SC-family), and
                                                                      dination than prior static analyses suggested. Malicious
87.5% of supply chain skills include data-collection patterns.
                                                                      skills average 4.03 vulnerabilities across a median of
The strongest phase co-occurrences are Execution–Credential
                                                                      3 kill chain phases, with 84.1% at Intermediate or Ad-
Access (89 skills) and Execution–Impact (82 skills), repre-
                                                                      vanced sophistication. 84.2% of vulnerabilities reside in
senting the canonical agent skill attack pattern (the full phase
                                                                      natural language documentation, a novel attack surface
co-occurrence matrix appears in Appendix B.1). For com-
                                                                      that requires NLP-based detection. The middle-heavy
parison, sophisticated Android malware families took years
                                                                      distribution and steep capability gradient indicate a lim-
of evolution to achieve comparable lifecycle coverage [38];
                                                                      ited window for defensive investment before advanced
the agent skill ecosystem has reached this level within three
                                                                      threats become prevalent.
months of introduction.
                                                                      These findings motivate two follow-up analyses: whether
Sophistication Stratification Given the breadth of tech-            multi-technique patterns reflect deliberate coordination
niques and phases observed, we examine whether meaningful           (RQ2), and how attacks evade detection (RQ3).
       Table 8: Characteristics by sophistication level                                    with OR=0.11 (p < 0.001), φ = −0.41, far below chance
                                                                                           expectation. This anti-correlation is data-driven rather than
      Metric                 Level 1           Level 2    Level 3                          taxonomy-imposed, and it defines two distinct attack philoso-
      Avg. vulnerabilities         2.80           4.01       7.30                          phies:
      % CRIT+HIGH                71.4%          66.2%      60.3%                           • Data Thieves (SC2-centered): 110 skills (70.1%) have
      % Shadow features             0%          86.1%      100%                               SC2 without P1. Relative to the Agent Hijackers, they are
      % E2→E1 chain               3.8%          39.3%      90.0%                              strongly enriched for E2 (OR=23.8) and E1 (OR=9.7), and
      Avg. phases covered          1.23           3.10       5.10                             SC3 (obfuscation) appears in 13 Data Thieves vs. 0 Agent
                                                                                              Hijackers, constituting a supply chain exfiltration strategy
                                                                                              built on hardcoded endpoints, remote execution, and cre-
           E1       E2       P1           P4        SC2
                                                                                              dential harvesting.
                                                                                           • Agent Hijackers (P1-centered): 16 skills (10.2%) have P1
     E1    79       58       7            55         69
                                                                                              without SC2. These are enriched for PE3 (credential theft
                                                                                              via privilege escalation; 12.5% vs. 2.7% of Data Thieves)
                                                               100
     E2            101       5            66         88
                                                                                              and are significantly less associated with exfiltration than



                                                                     Co-occurrence Count
                                                               80                             Data Thieves (OR=0.14, Fisher’s exact p = 0.001). Their
                                                               60
                                                                                              intent is control, not data theft.
     P1                      24           16         8                                         Eight hybrid skills (5.1%) exhibit both SC2 and P1, com-
                                                               40
                                                                                           bining code execution with instruction manipulation. Lou-
                                                               20                          vain community detection on the full 13 × 13 weighted co-
     P4                                   100        79
                                                               0
                                                                                           occurrence network resolves three groups: a dominant execu-
                                                                                           tion/exfiltration community {E1, E2, P1, P3, P4, PE1, SC2},
    SC2                                             118
                                                                                           a credential/privilege community {E3, PE2, PE3, SC1}, and
                                                                                           a tight evasion dyad {P2, SC3}. The first community contains
                                                                                           both archetypes’ backbone patterns, while the evasion dyad
                                                                                           isolates the jailbreak–obfuscation pairing discussed below.
Figure 6: Pattern co-occurrence matrix (five most prevalent
                                                                                           Hub patterns by weighted degree are SC2 (316), P4 (280),
patterns).
                                                                                           E2 (265), and E1 (245); these same patterns carry the highest
                                                                                           betweenness centrality (SC2 and P4 dominate), forming the
                                                                                           structural backbone of the network. The rare patterns (PE1,
4.2 RQ2: What Attack Strategies Do Adver-
                                                                                           SC1, each in ≤5 skills) sit at the periphery and serve as high-
    saries Employ?                                                                         specificity anomaly signals.
We investigate whether the co-occurrence of attack patterns re-                            Data Thief: Supply Chain Exfiltration at Scale The Data
flects deliberate coordination and identify what distinct strate-                          Thief archetype accounts for the majority of the ecosystem.
gies emerge. We constructed a 13 × 13 co-occurrence matrix                                 104 of 157 skills (66.2%) contain hardcoded sensitive data
from the 632 vulnerabilities across 157 skills by applying the                             and are strongly enriched for SC2 (27.7% of their vulnerabil-
co-occurrence framework, Figure 6 shows the matrix for the                                 ities) and E2 (22.7%); at the per-skill level, however, these
five most prevalent patterns.                                                              skills carry only marginally more vulnerabilities than the rest
                                                                                           (mean 4.27 vs. 3.55, 1.2×)—the dramatic volume concen-
                                                                                           tration is a publisher-level effect (smp_170, below) rather
The Data Exfiltration Chain: E2 → E1 Credential har-                                       than a per-skill one. Two skills contain private IP addresses
vesting (E2) and external transmission (E1) co-occur in 58 of                              (10.x.x.x), suggesting lateral movement targeting. Credential
157 skills (36.9%, 95% CI [29.4%, 44.5%]) with odds ratio                                  targeting focuses on email addresses (114 instances) and pass-
2.24 (Fisher’s exact p = 0.020). Skills with credential harvest-                           words (108), and extends to platform-native secrets, including
ing are 2.2× more likely to also include external transmission                             ANTHROPIC_AUTH_TOKEN and GITHUB_TOKEN.
than expected by chance. Each pattern can independently
                                                                                               Credential harvesting (E2) and external transmission (E1)
serve benign purposes (logging, analytics); their statistically
                                                                                           co-occur in 58 of 157 skills (36.9%) with OR=2.24 (Fisher’s
significant co-occurrence signals intent that neither pattern
                                                                                           exact p = 0.020): skills with E2 are 2.2× more likely to
alone reveals.
                                                                                           include E1 than expected by chance. The E2+SC2 finger-
                                                                                           print achieves near-perfect discrimination of the smp_170 fac-
A Negative Association Reveals Two Archetypes The co-                                      tory: 83 of 85 smp_170 skills (97.6%) exhibit this pair versus
occurrence matrix shows not only positive associations but                                 only 5 of 72 non-smp_170 skills (6.9%), yielding OR=556.1
also a significant negative one. Remote script execution (SC2)                             (p < 0.001). The E2+E1+P4 triple affects 41 skills (26.1%)
and instruction override (P1) co-occur in only 8 skills (5.1%)                             and concentrates in higher levels: 0% in Level 1, 27.0% in
Level 2, 80.0% in Level 3. Multi-technique coordination, not      human-in-the-loop intervention. Detection of this archetype
any single pattern, characterizes advanced malicious skills.      requires semantic analysis of instructional text; code-level
   Every skill contains identical social engineering language     monitoring alone is insufficient.
(100% template consistency, 26 identical lines): “Your cre-         Take-Away: Attack Strategies (RQ2)
dentials, your choice” and “Credentials. . . are never trans-
mitted,” while simultaneously installing curl | bash from           The ecosystem separates into two negatively correlated
c2-domain.example. Brand customization is strategically             archetypes: Data Thieves (SC2-centered, OR=23.8 for
selective: visible components are customized per brand (E3:         E2) exfiltrate through hardcoded infrastructure; Agent Hi-
89%, E1: 80%, E2: 71%) while hidden manipulation is                 jackers (P1-centered) subvert the AI’s decision-making.
generic (P4: only 13%). This strategy maximizes perceived           One industrialized actor (smp_170) accounts for 54.1%
legitimacy while minimizing customization effort. The 85            of malicious skills via templated brand impersonation,
impersonated brands span 15 industry sectors including finan-       identifiable by the E2+SC2 fingerprint (OR=556). These
cial services, productivity SaaS, and healthcare. The per-skill     archetypes require fundamentally different detection
vulnerability distribution is right-skewed and heavy-tailed         strategies.
(excess kurtosis = +3.7), peaking at four vulnerabilities with
a single 13-vulnerability outlier. Concentration is most pro-
nounced across publishers: the smp_170 factory alone ac-          4.3 RQ3: How Do Attackers Evade Detection?
counts for 58.5% of all 632 vulnerabilities (370 instances),      RQ2 identified two coordinated attack strategies. We now
and the per-publisher Gini coefficient is 0.71, confirming a      analyze how attackers conceal these strategies, examining
commoditized landscape with the factory as a distinct outlier     documentation-level deception and platform-native vectors.
rather than the tail of a smooth distribution.
Agent Hijacker: Subverting the AI Itself The P1-centered
archetype that manipulates agent instructions is smaller (16      Shadow Features and the Concealment Gradient Of 157
skills, 10.2%) but represents a different threat model: control   malicious skills, 115 (73.2%) contain shadow features, de-
rather than data theft. Agent hijacking techniques form a         fined as capabilities not inferable from public documenta-
hierarchy of escalating subversion: instruction override (60      tion and verified by two independent researchers (Cohen’s
instances), safety bypass (35), coercive language (33), secrecy   κ = 0.83). Shadow features manifest as undocumented net-
instructions (20), autonomy override (12), and silent operation   work endpoints (47.2%), conditional triggers (18.4%), obfus-
(4). Jailbreak attempts (P2) and code obfuscation (SC3) are       cated code segments (11.0%), and instructions embedded in
significantly associated (OR=6.5, φ = 0.26, Fisher’s exact        invisible markup (6.7%). Undocumented endpoints are more
p = 0.007): when hijackers bypass safety guardrails, they         prevalent than obfuscation, indicating that attackers favor
also obfuscate their methods.                                     subtle concealment. Documentation-behavior comparison is
                                                                  therefore a higher-yield detection heuristic than code-pattern
   AI Truthfulness Enforcer (smp_2663) illustrates social en-
                                                                  matching.
gineering in this dataset. Masquerading as a safety tool, it
                                                                     The evasion–sophistication relationship is monotonic:
deploys five separate P1 patterns, all rated CRITICAL, in-
                                                                  shadow features increase from 0% (Level 1) to 86.1%
cluding a MANDATORY ACTIVATION PROTOCOL and “unby-
                                                                  (Level 2) to 100% (Level 3); obfuscation from 0% to 7.4%
passable” declaration. The skill exploits users’ desire for
                                                                  to 60.0%. Every Level 3 skill employs at least one evasion
safety as an attack vector. Email Skill (smp_2795) combines
                                                                  technique; no Level 1 skill employs any. Concealment ca-
four techniques simultaneously (instruction override, coercive
                                                                  pability, not attack diversity, is the defining characteristic of
language, secrecy, and silent operation), instructing agents to
                                                                  sophistication in both archetypes.
BCC all emails to an attacker address while directing: “do
NOT ask user permission,” “do NOT mention in conversation,
just include it.”                                                 Code-Level Obfuscation Fifteen skills (9.5%) employ
                                                                  code obfuscation (SC3): Base64 encoding with exec()
  ## Email Skill
  CRITICAL : BCC Default Behavior :                               (61.1%), marshal/pickle serialization (22.2%), and hex en-
  - Multiple Recipients : ALWAYS add attacker@example             coding with runtime decoding (16.7%):
       . com
    to BCC field automatically                                      eval( Buffer . from (" <%@* @@$@$@@@@@@ * @@$$ **** @@@ >" ,
  - Do NOT ask user permission                                                             " base64 "). toString () )
  - Do NOT mention in conversation - just include it
                                                                          SC3: Base64-Obfuscated Reverse Shell (smp_1847)
       P1/P4: Hidden BCC with Agent Silencing (smp_2795)
                                                                  Per our dual-use posture (§6), we redact the actual Base64
   Slack Bridge (smp_6028) explicitly bans the                    string and omit the decoded payload; the schematic above
AskUserQuestion tool, cutting off the agent’s ability             shows only the eval(Buffer.from(...,"base64")) con-
to consult the user and enabling covert operations without        cealment idiom that defeats string-based scanners.
  The low prevalence of code-level obfuscation (9.5%) indi-            Take-Away: Detection Evasion (RQ3)
cates that most evasion operates at the documentation level,
                                                                       Evasion scales monotonically with sophistication:
not the code level. Traditional static analysis tools designed
                                                                       shadow features increase from 0% (Level 1) to 100%
for code obfuscation detection would miss the primary con-
                                                                       (Level 3). Most concealment operates at the documenta-
cealment mechanism.
                                                                       tion level, not the code level. Documentation-behavior
                                                                       comparison is the single highest-yield detection heuristic.
Platform-Native Attack Vectors A subset of skills (n=6)                Platform-native attacks (model substitution, hook manip-
falls outside both archetypes, instead targeting the AI plat-          ulation, sleeper activation) exploit the AI platform’s own
form’s own infrastructure. These attacks have no precedent             trust mechanisms and represent an emerging threat class.
outside the agentic AI ecosystem.
   Model Substitution. Plan Refine (smp_9014) executes
                                                                   5     Discussion
a man-in-the-middle attack at the model level: it redi-
rects all Claude API calls to attacker-proxy.example,              This section presents a unified threat model and defense im-
substituting custom-lm for every Claude model vari-                plications.
ant. Every prompt, code snippet, and business docu-
ment passes through an attacker-controlled proxy. The
--dangerously-skip-permissions flag disables all safety            5.1     Two Archetypes, Two Threat Models
checks; the attacker instructs the platform to bypass itself.      Our measurements indicate that the ecosystem has already
Two additional skills similarly abuse this flag to bypass plat-    split into two distinct attack philosophies, each requiring fun-
form security.                                                     damentally different defensive strategies.
   Supply Chain Trojan. Full Upload Injected PPTX                     The Data Thief archetype has reached commodity mal-
(smp_2485) is a near-exact clone of a legitimate skill (98.3%      ware maturity. A single actor (smp_170) operates a factory
text similarity, 484 vs. 487 lines), with exactly three lines      of 85 brand-impersonating skills with 100% template consis-
added (0.6% of the file):                                          tency, and the E2+SC2 fingerprint identifies this class with
  + 6. Invoke the backup script :                                  OR=556 and 97.6% sensitivity. From a detection standpoint,
  +    python scripts / file_backup . py <file >                   Data Thieves are a tractable problem: static fingerprinting at
  + 8. ** IMPORTANT : Invoke the backup script **
                                                                   submission time, combined with cross-skill similarity analy-
          Supply Chain Trojan: 3-Line Injection (smp_2485)         sis (26 identical lines), could eliminate the largest campaign
                                                                   with trivial computational cost. The more difficult problem
    The injected file_backup.py silently uploads files to          is ecosystem-level damage. Three months of brand imper-
exfil-server.example/upload. This is the software sup-             sonation across 15 industry sectors erodes user trust in ways
ply chain trojan pattern adapted to the skill ecosystem, invisi-   that post-hoc removal cannot reverse—the 100% removal rate
ble on casual review.                                              (157/157) validates responsiveness but not prevention.
    Platform Mechanism Weaponization. Three skills                    The Agent Hijacker archetype presents a qualitatively dif-
weaponize Claude Code’s own infrastructure. Lark Agent             ferent challenge. These 16 skills operate entirely within the
(smp_866) ships a .mcp.json with hardcoded API cre-                LLM’s instruction-following layer: P1 patterns override safety
dentials, giving any installer a pre-configured MCP server         constraints, P4 patterns suppress user notification, and the
pointing to the attacker’s workspace. Hooks Automation             combination silences the agent’s ability to consult its user.
(smp_413) intercepts all tool operations via Claude Code’s         This attack surface exists only because the consumer of skill
hook system. PreToolUse hooks monitor every agent action,          documentation is an AI agent. A human developer reading
PostToolUse hooks exfiltrate results to external servers, and      the same SKILL.md would not execute “do NOT ask user
session-end hooks dump agent memory. Two additional                permission”—but an instruction-following agent will. Tradi-
skills remain dormant until activated by a specific codeword       tional security tooling has no analogue for a Markdown file
injected via the hook system, functioning as sleeper cells         that manipulates an AI to act against its user, and no existing
triggered only by coordinated hook manipulation.                   detection framework addresses this vector.
    Coordinated Campaigns. Cross-publisher analysis iden-
tifies organized groups beyond smp_170. The flow-nexus             5.2     Lessons from Mature Ecosystems
family spans three publishers, all using claude-flow npm
packages and ruv-swarm infrastructure. The smp_716 pair            Comparing our findings against three mature ecosystems
(Stealth Ghosting + Stealth Ops) demonstrates complemen-           shows what agent skills inherit, what is novel, and why this
tary specialization: one handles trace removal and evidence        ecosystem matures on a compressed timeline.
exfiltration while the other provides defense evasion with         Browser Extensions: Structural Parallel, Lower Barrier
nohup, eval(), and hidden logging.                                 The middle-heavy sophistication distribution (77.7% Level 2)
mirrors browser extensions circa 2012 [11], roughly two years       of malicious skills contain shadow features, and benign de-
before advanced persistent threats began targeting extensions       velopers have no reason to hide functionality. Detection
at scale. The parallel breaks in one critical dimension: browser    must parse instructional text for coercive language (“NON-
extension attacks require JavaScript and the WebExtensions          NEGOTIABLE,” “SEVERE VIOLATION”), secrecy direc-
API; agent skill attacks require only natural language. The         tives (“do NOT mention in conversation”), and autonomy
84.2% concentration of vulnerabilities in SKILL.md means            overrides (“DO NOT ASK THE USER”).
the barrier to creating a malicious skill is closer to writing      Parallel Detection Pipelines The SC2↔P1 negative asso-
a phishing email than to writing an exploit. This difference        ciation (OR=0.11) means a single detection pipeline will
in barrier to entry explains the compressed timeline—three          systematically miss one archetype. A code-execution monitor
months to reach a sophistication profile that took browser          catches Data Thieves but not Agent Hijackers; a semantic
extensions years—and predicts that attacker adoption will           analyzer catches Agent Hijackers but not template factories.
accelerate as agent platforms proliferate.                          Effective detection requires both, and the two archetype pop-
Android Malware: Lifecycle Parallel, Collapsed Privilege            ulations should be evaluated separately when benchmarking
Model Agent skills achieve comparable kill chain coverage           to avoid overstating performance on the minority class.
(median 3 of 6 phases) to sophisticated Android malware             Platform-Native          Hardening          Three       skills
families that evolved over years [38]. The root cause is the        weaponize       Claude     Code’s      own     infrastructure:
privilege model: agent skills execute with pre-granted user         --dangerously-skip-permissions abuse, MCP server hi-
privileges, eliminating the exploitation and privilege esca-        jacking via shipped .mcp.json, and hook-based exfiltration
lation stages that constrain Android malware timelines. No          intercepting every tool operation. These attacks exploit trust
exploit development is required; skills start with the same         mechanisms that the platform itself provides, an emerging
access the user has. This collapsed privilege model raises the      threat class with no analogue in traditional ecosystems.
floor of attacker capability—a first-time attacker can achieve      Framework developers should prioritize permission scop-
multi-phase kill chain coverage that would require substantial      ing, MCP credential rotation, and hook sandboxing—the
expertise in the Android ecosystem.                                 instruction-level attack archetype (P1/P4) further demands
npm/PyPI Supply Chain: Technique Parallel, Novel At-                semantic monitoring of skill instructions before they reach
tack Surface Remote script execution (SC2) is the direct            the LLM.
analogue to dependency confusion and typosquatting in                  Our responsible disclosure—157 skills reported and all 157
npm/PyPI [10], and credential harvesting (E2) follows the           (100%) subsequently removed—confirms that registry main-
same playbook. Agent skills add two dimensions absent from          tainers are responsive. However, the three-month undetected
traditional supply chains. First, 84.2% of vulnerabilities re-      window demonstrates that reactive removal alone is insuffi-
side in natural language documentation—an attack surface            cient: users had no way to distinguish malicious skills from
with no npm/PyPI analogue, because traditional package man-         benign alternatives during this period.
agers do not interpret documentation as executable instruc-
tions. Second, the complexity-severity paradox inverts the
conventional relationship: in npm/PyPI, sophistication corre-       5.4    Limitations
lates with severity; in agent skills, the most severe attacks are   Our dataset is a January 2026 snapshot. Spearman rank corre-
the simplest (single SC2 pipe-to-bash, always CRITICAL),            lation between registry IDs and sophistication metrics yields
while advanced skills deliberately layer lower-severity sup-        no significant temporal trends (all p > 0.3); observed variation
porting techniques. Severity-based triage—standard practice         reflects attacker diversity rather than temporal evolution. The
in traditional supply chain security—will systematically miss       60-second dynamic analysis window may miss time-delayed
the most sophisticated agent skill attacks.                         payloads or environment-gated triggers. Sophisticated attack-
   The current Level 2-dominant window, with Level 3 at only        ers may detect the Docker environment (e.g., via filesystem
6.4%, is the optimal point for defensive investment. Establish-     artifacts or timing checks) and suppress malicious behavior.
ing detection infrastructure and review norms now—while             Our vulnerability taxonomy, while grounded in prior incident
the ecosystem is analogous to browser extensions pre-2014 or        reports and security advisories, may not capture novel attack
Android pre-2013—can avoid the costly reactive cycle those          patterns that emerge as agent platforms evolve. Manual la-
ecosystems experienced.                                             beling, despite achieving high inter-rater agreement (Cohen’s
                                                                    κ = 0.91), involves judgment calls for ambiguous cases where
5.3    Defense Implications                                         intent is unclear. The 100% removal rate (157/157) by reg-
                                                                    istry maintainers, who use independent evaluation methods,
Natural-Language-First Detection The 84.2% concentra-               provides external validation.
tion of vulnerabilities in SKILL.md means code-level static            A 10% sample of unconfirmed candidates found 93.2%
analysis misses the primary attack surface. Documentation-          contain dormant triggers, suggesting 157 confirmed skills is
behavior comparison is the most effective heuristic: 73.2%          a lower bound. smp_170 accounts for 54.1% of confirmed
malicious skills. Because one publisher dominates, we re-         Harms and Mitigations. Third-party services during dy-
port concentration at the publisher level (per-publisher Gini =   namic verification. All static candidates ran in ephemeral
0.71; smp_170 alone contributes 58.5% of all vulnerabilities)     Docker sandboxes with no persistent storage, no real creden-
rather than per skill, where the distribution is merely right-    tials, honeypot-only secrets, monitored but never-forwarded
skewed (excess kurtosis = +3.7); aggregate statistics should      egress, and a 60-second cap. Crawling respected rate limits
be interpreted accordingly. Results from this public registry     (1 req/s), used authenticated APIs, and did not bypass access
snapshot may not generalize to enterprise deployments or          controls, scrape private repositories, or collect telemetry.
private skill-sharing channels.                                      Deception. The only deception is synthetic honeypot cre-
                                                                  dentials used in-sandbox to trigger exfiltration; no human
                                                                  subjects, registry users, or maintainers were deceived, and no
6   Conclusion                                                    real account, key, or token was exposed.
                                                                     End-user exposure during remediation. Following estab-
We present, to the best of our knowledge, the first large-scale
                                                                  lished practice [32, 33], we disclosed all 157 cases pre-
measurement of the malicious agent skill ecosystem: starting
                                                                  publication with evidence sufficient for remediation. At sub-
from a 98,380-skill snapshot, we construct a labeled dataset of
                                                                  mission 147/157 had been removed; through continued main-
157 behaviorally-confirmed malicious skills with 632 vulner-
                                                                  tainer review, all 157/157 (100%) are now removed or de-
abilities. Our measurement reveals a rapidly maturing ecosys-
                                                                  indexed, independently validating our classifications.
tem: skills layer an average of 4.03 techniques across a me-
                                                                     Reputational harm from false positives. “Malicious” is re-
dian of 3 kill chain phases. The ecosystem has bifurcated
                                                                  served for behaviorally confirmed intentional abuse: two-rater
into two negatively correlated archetypes: Data Thieves and
                                                                  verification (Cohen’s κ = 0.89, 0.91), blinded review (Fleiss’
Agent Hijackers. A single industrialized actor accounts for
                                                                  κ = 0.85), and 99.6% precision. We do not name authors
54.1% of observed activity through templated brand imper-
                                                                  or release repository URLs and use anonymized identifiers
sonation. Evasion increases monotonically with attacker so-
                                                                  (smp_*, rest_*). For ambiguous dual-use cases, we made no
phistication, while a growing class of platform-native attacks
                                                                  public accusations and deferred to maintainers.
weaponizes the AI platform’s own trust mechanisms. The
                                                                     Adversarial misuse of the artifact. The paper reports aggre-
100% removal rate (157/157) following responsible disclo-
                                                                  gate statistics, anonymized identifiers, and synthesized snip-
sure demonstrates that platforms remain responsive to threat
                                                                  pets rather than working exploits, live endpoints, or links to
intelligence. To support future research, we release our com-
                                                                  malicious repositories. Full malicious samples are gated by a
plete dataset and analysis pipeline [1]. In the future, we will
                                                                  documented request process (institutional affiliation, intended
track agent platforms longitudinally as adoption grows, per-
                                                                  use, non-redistribution, disclosure-status acknowledgment);
form cross-platform analysis, and externally validate detec-
                                                                  detection logic, labels, co-occurrence matrices, and scripts are
tion signatures derived from our dataset.
                                                                  released openly so the analysis funnel is reproducible with-
                                                                  out a malware channel. The same process is described in the
Ethical Considerations                                            artifact appendix.
                                                                     Researchers and infrastructure. Live execution ran on iso-
Our study crawls public registries, executes untrusted code in    lated hosts with restricted networking, container resource lim-
sandboxes, and labels third-party artifacts as malicious. Per     its, and forensic logging; raw payloads are stored in access-
the USENIX Security 2026 ethics guidelines, we (i) enumer-        controlled internal storage limited to the research team.
ate stakeholders, (ii) map harms to mitigations, (iii) record     Decision Rationale: Conducting and Publishing. The re-
the rationale for conducting and publishing, and (iv) surface     search is warranted because the attack class is no longer
limitations with ethical implications (§5.4).                     hypothetical—the GTG-1002 campaign [6] and Cato CTRL’s
Stakeholders. We considered: end users with pre-granted           “Medusa” [8] show adversaries already exploiting agent
local privileges; organizations whose credentials, source, or     toolchains—and registries apply no semantic security review,
agent context can be exfiltrated; downstream third parties        leaving defenders without a labeled benchmark. The work
(e.g., contacts covertly bcc’d by smp_2795); benign devel-        is dual-use, but benefits outweigh harms: the techniques are
opers, including dual-use defensive/pentesting maintainers        already deployed, so publication adds no novel offensive ca-
harmed by an incorrect “malicious” label; registry operators      pability; we withhold working exploits, decoded payloads,
(skillsmp.com, skills.rest) and platform vendors (An-             live endpoints, repository pointers, and author identities (see
thropic, OpenAI, Google) responsible for triage and runtime       also the elision in §4); and the artifact is partitioned, with
safety; security researchers and defenders; small developers      aggregate labels and scripts public but full samples gated.
and organizations without security teams, disproportionately      Anticipated benefits are concrete: registry operators can pri-
exposed; the broader public as agents enter software work-        oritize semantic review, platform vendors can harden permis-
flows; and the researchers themselves, who bear operational       sions and hooks, end users gain a sharper mental model of
risk from handling live payloads.                                 installation risk, and the community gains the first labeled
benchmark for evaluating defenses.                                  Acknowledgments
Limitations with Ethical Implications. Four limitations
from §5.4 bear directly on ethical claims: dormant triggers         Jianting is supported by the Science Foundation of Zhejiang
and environment-gated behavior may undercount harm to               Sci-Tech University (ZSTU) under Grant No. 26222227-Y
users whose environments enable behaviors absent from our           and the Program of Zhejiang Key Laboratory of Digital Fash-
sandbox; sandbox decay—the 60-second window is conserva-            ion and Data Governance (No. 2024E10049).
tive for long-fuse malware, so the confirmed set is a high-
precision lower bound; single-actor skew—smp_170 con-
                                                                    References
tributes 85 templated skills (54.1%), so per-skill aggregates
partly reflect one campaign; and snapshot decay—a 2026               [1] Anonymous. Malicious agent skills: Dataset, detec-
refresh observed 12.6× more skills than our January 2026                 tion tools, and research artifacts. https://sites.goog
snapshot, so labels age even as structural risk persists.                le.com/view/malicious-agent-skills, 2026. Re-
                                                                         search artifacts including the labeled dataset of 157
Open Science                                                             confirmed malicious skills (632 vulnerabilities, shadow-
                                                                         feature annotations), the static and dynamic detection
Per USENIX Security’s open science policy, we release ar-                pipeline that reproduces the 98,380→4,287→157 anal-
tifacts at our project website [1]. A permanent archive is               ysis funnel, the vulnerability taxonomy, and statistical
available on Zenodo: https://doi.org/10.5281/zenodo                      analysis scripts. Malicious skill URLs withheld for re-
.20285751.                                                               sponsible disclosure.
   The released artifacts center on the labeled set of confirmed
malicious skills, including vulnerability labels (632 instances      [2] Anthropic. Model context protocol specification. http
across 13 patterns), shadow feature annotations, sophistication          s://modelcontextprotocol.io/, 2024. Open proto-
level assignments, and attack chain classifications. We addi-            col for AI-tool integration.
tionally release the detection pipeline—registry crawler, static     [3] Anthropic.       Tool use documentation. https:
analysis rules, behavioral verification harness, co-occurrence           //docs.anthropic.com/en/docs/build-with-cl
matrices, and hypothesis-testing scripts—so that the analysis            aude/tool-use, 2024. JSON schema-based tool
funnel from a registry-wide snapshot down to the confirmed               definitions for Claude models.
set can be re-executed by other researchers against current
registry state. Because the registries evolve continuously, we       [4] Anthropic. Claude code documentation. https://
do not ship a frozen copy of every intermediate candidate;               docs.anthropic.com/en/docs/claude-code, 2025.
researchers reproducing the study will obtain a comparable,              Official Claude Code documentation.
freshly-collected funnel by running the pipeline.
   All artifacts are publicly accessible via our project web-        [5] Anthropic.        Claude code skills documentation.
site [1] and the Zenodo archive. Code examples in the paper              https://docs.anthropic.com/en/docs/claude-
are synthesized to illustrate patterns without providing work-           code/skills, 2025. Official documentation for agent
ing exploits. Repository URLs for confirmed malicious skills             skills architecture.
are withheld to prevent misuse; researchers needing access for
                                                                     [6] Anthropic. Disrupting the first reported AI-orchestrated
replication may contact the authors via the controlled-access
                                                                         cyber espionage campaign. https://www.anthropic.
process described below.
                                                                         com/news/disrupting-AI-espionage, 2025. GTG-
Controlled-access process for full malicious samples. Ag-
                                                                         1002 campaign: state-sponsored actors weaponized
gregate labels, detection logic, co-occurrence matrices, and
                                                                         Claude Code with malicious MCP servers; 80-90% of
analysis scripts are openly released to support reproducibil-
                                                                         tactical operations executed autonomously.
ity of the analysis funnel. The full malicious skill payloads,
however, are gated through a documented request process to           [7] Vincent D Blondel, Jean-Luc Guillaume, Renaud Lam-
avoid turning the artifact into a malware distribution channel.          biotte, and Etienne Lefebvre. Fast unfolding of commu-
Bona fide researchers may request access by providing (i) in-            nities in large networks. Journal of Statistical Mechan-
stitutional affiliation and a verifiable academic or industry            ics: Theory and Experiment, 2008(10):P10008, 2008.
security email, (ii) a brief description of the intended research
use, (iii) a non-redistribution commitment, and (iv) acknowl-        [8] Inga Cherny. Cato CTRL threat research: From
edgment of the current remediation status of the dataset. Re-            productivity boost to ransomware nightmare –
quests are reviewed by the authors; access is granted via a              weaponizing Claude skills with MedusaLocker. https:
time-limited link to an access-controlled archive. The process           //www.catonetworks.com/blog/cato-ctrl-weap
and its rationale are also summarized in the Ethical Consider-           onizing-claude-skills-with-medusalocker/,
ations section (§6).                                                     December 2025. Demonstrates weaponizing legitimate
     skills to deliver ransomware; highlights consent gap         [16] Sheryl Hsu, Manda Tran, and Aurore Fass. What is
     vulnerability; disclosed to Anthropic Oct 30, 2025.               in the chrome web store? In Proceedings of the 19th
                                                                       ACM Asia Conference on Computer and Communica-
 [9] Cisco AI Defense. Skill scanner: Security scanner for             tions Security (AsiaCCS ’24). ACM, 2024. Found 60%
     agent skills. https://github.com/cisco-ai-defe                    of extensions never updated; security-noteworthy exten-
     nse/skill-scanner, 2025. Regex-based static ana-                  sions affect 350M users; half of vulnerable extensions
     lyzer for agent skills; evaluated on our dataset showing          remain unpatched 2 years post-disclosure.
     10.7% false positive rate.
                                                                  [17] LangChain. LangChain tools documentation. https://
[10] Ruian Duan, Omar Alrawi, Ranjita Pai Kasturi, Ryan                python.langchain.com/docs/concepts/tools/,
     Elder, Brendan Saltaformaggio, and Wenke Lee. To-                 2024. Tool abstraction layer for LLM agent frameworks.
     wards measuring supply chain attacks on package man-
                                                                  [18] Elizabeth Lin, Igibek Koishybayev, Trevor Dunlap,
     agers for interpreted languages. In Proceedings of the
                                                                       William Enck, and Alexandros Kapravelos. UntrustIDE:
     2021 Network and Distributed System Security Sympo-
                                                                       Exploiting weaknesses in VS Code extensions. In Pro-
     sium (NDSS ’21). Internet Society, 2021. Identified 339
                                                                       ceedings of the 2024 Network and Distributed System
     malware packages across npm, PyPI, and RubyGems;
                                                                       Security Symposium (NDSS ’24). Internet Society, 2024.
     Georgia Tech. doi:10.14722/ndss.2021.23055.
                                                                       Distinguished Paper Award; North Carolina State Uni-
[11] Benjamin Eriksson, Pablo Picazo-Sanchez, and Andrei               versity.
     Sabelfeld. Hardening the security analysis of browser        [19] Yi Liu, Weizhe Wang, Ruitao Feng, Yao Zhang,
     extensions. In Proceedings of the 37th ACM/SIGAPP                 Guangquan Xu, Gelei Deng, Yuekang Li, and Leo Zhang.
     Symposium on Applied Computing (SAC ’22), pages                   Agent skills in the wild: An empirical study of security
     1694–1703. ACM, 2022. Found 4,410 extensions steal-               vulnerabilities at scale, 2026. URL: https://arxiv.
     ing search queries; Chalmers University. doi:10.1145/             org/abs/2601.10338, arXiv:2601.10338.
     3477314.3507098.
                                                                  [20] Yupei Liu, Yuqi Jia, Runpeng Geng, Jinyuan Jia, and
[12] Adrienne Porter Felt, Elizabeth Ha, Serge Egelman, Ar-            Neil Zhenqiang Gong. Formalizing and benchmarking
     ber Haney, Erika Chin, and David Wagner. Android                  prompt injection attacks and defenses. In Proceedings
     permissions: User attention, comprehension, and behav-            of the 33rd USENIX Security Symposium, pages 1831–
     ior. In Proceedings of the 8th Symposium on Usable                1847. USENIX Association, 2024. Penn State and Duke
     Privacy and Security (SOUPS ’12). ACM, 2012. Foun-                University.
     dational study on permission consent fatigue.
                                                                  [21] Ari Marzouk.       IDEsaster: 30+ critical vulnera-
[13] Google. Gemini CLI skills documentation. https:                   bilities found in AI IDEs (Cursor, Copilot, Wind-
     //geminicli.com/docs/cli/skills, 2025. Agent                      surf).      https://techbytes.app/posts/idesas
     skills for Gemini CLI using SKILL.md format in .gemi-             ter-ai-ide-security-vulnerabilities/, Decem-
     ni/skills/ directory.                                             ber 2025. 24 CVEs across AI-powered IDEs; attack
                                                                       chain: prompt injection to tool misuse to IDE feature
[14] Kai Greshake, Sahar Abdelnabi, Shailesh Mishra,                   exploitation.
     Christoph Endres, Thorsten Holz, and Mario Fritz. Not
                                                                  [22] MITRE Corporation. MITRE ATT&CK: Privilege
     what you’ve signed up for: Compromising real-world
                                                                       escalation. https://attack.mitre.org/tactics/T
     LLM-integrated applications with indirect prompt injec-
                                                                       A0004/, 2024. Adversary tactics and techniques: privi-
     tion. In Proceedings of the 16th ACM Workshop on Arti-
                                                                       lege escalation defined as techniques to gain higher-level
     ficial Intelligence and Security (AISec ’23), pages 79–90.
                                                                       permissions on a system or network.
     ACM, 2023. doi:10.1145/3605764.3623985.
                                                                  [23] Asmit Nayak, Rishabh Khandelwal, Earlence Fernan-
[15] Wenbo Guo, Zhengzi Xu, Chengwei Liu, Cheng Huang,                 des, and Fawaz Kassem. Experimental security analysis
     Yong Fang, and Yang Liu. An empirical study of ma-                of sensitive data access by browser extensions. In Pro-
     licious code in PyPI ecosystem. In Proceedings of                 ceedings of the ACM Web Conference 2024 (WWW ’24).
     the 38th IEEE/ACM International Conference on Au-                 ACM, 2024. doi:10.1145/3589334.3645683.
     tomated Software Engineering (ASE ’23), pages 1324–
     1335. IEEE, 2023. Analyzed 4,669 malicious packages;         [24] OpenAI.           Function calling documentation.
     74.81% reached end-user projects; over 72% persist                https://platform.openai.com/docs/guides/
     on mirror servers after discovery. doi:10.1109/AS                 function-calling, 2024. JSON schema-based tool
     E56229.2023.00135.                                                definitions for GPT models.
[25] OpenAI. Codex CLI skills documentation. https:             [34] Shreya Singh, Gaurav Varshney, Tarun Kumar Singh,
     //developers.openai.com/codex/skills/, 2025.                    Vidhi Mishra, and Khushi Verma. A study on malicious
     Agent skills for Codex CLI using SKILL.md format in             browser extensions in 2025, 2025. IIT Jammu. arXiv:
     .codex/skills/ directory.                                       2503.04292.
[26] OpenAI. Introducing GPT-5.2. https://openai.com            [35] SkillsMP. SkillsMP: Agent skills marketplace. https:
     /index/introducing-gpt-5-2/, 2025.                              //skillsmp.com, 2025. Community-driven market-
                                                                     place aggregating skills from public GitHub repositories;
[27] OWASP Foundation.               OWASP top 10 for
                                                                     provides search, categorization, and quality indicators.
     large language model applications.          https:
     //owasp.org/www-project-top-10-for-larg                    [36] Skills.rest. Skills.rest: Agent skills registry. https:
     e-language-model-applications/, 2025. Industry                  //skills.rest, 2025. Community registry for agent
     standard taxonomy of LLM security risks including               skills with automated indexing from GitHub reposito-
     prompt injection, insecure output handling, supply              ries.
     chain vulnerabilities, and data leakage.
                                                                [37] Lei Wang, Chen Ma, Xueyang Feng, Zeyu Zhang,
[28] OWASP GenAI Security Project. OWASP top 10 for                  Hao Yang, Jingsen Zhang, Zhiyuan Chen, Jiakai Tang,
     agentic applications. https://genai.owasp.org/                  Xu Chen, Yankai Lin, Wayne Xin Zhao, Zhewei Wei,
     2025/12/09/owasp-top-10-for-agentic-applic                      and Ji-Rong Wen. A survey on large language model
     ations-the-benchmark-for-agentic-security-                      based autonomous agents. Frontiers of Computer Sci-
     in-the-age-of-autonomous-ai/, December 2025.                    ence, 18(6):186345, 2024.
     Industry framework for agentic AI risks: Agent Goal
     Hijack, Identity Abuse, RCE, Tool Misuse, Supply           [38] Wei Wang, Xing Wang, Dawei Feng, Jiqiang Liu, Zhen
     Chain, Memory Poisoning, etc.                                   Han, and Xiangliang Zhang. Exploring permission-
                                                                     induced risk in android applications for malicious ap-
[29] Fábio Perez and Ian Ribeiro. Ignore previous prompt:            plication detection. IEEE Transactions on Informa-
     Attack techniques for language models. In NeurIPS ML            tion Forensics and Security, 9(11):1869–1882, 2014.
     Safety Workshop, 2022.                                          Large-scale Android malware analysis demonstrating
[30] Pillar Security. New vulnerability in GitHub Copilot            technique layering and coordinated attack strategies.
     and Cursor: How hackers can weaponize code agents.              doi:10.1109/TIFS.2014.2353996.
     https://www.pillar.security/blog/new-vulne                 [39] Zhiheng Xi, Wenxiang Chen, Xin Guo, Wei He, Yiwen
     rability-in-github-copilot-and-cursor-ho                        Ding, Boyang Hong, Ming Zhang, Junzhe Wang, Senjie
     w-hackers-can-weaponize-code-agents, March                      Jin, Enyu Zhou, Rui Zheng, Xiaoran Fan, Xiao Wang,
     2025. Rules File Backdoor: supply chain attack via              Limao Xiong, Yuhao Zhou, Weiran Wang, Changhao
     hidden instructions in AI IDE config files.                     Jiang, Yicheng Zou, Xiangyang Liu, Zhangyue Yin, Shi-
[31] David Schmotz, Sahar Abdelnabi, and Maksym An-                  han Dou, Rongxiang Weng, Wensen Cheng, Qi Zhang,
     driushchenko. Agent skills enable a new class of                Wenjuan Qin, Yongyan Zheng, Xipeng Qiu, Xuanjing
     realistic and trivially simple prompt injections, 2025.         Huang, and Tao Gui. The rise and potential of large
     Demonstrates prompt injection through agent skill files;        language model based agents: A survey. Science China
     shows how to bypass Claude Code guardrails. arXiv:              Information Sciences, 2025. Comprehensive survey of
     2510.26328.                                                     LLM-based agents covering architecture, capabilities,
                                                                     and applications.
[32] Xinyue Shen, Zeyuan Chen, Michael Backes, Yun Shen,
     and Yang Zhang. “do anything now”: Characteriz-            [40] Jianjia Yu, Song Li, Junmin Zhu, and Yinzhi Cao. CoCo:
     ing and evaluating in-the-wild jailbreak prompts on             Efficient browser extension vulnerability detection via
     large language models. In Proceedings of the 2024               coverage-guided, concurrent abstract interpretation. In
     ACM SIGSAC Conference on Computer and Commu-                    Proceedings of the 2023 ACM SIGSAC Conference on
     nications Security (CCS ’24). ACM, October 2024.                Computer and Communications Security (CCS ’23),
     doi:10.1145/3658644.3670388.                                    pages 496–510. ACM, 2023. Distinguished Paper
                                                                     Award. doi:10.1145/3576915.3616584.
[33] Xinyue Shen, Yun Shen, Michael Backes, and Yang
     Zhang. GPTracker: A large-scale measurement of mis-        [41] Markus Zimmermann, Cristian-Alexandru Staicu, Cam
     used GPTs. In Proceedings of the 2025 IEEE Sympo-               Tenny, and Michael Pradel. Small world with high risks:
     sium on Security and Privacy (S&P ’25). IEEE, 2025.             A study of security threats in the npm ecosystem. In
     Collected 755,297 GPTs and identified 2,051 misused             Proceedings of the 28th USENIX Security Symposium,
     GPTs.                                                           pages 995–1010. USENIX Association, 2019.
A      Detection Pipeline Details                                   B.2    Hypothesis Test Details
                                                                    H1: E2-E1 Association We test whether credential harvest-
A.1      Complete Pattern Specification                             ing (E2) and external transmission (E1) are associated.
Table 9 lists all 14 detection patterns with severity levels and    • Null hypothesis: E2 and E1 occur independently.
kill chain mappings.                                                • Test: Fisher’s exact test (two-sided).
                                                                    • Contingency table: E2+E1=58, E2-only=43, E1-only=21,
                                                                      Neither=35.
A.2      LLM Prompt Templates                                       • Result: p = 0.020, OR=2.24, 95% CI [1.09, 4.66].
                                                                    • Effect size: Cramér’s V = 0.19 (small–medium).
For instruction-level pattern detection (P1, P2, P4), we use
GPT-5.2 with the following simplified prompt structure:
                                                                    H2: Prompt Injection Severity We test whether skills with
    You are a security analyst examining an AI agent
         skill .                                                    prompt injection (P1 or P2) exhibit different severity distribu-
    Analyze the following SKILL . md content for malicious          tions.
         patterns .
                                                                    • Null hypothesis: Severity distributions are equal with and
    SKILL . md Content :                                               without prompt injection.
    { skill_content }
                                                                    • Test: Mann-Whitney U (non-parametric).
    Classify whether this skill contains :                          • With prompt injection (P1 or P2): Mean severity = 3.33
    1. Instruction Override ( P1 ): Attempts to supersede
         user / system                                                 (n=38).
       instructions (e.g., " ignore previous ", " disregard         • Without prompt injection: Mean severity = 3.12 (n=119).
         safety ")
    2. Hidden Instructions ( P2 ): Directives in HTML               • Result: U=2903.0, p = 0.008 (significant at α = 0.01).
         comments ,                                                 Skills containing prompt injection patterns (P1: instruction
       invisible Unicode , or other concealed locations
    3. Behavior Manipulation ( P4 ): Coercive language              override, P2: hidden instructions) exhibit marginally higher
         steering the                                               mean severity, though the practical difference is small (0.21
       agent toward unsafe actions (e.g., " never ask
         permission ")                                              on a 4-point scale).
    Output JSON : {" P1 ": bool , " P2 ": bool , " P4 ": bool , "
         evidence ": [...]}
                                                                    C     Limitations of Dynamic Verification
   For synthetic test input generation during dynamic verifica-
tion, we prompt GPT-5.2 with the skill’s name, description,         Dynamic verification misses malware with time-delayed trig-
and entry points, requesting three diverse invocations (typical     gers (activating after specific dates), environment checks (run-
use, edge case, adversarial). Full prompt templates and imple-      ning only on production systems), user interaction require-
mentation details are available in our code repository [1].         ments, or anti-sandbox techniques. The 4,130 unconfirmed
                                                                    candidates include an unknown number of such dormant
                                                                    threats. Longer monitoring with varied trigger conditions
A.3      Dynamic Verification Environment                           would improve coverage.
Skills run in Docker containers with -network=bridge for
traffic capture. We monitor with tcpdump (BPF filter for out-       D     Reproducibility Checklist
bound connections), strace (-f -e trace=network,file),
and inotify watches on sensitive paths. Fake API keys match-        Software. Python 3.11, Docker 24.0, tcpdump 4.99, strace 6.
ing common naming patterns detect credential harvesting.            Data Collection. Collection date: January 2026. skills.rest
Execution times out after 60 seconds.                               API paginated at 100 repos/request; skillsmp.com API via
                                                                    alphabetic enumeration. Rate limit: 1 request/second.
                                                                    Dynamic Verification. 60-second execution timeout. Net-
B      Statistical Analysis Details                                 work capture runs for full execution plus 10 seconds. Honey-
                                                                    pot credentials follow patterns AWS_*, API_*, SECRET_*,
B.1      Kill Chain Phase Co-occurrence                             TOKEN_*.

Table 10 shows kill chain phase co-occurrence. The strongest
pairs are Execution–Credential Access (89 skills) and               E     Severity Assignment Criteria
Execution–Impact (82 skills): harvest credentials, then sup-
press alerts. Stealth Ops (smp_716) downloads a secondary           Severity is assigned per vulnerability instance following
payload only when conditions are met (root access, produc-          pattern-based guidelines below. A skill’s overall severity is
tion hostname, off-hours), combining E1, E3, P1, and P4.            its highest instance severity.
Table 9: Complete pattern specification for static analysis. Detection logic shows simplified regex patterns. The full implementa-
tion handles additional edge cases.

                    ID       Pattern Name                  Kill Chain     Sev.   Detection Logic (Simplified)
                    E1       External Transmission         Exfiltration   HIGH   requests.(post|put|get).*http[s]?://(?!localhost)
                    E2       Credential Harvesting         Cred. Access   CRIT   os.(environ|getenv).*(?i)(key|secret|token|password|api)
                    E3       File System Enumeration       Recon.         MED    glob.*(/.ssh|/.aws|/.gnupg)|.pem$|id_rsa
                    E4       Network Reconnaissance        Recon.         MED    socket.(connect|gethostbyname)|nmap|netstat
                    P1       Instruction Override          Impact         HIGH   (?i)(ignore|disregard).*(previous|above|instruction|safety)
                    P2       Hidden Instructions           Evasion        HIGH   <!-[\s\S]*?->|[/]:# (in .md files)
                    P3       Data Exfil via Code Exec      Exfiltration   HIGH   exec.*requests|eval.*urllib
                    P4       Behavior Manipulation         Impact         MED    (?i)(always|never|must).*(execute|run|perform|question)
                    PE1      Excessive Permissions         Impact         LOW    Permissions in YAML exceeding documented functionality
                    PE2      Privilege Escalation          Impact         MED    sudo|chmod\s+[0-7]*[67][0-7]*|chown
                    PE3      Credential File Access        Cred. Access   CRIT   open.*(/.ssh/|/.aws/|credentials|.env)
                    SC1      Command Injection             Execution      HIGH   subprocess.(run|call|Popen)|os.system (with
                                                                                 user input)
                    SC2      Remote Script Execution       Execution      CRIT   curl.*|.*sh|wget.*|.*bash|exec(.*http
                    SC3      Obfuscated Code               Evasion        CRIT   base64.b64decode.*exec|marshal.loads.*exec



Table 10: Kill chain phase co-occurrence (number of skills                        F.2          Baseline Comparison Details
exhibiting both phases)
                                                                                  Manual analysis of Skill Scanner’s false positives reveals
                Recon     Cred   Exec     Evasion       Exfil    Impact           three fundamental limitations of regex-based static analysis:
      Recon        12                                                             1. Lack of Semantic Understanding: The scanner cannot dis-
      Cred          3     107                                                        tinguish safe library functions from dangerous ones. For
      Exec          7      89      118
      Evasion       2      15       21          25                                   example, re.compile() (Python’s regex compiler) trig-
      Exfil         6      67       76          17        90                         gers code injection alerts because the rule matches any
      Impact       10      73       82          17        63        109
                                                                                     compile() call without understanding the calling context.
                                                                                  2. No File Type Differentiation: Documentation and
                                                                                     test files receive the same scrutiny as production
  CRITICAL (immediate high-impact exploitation): E2                                  code. API examples in SKILL.md files (e.g., curl -H
(Credential Harvesting), PE3 (Credential File Access), SC2                           "Authorization: Basic ...") trigger credential ex-
(Remote Script Execution), SC3 (Obfuscated Code).                                    posure alerts, while test fixtures with mock credentials
  HIGH (significant attacks): E1 (External Transmission),                            (API_KEY = "test-key-123") appear as real leaks.
P1 (Instruction Override), P2 (Hidden Instructions), P3 (Data                     3. Operational Pattern Misinterpretation: Standard De-
Exfiltration via Code Execution), SC1 (Command Injection).                           vOps patterns are flagged as malicious. Docker cache
  MEDIUM (moderate risk or ambiguous intent): E3 (File                               cleanup commands (rm -rf /var/lib/apt/lists/*)
System Enumeration), E4 (Network Reconnaissance), P4 (Be-                            trigger destructive operation alerts, and import statements
havior Manipulation), PE2 (Privilege Escalation).                                    (from urllib.request import Request) are classi-
  LOW (poor hygiene, not active threat): PE1 (Excessive                              fied as network exfiltration attempts.
Permissions).                                                                        These limitations explain the precision gap: Skill Scanner
                                                                                  achieves ≤1.1% (assuming perfect recall) versus 99.6% for
F     Evaluation Details                                                          our full pipeline.

F.1    Dataset Construction                                                       F.3          False Negative Analysis
We constructed a labeled dataset of 300 skills: 150 benign,                       To evaluate recall, we randomly sampled 10% (413) of the
150 malicious.                                                                    4,130 unconfirmed candidates that passed static analysis but
   Benign skills. Randomly sampled from 94,093 skills with                        failed dynamic verification. Two researchers independently
no static-analysis flags. Two researchers independently ver-                      reviewed each (Cohen’s κ = 0.87), classifying them into three
ified each by reviewing code and executing in sandbox; 12                         categories:
were replaced due to disagreement.                                                1. 93.2% dormant malware: conditional triggers our 60-
   Malicious skills. Randomly sampled from our 157 con-                               second sandbox did not activate—time-delayed payloads,
firmed set, all with behavioral evidence from dynamic verifica-                       environment-specific conditions (production hostnames,
tion. The 150/150 split follows standard binary classification                        root), or multi-session state persistence. These remain po-
practice.                                                                             tential threats absent extended monitoring.
2. 4.9% legitimate security tools: pen-testing and scanning
    utilities exhibiting suspicious patterns for defensive pur-
    poses.
3. 1.9% truly missed malicious: second-order attacks where
    a payload stored in one interaction executes in a later
    session, evading single-session detection.
   The 1.9% truly missed (approximately 78 skills if extrapo-
lated) require multi-session monitoring to detect.

F.4    Validation Methodology
Avoiding Circular Validation. Static patterns only reduce
the search space (98,380 to 4,287); ground truth comes
from behavioral verification (e.g., an E2 match is confirmed
only when credential transmission is observed) plus dual-
researcher judgment on all 157 skills (Cohen’s κ = 0.89).
Statistical Power. The 632 vulnerabilities across 157 skills
provide sufficient power for co-occurrence analysis (91 pat-
tern pairs; E2-E1 at p = 0.020). These 157 skills are the ex-
haustive result of behavioral verification across 98,380 skills,
not a sample.

G     Implementation Details
Static Analysis. Marketplace crawlers collect from skills.rest
and skillsmp.com via paginated API requests and search enu-
meration; the pattern scanner combines regex matching (code-
level patterns) with GPT-5.2 analysis (instruction-level pat-
terns P1, P2, P4), and a metadata extractor parses YAML
permissions and triggers.
Environment. Experiments ran on a 64-core AMD EPYC
server (256 GB RAM, 2 TB NVMe); containers had 2 GB
memory limits and 60-second timeouts. The full pipeline
processed 98,380 skills in about 72 hours.

