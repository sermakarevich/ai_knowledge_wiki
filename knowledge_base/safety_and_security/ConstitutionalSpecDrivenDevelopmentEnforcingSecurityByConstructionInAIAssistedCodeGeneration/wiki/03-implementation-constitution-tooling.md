> [[../index|Wiki]] | [[../summary|Summary]] | [[../beginner|Beginner]] | [[../intermediate|Intermediate]] | [[../expert|Expert]]
# 4 Implementation
**In one sentence:** The reference implementation demonstrates the methodology through a banking microservices application governed by a version 1.0.0 constitution of 15 security principles across four categories, enforced via a compliance traceability matrix, concrete authentication/authorization/validation code patterns, and a security-selected technology stack.
## Key points
- Banking was selected as the example domain because its well-established regulatory requirements (PCI-DSS, GDPR) and high security stakes make constitutional constraints directly demonstrable, while the methodology is stated as domain-agnostic for healthcare, e-commerce, government, or any regulated industry.
- The example banking constitution (version 1.0.0) defines 15 security principles across four categories: Security-First (SEC-001 to SEC-005), Input Validation (SEC-006 to SEC-007), Authentication & Authorization (SEC-008 to SEC-011), and Secure Data Handling (SEC-012 to SEC-015).
- The Compliance Traceability Matrix provides a bidirectional mapping between principles and code implementations serving four stated purposes: Audit Support, Change Impact Analysis, Gap Detection, and Regression Prevention.
- Authentication flow (SEC-008, SEC-009, SEC-011) uses JWT tokens with typed claims, configurable expiration, and cryptographic signing, where `create_access_token` sets a `type` claim to `access`, defaults expiration to 15 minutes, and loads the secret key from environment configuration.
- Authorization enforcement (SEC-010) uses resource-based access control with ownership verification in `get_account`, requiring the authenticated customer's ID and returning the same "not authorized" response whether the account does not exist or belongs to another user to prevent information disclosure.
- Input validation (SEC-006, SEC-007) uses Pydantic v2 declarative schemas, where `CustomerCreate` enforces RFC 5322 email via `EmailStr`, password length 8–128, E.164 phone regex, and a custom age validator requiring 18 or older, with errors transformed into standardized 422 responses by FastAPI.
- Technology selection under CSDD requires native security mechanisms, exemplified by SQLAlchemy parameterized queries preventing SQL injection by design (SEC-002) and Pydantic declarative schemas enabling validation without manual parsing (SEC-006).
---
## Reference implementation domain
This section describes the reference implementation through a banking microservices application. Banking was selected because its regulatory requirements (PCI-DSS, GDPR) and high security stakes make constitutional constraints directly demonstrable. The methodology is domain-agnostic; practitioners in healthcare, e-commerce, government, or any regulated industry can author constitutions tailored to their specific compliance and security needs.

## 4.1 Constitution Document
To illustrate the methodology concretely, the example banking constitution (version 1.0.0) defines 15 security principles across four categories:

**I. Security-First Principles**
- **SEC-001 (CWE-79, Cross-Site Scripting (XSS)):** All user-supplied data MUST be contextually encoded before rendering
- **SEC-002 (CWE-89, SQL Injection):** Database queries MUST use parameterized statements or Object-Relational Mapping (ORM) methods exclusively
- **SEC-003 (CWE-352, Cross-Site Request Forgery (CSRF)):** State-changing operations MUST include anti-CSRF protection
- **SEC-004 (CWE-306, Missing Authentication):** All Application Programming Interface (API) endpoints except health checks MUST require valid authentication tokens
- **SEC-005 (CWE-798, Hardcoded Credentials):** Secrets MUST be loaded from environment variables

**II. Input Validation Principles**
- **SEC-006 (CWE-20, Improper Validation):** All API inputs MUST be validated against strict schemas
- **SEC-007 (CWE-190, Integer Overflow):** Financial amounts MUST use Decimal types with explicit precision

**III. Authentication & Authorization Principles**
- **SEC-008 (CWE-287, Improper Authentication):** Authentication MUST use OAuth2 with JSON Web Token (JWT) bearer tokens
- **SEC-009 (CWE-522, Weak Credentials):** Passwords MUST be hashed using bcrypt with cost factor ≥ 12
- **SEC-010 (CWE-862/863, Authorization Failures):** Every resource access MUST verify user permissions
- **SEC-011 (CWE-613, Session Expiration):** Access tokens MUST expire within 15 minutes

**IV. Secure Data Handling Principles**
- **SEC-012 (CWE-312, Cleartext Storage):** Sensitive data at rest MUST be encrypted
- **SEC-013 (CWE-319, Cleartext Transmission):** All communication MUST use Transport Layer Security (TLS) 1.2+
- **SEC-014 (CWE-200, Information Exposure):** Error responses MUST NOT expose implementation details
- **SEC-015 (CWE-532, Log Injection):** Log entries MUST NOT contain passwords or tokens

## 4.2 Compliance Traceability Matrix
The Compliance Traceability Matrix provides a bidirectional mapping between constitutional security principles and their concrete implementations in the codebase. Its four stated purposes are: (1) *Audit Support*, where auditors can verify that each security requirement has a corresponding implementation; (2) *Change Impact Analysis*, where developers can assess which constitutional principles are affected when modifying specific files; (3) *Gap Detection*, where missing mappings reveal unimplemented security requirements; and (4) *Regression Prevention*, where the matrix enables targeted security testing when code changes occur.

Table 1 presents the compliance traceability matrix for critical constitutional principles, mapping each principle to its CWE identifier, source file, line numbers, and technique:

| Principle | CWE | File | Lines | Technique |
|---|---|---|---|---|
| Password Hashing | 522 | core/security.py | 14-24 | Bcrypt, cost=12 |
| JWT Authentication | 287 | core/security.py | 27-81 | python-jose, HS256 |
| OAuth2 Bearer | 287 | api/deps.py | 17, 35-77 | FastAPI OAuth2 |
| Authorization Check | 862 | services/account_service.py | 102-108 | Ownership verification |
| SQL Injection Prevention | 89 | services/*.py | All queries | SQLAlchemy ORM |
| Input Validation | 20 | schemas/*.py | All schemas | Pydantic v2 |
| CORS Configuration | 352 | main.py | 47-55 | Origin whitelist |
| Error Sanitization | 200 | main.py | 78-94 | Generic messages |
| Log Filtering | 532 | core/logging.py | 50-55 | Field redaction |
| Token Expiration | 613 | config.py | 30-31 | 15min/7day tokens |

*Note: The file paths and line numbers reference the reference implementation available at `https://github.com/srinivasraom/banking-ms-by-constitution`.*

## 4.3 Key Implementation Details
**Authentication Flow (SEC-008, SEC-009, SEC-011).** JWT tokens (Jones et al. [2015]) are generated with typed claims, configurable expiration, and cryptographic signing:

```
1 `def` `create_access_token (data:` `dict` `)` `->` `str` `:`
2 `to_encode` `=` `data.copy ()`
3 `expire` `=` `datetime.utcnow ()` `+` `timedelta(`
4 `minutes=settings. access_token_expire_minutes`
5 `)`
6 `to_encode.update ({`
7 `"exp"` `:` `expire,`
8 `"type"` `:` `"access"`
9 `})`
10 `return` `jwt.encode(`
11 `to_encode,`
12 `settings.secret_key,`
13 `algorithm=settings.algorithm`
14 `)`
```

Listing 1: Python: JWT Token Generation (SEC-008, SEC-005, SEC-011)

The `create_access_token` function demonstrates constitutional compliance: the `type` claim distinguishes token purposes (SEC-008), expiration defaults to 15 minutes (SEC-011), and the secret key is loaded from environment configuration rather than hardcoded (SEC-005).

**Authorization Enforcement (SEC-010).** Resource-based access control prevents Insecure Direct Object Reference (IDOR) vulnerabilities:

```
1 `async` `def` `get_account(`
2 `self,` `db:` `AsyncSession,`
3 `account_number:` `str,`
4 `customer_id:` `str`
5 `)` `->` `Account:`
6 `account` `=` `await` `self. _get_account_by_number (db,` `account_number )`
7 `if` `account.customer_id` `!=` `customer_id:`
8 `raise` `AuthorizationError (` `"Not` `authorized` `to` `access` `this` `account"` `)`
9 `return` `account`
```

Listing 2: Python: Authorization Check with Ownership Verification (SEC-010)

This pattern requires the authenticated customer's ID as a mandatory parameter and explicitly verifies ownership before returning data. The authorization check occurs after data retrieval to ensure consistent error handling; the same "not authorized" response is returned whether the account does not exist or belongs to another user, preventing information disclosure.

**Input Validation (SEC-006, SEC-007).** Pydantic v2 schemas provide declarative validation:

```
1 `class` `CustomerCreate(BaseModel):`
2 `email:` `EmailStr`
3 `password:` `str` `=` `Field(min_length =8,` `max_length =128)`
4 `phone:` `str` `=` `Field(pattern=r` `'^\+[1 -9]\d{1,14}$')`
5 `date_of_birth:` `date`
6
7 `@field_validator (` `'date_of_birth ')`
8 `def` `validate_age(cls,` `v):`
9 `age` `=` `(date.today ()` `-` `v).days` `//` `365`
10 `if` `age` `<` `18:`
11 `raise` `ValueError(` `'Must` `be` `18` `or` `older ')`
12 `return` `v`
```

Listing 3: Python: Pydantic v2 Input Validation Schema (SEC-006, SEC-007)

The schema demonstrates defense-in-depth: `EmailStr` validates RFC 5322 email format, `Field(min_length=8)` enforces password complexity, the phone regex enforces E.164 international format, and the custom validator implements domain-specific business rules (banking age requirements). Pydantic's validation errors are automatically transformed into standardized 422 responses by FastAPI.

## 4.4 Technology Stack
Constitutional Spec-Driven Development (CSDD) influences technology selection by requiring that each component in the stack provides built-in mechanisms to enforce security principles. Rather than selecting technologies based solely on developer productivity or performance, CSDD mandates that security guarantees be native to the chosen tools. This approach shifts security from an afterthought to a selection criterion, ensuring that the technology stack itself becomes a first line of defense.

Each technology was selected because it provides inherent support for specific constitutional principles; for example, SQLAlchemy's parameterized queries prevent SQL injection by design (SEC-002), while Pydantic's declarative schemas enable input validation without manual parsing (SEC-006). This constitutional alignment means that using these technologies correctly automatically satisfies the corresponding security requirements.

Table 2: Technology Stack with Constitutional Rationale

| Layer | Technology | Version | Rationale |
|---|---|---|---|
| Backend | FastAPI | 0.100+ | OAuth2 support, Pydantic integration |
| ORM | SQLAlchemy | 2.0 | Parameterized queries (SEC-002) |
| Validation | Pydantic | v2 | Declarative schemas (SEC-006) |
| Auth | python-jose | 3.3+ | RFC 7519 JWT (SEC-008) |
| Hashing | passlib+bcrypt | 1.7+ | Adaptive hashing (SEC-009) |
| Frontend | React | 18 | JSX auto-escaping (SEC-001) |
| Types | TypeScript | 5.x | Compile-time safety |
| Database | PostgreSQL | 15 | ACID compliance, row-level locking |

**Covers:** Section 4 Implementation (4.1 Constitution Document through 4.4 Technology Stack)
