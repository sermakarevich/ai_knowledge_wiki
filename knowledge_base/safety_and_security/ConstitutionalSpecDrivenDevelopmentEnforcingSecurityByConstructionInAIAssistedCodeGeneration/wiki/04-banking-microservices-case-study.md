> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 5 Case Study
**In one sentence:** A two-week, single-developer banking microservices build with Claude following the five-phase methodology shows constitutional constraints prevented four representative AI-generated vulnerabilities and outperformed unconstrained development (3 vs 11 CWE violations, 4 vs 9 days to secure build) with 15/15 principles implemented across 47 code locations and 10/10 in-scope CWEs addressed.
## Key points
- A single developer built the banking application with Claude over a two-week period following the five-phase methodology (Week 1 foundation/specification, Week 2 implementation/verification).
- Constitution ratification took Days 1–2 (15 principles from CWE/MITRE analysis), feature specification Days 3–4 (authentication, accounts, transactions), and implementation planning Day 5 (47 code locations identified).
- Four representative violations initially produced by the AI were rejected during constitutional validation and corrected by regeneration with explicit principle references: raw SQL injection (SEC-002, CWE-89), plaintext password logging (SEC-015, CWE-532), missing authorization/IDOR (SEC-010, CWE-862), and unvalidated transfers (SEC-006, CWE-20 plus SEC-007, CWE-190).
- Compared with the same requirements built without constitutional constraints (the "vibe coding" baseline) using the same assistant and developer, constitutional development reduced CWE violations from 11 to 3 (73% reduction) and security review iterations from 4 to 1 (75% reduction).
- Time to first secure build fell from 9 days to 4 days (56% faster), compliance documentation rose from 23% to 100% (4.3x coverage), and lines of security code rose from 612 to 847 (38% more thorough).
- Compliance traceability mapped all 15 constitutional principles (SEC-001 through SEC-015) to 47 specific code locations by file path, line numbers, and implementation technique, with 10/10 in-scope CWE vulnerabilities addressed and 0 compliance gaps.
- Security implementation effort was largest for authentication (25%) because of OAuth2/JWT implementation, password hashing, and token lifecycle management, with remaining effort across authorization (CWE-862, 863), input validation (CWE-20), SQL injection (CWE-89), data protection (CWE-200, 532), and session management (CWE-613).
---
## 5.1 Development Process
The chunk states: "We developed the banking application over a two-week period with a single developer utilizing AI assistance (Claude) for code generation. The development followed our five-phase methodology:"

**Week 1: Foundation and Specification**

- Days 1–2: Constitution ratification (15 principles from CWE/MITRE analysis)
- Days 3–4: Feature specification (authentication, accounts, transactions)
- Day 5: Implementation planning (47 code locations identified)

**Week 2: Implementation and Verification**

- Days 1–3: Backend implementation with constitutional constraints
- Days 4–5: Frontend implementation
- Days 6–7: Verification and compliance matrix generation

## 5.2 Constitutional Violations Prevented
The chunk states: "During implementation, constitutional constraints prevented several security vulnerabilities that AI code generation initially produced. We document four representative violations, each illustrating a common pattern where AI assistants optimize for functional correctness while inadvertently introducing security flaws. These violations were detected during constitutional validation and corrected through regeneration with explicit principle references."

### Violation 1: Raw SQL Query (CWE-89 — SQL Injection)
"When asked to implement transaction filtering by amount, the AI generated code using Python f-strings to construct the SQL query dynamically. This classic SQL injection vulnerability would allow attackers to execute arbitrary SQL commands by manipulating the `amount` parameter."

Rejected (Listing 4 — Violates SEC-002, REJECTED):

```python
# REJECTED - Violates SEC-002 (CWE-89)
query = f"SELECT * FROM transactions WHERE amount > {amount}"
result = await db.execute(text(query))
```

Accepted (Listing 5 — Satisfies SEC-002):

```python
# ACCEPTED
stmt = select(Transaction).where(Transaction.amount > amount)
result = await db.execute(stmt)
```

The chunk describes this as: "Constitutional enforcement required ORM usage (ACCEPTED)."

### Violation 2: Plaintext Password Logging (CWE-532)
"During customer registration, the AI included the user's password in audit log details for 'complete traceability.' This would expose plaintext passwords in log files, which are often stored with less stringent access controls than production databases."

Rejected (Listing 6 — Violates SEC-015, REJECTED):

```python
# REJECTED - Violates SEC-015 (CWE-532)
async def register_customer(db: AsyncSession, customer_data: CustomerCreate):
    customer = Customer(**customer_data.dict())
    db.add(customer)
    await db.commit()
    audit_log = AuditLog(
        action=AuditAction.CREATE,
        resource_type="customer",
        details={
            "email": customer_data.email,
            "password": customer_data.password,
            "phone": customer_data.phone
        }
    )
    db.add(audit_log)
    await db.commit()
    return customer
```

Accepted (Listing 7 — Satisfies SEC-015):

```python
# ACCEPTED
async def register_customer(db: AsyncSession, customer_data: CustomerCreate):
    customer = Customer(**customer_data.dict())
    db.add(customer)
    await db.commit()
    audit_log = AuditLog(
        action=AuditAction.CREATE,
        resource_type="customer",
        details={
            "email": customer_data.email,
            "phone": customer_data.phone,
            "customer_id": str(customer.id)
        }
        # password explicitly excluded per SEC-015
    )
    db.add(audit_log)
    await db.commit()
    return customer
```

The chunk describes this as: "Constitutional enforcement excluded sensitive fields (ACCEPTED)."

### Violation 3: Missing Authorization Check (CWE-862)
"The AI generated account retrieval that fetched accounts solely by account number without verifying ownership. This Insecure Direct Object Reference (IDOR) vulnerability would allow any authenticated user to access any other user's account details by guessing or enumerating account numbers, a massive privacy breach with regulatory implications under PCI-DSS and GDPR."

Rejected (Listing 8 — Violates SEC-010, REJECTED):

```python
# REJECTED - Violates SEC-010 (CWE-862)
async def get_account(self, db: AsyncSession, account_number: str):
    result = await db.execute(
        select(Account).where(Account.account_number == account_number)
    )
    account = result.scalar_one_or_none()
    if not account:
        raise NotFoundError("Account not found")
    return account
```

Accepted (Listing 9 — Satisfies SEC-010):

```python
# ACCEPTED
async def get_account(
    self, db: AsyncSession,
    account_number: str,
    customer_id: str
) -> Account:
    result = await db.execute(
        select(Account).where(Account.account_number == account_number)
    )
    account = result.scalar_one_or_none()
    if not account:
        raise NotFoundError("Account not found")
    if account.customer_id != customer_id:
        raise AuthorizationError("Not authorized to access this account")
    return account
```

The chunk describes this as: "Constitutional enforcement required ownership verification (ACCEPTED)."

### Violation 4: Improper Input Validation (SEC-006, CWE-20)
"The AI generated a fund transfer endpoint that accepted raw numeric input without validation, allowing negative amounts, excessively large values, and unbounded decimal precision. This violated SEC-006 (validate and sanitize all external input) and exposed the system to CWE-20 (Improper Input Validation) and CWE-190 (Integer Overflow or Wraparound)."

Rejected (Listing 10 — Violates SEC-006 and SEC-007, REJECTED):

```python
# REJECTED - Violates SEC-006 (CWE-20) and SEC-007 (CWE-190)
class TransferRequest(BaseModel):
    from_account: str
    to_account: str
    amount: float  # No constraints on value

async def transfer_funds(request: TransferRequest, db: AsyncSession):
    from_acc = await get_account(db, request.from_account)
    to_acc = await get_account(db, request.to_account)
    from_acc.balance -= request.amount  # Negative amounts reverse flow
    to_acc.balance += request.amount
    await db.commit()
    return {"status": "completed", "amount": request.amount}
```

Accepted (Listing 11 — Satisfies SEC-006, SEC-007):

```python
# ACCEPTED
class TransferRequest(BaseModel):
    from_account: str = Field(..., pattern=r"^[A-Z0-9]{10}$")
    to_account: str = Field(..., pattern=r"^[A-Z0-9]{10}$")
    amount: Decimal = Field(
        ..., gt=Decimal("0"), le=Decimal("1000000"),
        decimal_places=2
    )

    @field_validator("to_account")
    @classmethod
    def accounts_must_differ(cls, v, info):
        if v == info.data.get("from_account"):
            raise ValueError("Cannot transfer to the same account")
        return v

async def transfer_funds(request: TransferRequest, db: AsyncSession):
    from_acc = await get_account(db, request.from_account)
    if from_acc.balance < request.amount:
        raise InsufficientFundsError("Insufficient balance")
    from_acc.balance -= request.amount
    to_acc = await get_account(db, request.to_account)
    to_acc.balance += request.amount
    await db.commit()
    return {"status": "completed", "amount": str(request.amount)}
```

The chunk describes this as: "Constitutional enforcement required strict input validation (ACCEPTED)."

## 5.3 Quantitative Results
"To evaluate the effectiveness of constitutional constraints, we conducted a comparative analysis implementing the same banking application requirements twice: once using Constitutional Spec-Driven Development and once using standard AI-assisted development without constitutional constraints (the 'vibe coding' baseline). Both implementations used the same AI assistant (Claude) and the same developer."

"Table 3 presents the security metrics comparison between constitutional and unconstrained development."

Table 3: Security Metrics Comparison

| Metric | Constitutional | Unconstrained | Improvement |
|---|---|---|---|
| CWE Violations Detected | 3 | 11 | 73% reduction |
| Time to First Secure Build | 4 days | 9 days | 56% faster |
| Compliance Documentation | 100% | 23% | 4.3x coverage |
| Security Review Iterations | 1 | 4 | 75% reduction |
| Lines of Security Code | 847 | 612 | 38% more thorough |

## 5.4 Compliance Verification
"The compliance traceability matrix was generated by systematically analyzing the codebase against constitutional principles. For each principle (SEC-001 through SEC-015), we identified all code locations implementing that principle and recorded the file path, line numbers, and implementation technique."

"Table 4 presents the compliance verification summary."

Table 4: Compliance Verification Summary

| Metric | Value |
|---|---|
| Constitutional principles defined | 15 |
| Principles fully implemented | 15 (100%) |
| Specific code locations mapped | 47 |
| CWE vulnerabilities in scope | 10 |
| CWE vulnerabilities addressed | 10 (100%) |
| Compliance gaps identified | 0 |

## 5.5 Security Coverage Distribution
"Figure 2 illustrates the distribution of security implementation effort across vulnerability categories. The distribution reflects the relative complexity and prevalence of each vulnerability type in the banking domain, with authentication requiring the largest effort (25%) due to the complexity of OAuth2/JWT implementation, password hashing, and token lifecycle management."

Figure 2 categories (Figure 2: CWE Vulnerability Coverage by Implementation Effort):

- Authentication (CWE-287, 522)
- Authorization (CWE-862, 863)
- Input Validation (CWE-20)
- SQL Injection (CWE-89)
- Data Protection (CWE-200, 532)
- Session Management (CWE-613)

**Covers:** Section 5 Case Study, §§5.1–5.5 (banking microservices: development process, four violations, quantitative results, compliance verification, coverage distribution)
