> [[index|Wiki]] | [[summary|Summary]] | [[beginner|Beginner]]
# Constitutional Spec-Driven Development: Enforcing Security by Construction in AI-Assisted Code Generation — Intermediate

## The problem

AI-assisted coding has changed how fast working software appears. A short prompt such as "create a user
registration endpoint" now yields a complete implementation within seconds, and more than 70 percent of
professional developers now use such assistance regularly, compared with occasional use only a few years ago.
The catch is what the model optimizes for: functional correctness learned from training code, not security
in your deployment context.

That mismatch shows up as working but exploitable code. The paper's recurring examples are familiar from
real reviews: database queries built by concatenating user input into SQL strings, plaintext passwords written
into audit logs for "complete traceability," account lookup by number with no ownership check, and transfer
endpoints accepting unconstrained floating-point amounts. Each runs in a demo and each opens a classic
weakness such as injection, exposure, broken access control, or invalid input.

The cited measurements make the scale concrete. GitHub Copilot produces vulnerable code in about 40 percent
of security-relevant scenarios, compared with near-zero tolerance in regulated banking software. Developers
using AI assistance write less secure code than manual coders in the cited study, partly through over-reliance
on authoritative-looking output. A survey of 31,132 AI agent skills found 26.1 percent contain at least one
vulnerability, compared with the expectation that shared skills are safe to reuse, including prompt injection.

The paper argues the root cause is architectural. Assistants process each request independently with no persistent
constraints, producing four failure modes. Inconsistency means security must be restated per prompt, so rules like
"use parameterized queries" are forgotten. Incompleteness means developers omit what feels obvious while the model
cannot infer that banking needs stronger guarantees than a prototype. Drift means a secure authentication decision
from sprint one does not propagate to sprint five. Unverifiability means no systematic check covers the codebase.

Post-hoc controls do not close that gap at generation speed. Review, penetration testing, and static analysis inspect
code after it exists, which becomes inadequate when AI accelerates generation by orders of magnitude compared with
manual output. In banking the cost is regulatory as well as technical: PCI-DSS, SOC 2, and GDPR apply, and a single
injection flaw can expose millions of records and trigger fines exceeding 10 million dollars plus litigation and
reputational harm, compared with the small cost of catching the flaw before generation.

## Main ideas

1. **Versioned software constitution as first-class architecture.** The constitution is a hierarchical, versioned
document encoding non-negotiable requirements as machine-readable principles. Each principle carries an identifier
such as SEC-002, an explicit weakness reference such as CWE-89 for SQL injection, a MUST/SHOULD/MAY level per RFC 2119,
a constraint stating what must hold, an implementation pattern showing how to satisfy it, and a rationale explaining
the attack vector. It specifies what must hold rather than prescribing technology, sits above all downstream artifacts,
and uses semantic versioning with approvals so no single prompt can silently weaken it. The paper claims this as the
first formalization combining Design by Contract, Constitutional AI, and spec-driven development for AI engineering.

2. **Hierarchical spec-driven workflow with constitutional propagation.** Constraints flow downward through three
specification-layer artifacts into generated code. Feature specifications in spec.md define what to build within
constitutional bounds. Implementation plans in plan.md detail how to build it, with security embedded at design level
including technology choices and data models. Task definitions in tasks.md provide atomic work items that generation
can execute within those bounds. The point is propagation: an early decision such as "all queries use the ORM" reaches
later features automatically, compared with per-prompt reminders that decay over time.

3. **Compliance traceability matrix for audit and regression control.** Every principle maps bidirectionally to
concrete artifacts at file and line-number granularity, with technique recorded alongside location. The matrix serves
audit support for regulators, change impact analysis when files change, gap detection for unimplemented requirements,
and regression prevention through targeted testing. It turns compliance from informal notes written after the fact into
verifiable coverage generated alongside the code.

4. **Banking reference constitution, secure patterns, and security-selected stack.** The paper concretizes the framework
with a version 1.0.0 banking constitution of 15 principles across four categories, addressing 10 critical vulnerability
types compared with the broader CWE universe it draws from. Categories cover security-first rules, input validation,
authentication and authorization, and secure data handling, from XSS and injection through weak credentials and log
injection. Patterns include parameterized SQLAlchemy queries instead of f-string SQL, Pydantic v2 validation with strict
email, password, phone, and age rules plus bounded decimal transfers, JWT bearer auth with typed claims and 15-minute
expiry with environment secrets, and ownership checks returning uniform denial. Stack selection itself becomes security:
tools whose native mechanisms satisfy principles by default, such as ORM parameterization and declarative schemas.

## How it works

Work starts with constitution ratification before feature code. In the case study this took days one to two of week one
and produced 15 principles from CWE and MITRE analysis, compared with starting directly on features as in unconstrained
generation. Feature specification follows on days three to four for authentication, accounts, and transactions, then
implementation planning on day five identifies the enforcement points, 47 code locations in the study compared with
leaving enforcement points implicit until review.

Generation happens inside those bounds. Each task carries only the principles relevant to that task plus spec and plan
context, rather than the whole constitution on every call. The model generates a small unit, constitutional validation
checks it against the cited principles, and failures are fixed by regeneration with an explicit principle reference rather
than hand-patching. The four rejected outputs show the loop. Dynamic SQL with f-strings, violating SEC-002, was replaced
by an ORM query through the model layer. Plaintext passwords in audit logs, violating SEC-015, were replaced by redacted
entries carrying only email, phone, and customer identifier. Account retrieval without ownership checks, violating SEC-010,
was replaced by a version requiring the authenticated identity with ownership verification and uniform denial. Transfers
accepting unconstrained floats, violating SEC-006 and SEC-007, were replaced by patterned identifiers, bounded decimals
with two places, distinct-account checks, balance verification, and string serialization.

The stack reinforces the same constraints so correct use is compliant use. SQLAlchemy gives parameterized queries satisfying
SEC-002 by construction compared with manual string building that invites injection. Pydantic v2 gives declarative schemas
satisfying SEC-006 without manual parsing, with EmailStr mail, length-bounded passwords, E.164 phone patterns, an 18-or-older
validator, and FastAPI turning violations into standardized 422 responses. JWT handling with typed claims, expiration defaulting
to 15 minutes compared with non-expiring tokens, and environment-loaded secrets satisfies authentication, session, and storage
principles together. Ownership checks after retrieval with identical denial messages satisfy authorization while hiding whether
an account exists.

Verification closes the loop with matrix generation. Each principle from SEC-001 through SEC-015 is mapped to paths, line
numbers, and techniques: password hashing with bcrypt cost 12 compared with weaker hashing, JWT with standard libraries,
OAuth2 bearer wiring, ownership verification in the account service, ORM use across services, Pydantic schemas, origin
whitelisting, generic errors, log redaction, and short-lived tokens. The build is called secure only after gap checks pass,
compared with declaring done when tests merely pass.

## Evidence

The paper builds the same banking requirements twice with the same assistant, Claude, and the same developer: once with
constitutional constraints and once without, the vibe-coding baseline. The comparison is therefore constitutional versus
unconstrained on identical scope and staffing, not a different team or tool.

Defects and reviews favor the constitutional build. Violations fell to 3 under constitutional development compared with 11
under unconstrained development, a 73 percent reduction. Review iterations fell to 1 under constitutional development compared
with 4 under unconstrained development, a 75 percent reduction. Security code rose to 847 lines under constitutional development
compared with 612 lines under unconstrained development, 38 percent more thorough, so fewer violations came with more explicit
enforcement code rather than less functionality.

Speed and documentation move the same way. Time to first secure build fell to 4 days under constitutional development compared
with 9 days under unconstrained development, 56 percent faster, because less late rework was needed. Compliance documentation
rose to 100 percent under constitutional development compared with 23 percent under unconstrained development, 4.3 times the
coverage, because the matrix is produced in the workflow rather than reconstructed afterward.

Coverage verification for the constitutional build reports 15 of 15 principles implemented compared with partial implementation
in the baseline, mapped to 47 code locations compared with ad-hoc placement, with 10 of 10 in-scope vulnerability types
addressed compared with gaps left in the baseline, and 0 gaps compared with unmapped requirements. Effort concentrated on
authentication at 25 percent of security effort compared with smaller shares for authorization, validation, injection, data
protection, and session management, reflecting OAuth2, token lifecycle, and hashing complexity.

Three smaller measurements explain why it works. Specificity matters: vague guidance produced inconsistent compliance compared
with specific principles referencing weaknesses and patterns, which reached full compliance. Context selection matters: the full
15-principle constitution in every request achieved 78 percent compliance with inconsistent quality compared with 96 percent
with high quality for 3 to 5 task-relevant principles, while a 5-to-8 principle hierarchical variant reached 91 percent with
good quality. Fix strategy matters: regeneration with principle references averaged 1.4 iterations compared with 3.2 iterations
for manual patching, and automated mapping reached 100 percent accuracy compared with 94 percent for manual mapping.

Bounds are explicit. Coverage addresses known weakness classes compared with zero-day vectors it cannot anticipate, and technical
flaws such as injection and bypass compared with business-logic flaws it does not claim to catch. Effectiveness depends on model
capability compared with guaranteed enforcement, incomplete constitutions leave silent gaps compared with verified completeness,
and the constitution is itself an attack surface needing production-grade controls compared with ordinary documentation. Validity
is limited by a single-team single-project banking study with trained developers and static-analysis measurement compared with
multi-team replication still needed.

## How to apply it

Write the constitution before features, with each principle specific enough to enforce. Name the weakness, state the MUST-level
constraint, give the accepted pattern, and record the attack rationale. Vague exhortation fails where the paper saw inconsistent
compliance compared with full compliance after principles referenced concrete weaknesses and patterns. Version with semantic
versioning and approvals so changes are deliberate compared with ad-hoc edits that cause drift.

Treat the constitution as security-critical code. Use unambiguous declarative language with no user-controlled overrides, because
agent-consumed language can be injected or poisoned, a risk underscored by 26.1 percent of 31,132 surveyed skills containing a
vulnerability compared with the assumption that specifications are neutral. Give constitution files production-grade access controls,
review, and integrity checks matching deployment configuration rather than ordinary notes.

Manage context on every call. Select only 3 to 5 relevant principles compared with the full 15-principle document, since relevant
selection reached 96 percent high-quality compliance compared with 78 percent inconsistent compliance for full stuffing. On rejection,
regenerate with an explicit principle citation rather than hand-patching, since regeneration averaged 1.4 iterations compared with
3.2 for manual fixes. Automate traceability rather than mapping by hand, since tooling reached 100 percent accuracy compared with
94 percent manual.

Budget the upfront cost as rework prevention. The study spent 16 hours on constitution creation compared with near-zero upfront
specification in the baseline, recovered through a 4-times review reduction from 4 iterations to 1. Frame constraints as guardrails
preventing rework compared with bureaucracy, prioritize regulated domains such as finance, healthcare, and government where audit pays
first, and reuse the model beyond security for architecture, patterns, standards, and operational limits wherever a requirement must
survive generation intact.
