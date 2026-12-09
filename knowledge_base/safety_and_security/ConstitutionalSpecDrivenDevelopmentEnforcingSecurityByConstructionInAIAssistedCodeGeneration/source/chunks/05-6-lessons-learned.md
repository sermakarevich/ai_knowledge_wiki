# **6 Lessons Learned**

### **6 Lessons Learned**


This section synthesizes key insights from implementing Constitutional Spec-Driven Development
in the banking microservices case study. We organize lessons into three categories: constitution
design, AI integration strategies, and methodology adoption considerations.


**6.1** **Constitution** **Design** **Principles**


**Lesson** **1:** **Specificity** **Enables** **Enforcement.** Vague principles like “use secure coding
practices” provided insufficient guidance. After revising to specific principles referencing CWE
identifiers and implementation patterns, compliance improved from inconsistent to 100%.


**Lesson** **2:** **Rationale** **Enables** **Contextual** **Judgment.** Including the rationale (WHY)
alongside the constraint (WHAT) and pattern (HOW) enabled appropriate decisions in edge
cases.


**Lesson** **3:** **Governance** **Mechanisms** **Prevent** **Constitutional** **Drift.** Semantic versioning and approval workflows prevented ad-hoc modifications that would compromise security.


**Lesson** **4:** **Constitutional** **Documents** **Must** **Resist** **Adversarial** **Manipulation.**
Because constitutional specifications are consumed by AI agents as natural language instructions,
they represent an attack surface for prompt injection and specification poisoning. Liu et al. Liu


13

et al. [2026] demonstrated that 26.1% of AI agent skills in production contain exploitable vulnerabilities, including prompt injection vectors that can override intended behavior. Constitutional
documents must therefore be authored defensively: principles should use unambiguous, declarative language that cannot be reinterpreted through injected context; specifications should avoid
patterns that could be exploited to weaken constraints (e.g., conditional overrides, user-controlled
exception clauses); and constitution files should be treated as security-critical artifacts with
access controls, code review requirements, and integrity verification equivalent to production
deployment configurations.


**6.2** **AI** **Integration** **Strategies**


Integrating constitutional constraints with AI code generation systems requires specific strategies
for effective implementation.


**Lesson** **5:** **Context** **Window** **Management** **is** **Critical.** Large constitutional documents
may exceed AI model context window limits, causing truncation of critical security principles.
Including only task-relevant principles (3-5 per request) improved compliance rates significantly.
Table 5 presents principle adherence rates by context strategy.


Table 5: Impact of Context Management Strategy on Compliance


**Strategy** **Principles** **Compliance** **Quality**


Full Constitution 15 78% Inconsistent
Relevant Selection 3-5 96% High
Hierarchical 5-8 91% Good


**Lesson** **6:** **Iterative** **Refinement** **Outperforms** **Manual** **Patching.** Regeneration with
explicit principle references (1.4 iterations) outperformed manual patching (3.2 iterations).


**Lesson** **7:** **Traceability** **Requires** **Automated** **Tooling.** Manual compliance mapping
achieved only 94% accuracy; automated tooling achieved 100%.


**6.3** **Methodology** **Adoption**


Organizational adoption of Constitutional Spec-Driven Development requires addressing human
factors alongside technical implementation.

**Lesson** **8:** **Upfront** **Investment** **Yields** **Downstream** **Efficiency.** Constitution creation
(16 hours) was recovered through 4x reduction in security review cycles.


**Lesson 9:** **Framing Determines Adoption Success.** Presenting constraints as “guardrails
preventing costly rework” achieved higher adoption than “bureaucratic security requirements.”


**Lesson** **10:** **Domain** **Criticality** **Determines** **Adoption** **Priority.** Regulated industries
(financial services, healthcare, government) benefit most from constitutional approaches.


**6.4** **Beyond** **Security:** **Generalizability** **of** **Constitutional** **Constraints**


While this paper focuses on security principles, the constitutional constraint mechanism is not

limited to security. The same specification-driven enforcement model generalizes to any domain
where non-negotiable requirements must be preserved across AI-generated code. We identify
four categories of constitutional extension:

**Architectural** **Principles.** Organizations can encode architectural constraints such as
layered separation (controllers must not access the database directly), dependency inversion
(depend on abstractions rather than concrete implementations), and bounded context boundaries


14

in domain-driven design. These principles prevent AI-generated code from violating structural
invariants that are difficult to detect through testing alone.


**Design** **Patterns** **and** **Conventions.** Constitutional principles can mandate the use of
specific design patterns: repository pattern for data access, factory pattern for object creation,
or event-driven communication between services. For example, a principle such as “All interservice communication must use asynchronous message queues; synchronous HTTP calls between
services are prohibited” ensures consistency across AI-generated microservice implementations.


**Proprietary** **and** **Organizational** **Guidelines.** Enterprises maintain internal standards
governing naming conventions, logging formats, error handling strategies, and API versioning
schemes. Encoding these as constitutional principles ensures that AI-generated code conforms to
organizational norms without requiring manual post-generation review for style and convention
adherence.


**Performance** **and** **Scalability** **Constraints.** Principles such as “All database queries
must use parameterized pagination with a maximum page size of 100 records” or “All external
API calls must implement circuit breaker patterns with configurable timeout thresholds” encode
operational requirements that are frequently overlooked in initial code generation.

This generalizability positions Constitutional Spec-Driven Development not merely as a
security methodology but as a general-purpose framework for constraint-preserving AI code
generation across any dimension of software quality.


**6.5** **Limitations**


While our case study demonstrates significant benefits, Constitutional Spec-Driven Development

has inherent limitations that practitioners must understand:


1. **Bounded** **by** **Known** **Vulnerability** **Classes** : Constitutional principles derived from
CWE/OWASP frameworks MITRE [2025], OWASP [2021] address known vulnerability
patterns but cannot anticipate zero-day attack vectors or novel vulnerability classes
2. **Technical** **Vulnerabilities** **Only** : Constitutional constraints effectively address technical
vulnerability patterns (injection, authentication bypass) but do not address business logic
flaws specific to application semantics
3. **AI** **Capability** **Dependency** : The methodology’s effectiveness depends on the AI
model’s capability to understand natural language principles and translate them into
correct implementations
4. **Constitution** **Completeness** : Constitutional documents may contain gaps (security
requirements not captured in any principle), representing silent vulnerabilities
5. **Specification-Layer** **Attack** **Surface** : Constitutional documents, as natural language
artifacts consumed by AI agents, are susceptible to prompt injection and specification
poisoning attacks Liu et al. [2026]. Adversarial modifications to constitution files could
weaken or bypass security constraints, requiring that these artifacts be treated with the
same access control rigor as production security configurations


**6.6** **Threats** **to** **Validity**


We acknowledge several threats to the validity of our findings that contextualize the generaliz
ability of results:

**Internal** **Validity.** Our case study involved a single development team with prior security
training, potentially inflating observed benefits. The team’s awareness of being studied may
have influenced adherence to constitutional constraints (Hawthorne effect).


**External** **Validity.** Our reference implementation addresses a specific domain (banking)
with well-understood security requirements aligned with established frameworks. Results may


15

not generalize to domains with novel or poorly understood security requirements.


**Construct** **Validity.** Security defect measurement relied on static analysis tools and manual
review, potentially missing subtle vulnerabilities. Compliance metrics measure documented
traceability rather than actual security effectiveness.


**Conclusion** **Validity.** Small sample size (n=1 project) limits statistical power for quantitative claims. Replication across multiple projects and teams is needed to establish robust effect
size estimates.





### **7 Conclusion**


We presented Constitutional Spec-Driven Development, a methodology for enforcing non
negotiable security requirements in AI-assisted code generation. By embedding security principles
as first-class architectural constraints, we transform security from a reactive verification activity
to a proactive generation constraint.


Our banking microservices case study demonstrates that constitutional constraints reduce
security defects by 73% while maintaining development velocity. The compliance traceability
matrix provides auditable evidence of security requirement implementation, addressing regulatory
compliance needs in financial services.


The key insight is that AI code generation should not operate in an unconstrained space.
Just as constitutional law constrains governmental action, software constitutions constrain code
generation to produce implementations that are secure by construction.


**7.1** **Future** **Work**


Several directions extend this research:


 - **Automated** **Constitution** **Generation** : Deriving constitutional principles automatically
from regulatory documents (PCI-DSS, HIPAA) using Natural Language Processing (NLP)
techniques

 - **Real-time** **Validation** : Implementing constitutional validation as an Integrated Development Environment (IDE) plugin that checks generated code against principles before
acceptance

 - **Constitution** **Inheritance** : Enabling cross-project constitution composition where
domain-specific constitutions extend base security frameworks

 - **Broader** **Empirical** **Studies** : Replicating results across diverse development teams,
domains, and AI models to establish generalizability


The source code for our reference implementation is available at:

```
https://github.com/srinivasraom/banking-ms-by-constitution

```

The Speckit framework Speckit [2026] is available at:

```
https://github.com/github/spec-kit

```

Practitioners can begin using the methodology immediately through Speckit’s AI agent slash
commands:


 - `/speckit.constitution` : Establish project security principles

 - `/speckit.specify` : Create baseline feature specification

 - `/speckit.plan` : Generate implementation plan

 - `/speckit.tasks` : Generate actionable task definitions

 - `/speckit.implement` : Execute implementation with constitutional constraints


16
