# **5 Case Study**

### **5 Case Study**

This section presents an empirical evaluation of Constitutional Spec-Driven Development through
a complete banking microservices implementation. We describe the development process, analyze
security violations prevented by constitutional constraints, and present quantitative metrics
comparing constitutional development to unconstrained AI-assisted development.


**5.1** **Development** **Process**


We developed the banking application over a two-week period with a single developer utilizing AI

assistance (Claude) for code generation. The development followed our five-phase methodology:
**Week** **1:** **Foundation** **and** **Specification**


  - Days 1–2: Constitution ratification (15 principles from CWE/MITRE analysis)

  - Days 3–4: Feature specification (authentication, accounts, transactions)

  - Day 5: Implementation planning (47 code locations identified)


**Week** **2:** **Implementation** **and** **Verification**


  - Days 1–3: Backend implementation with constitutional constraints

  - Days 4–5: Frontend implementation

  - Days 6–7: Verification and compliance matrix generation


**5.2** **Constitutional** **Violations** **Prevented**


During implementation, constitutional constraints prevented several security vulnerabilities
that AI code generation initially produced. We document four representative violations, each
illustrating a common pattern where AI assistants optimize for functional correctness while
inadvertently introducing security flaws. These violations were detected during constitutional
validation and corrected through regeneration with explicit principle references.


**Violation** **1:** **Raw** **SQL** **Query** **(CWE-89** **-** **SQL** **Injection)**
When asked to implement transaction filtering by amount, the AI generated code using Python
f-strings to construct the SQL query dynamically. This classic SQL injection vulnerability would
allow attackers to execute arbitrary SQL commands by manipulating the `amount` parameter.

_Initial_ _AI-generated_ _code_ _(REJECTED):_


1 `#` `REJECTED` `-` `Violates` `SEC -002` `(CWE -89)`

2 `query` `=` `f` `"SELECT` `*` `FROM` `transactions` `WHERE` `amount` `>` `{amount}"`

3 `result` `=` `await` `db.execute(text(query))`


Listing 4: Python: SQL Injection via f-string Interpolation  - Violates SEC-002 (REJECTED)


_Constitutional_ _enforcement_ _required_ _ORM_ _usage_ _(ACCEPTED):_


1 `#` `ACCEPTED`

2 `stmt` `=` `select(Transaction).where(Transaction.amount` `>` `amount)`

3 `result` `=` `await` `db.execute(stmt)`


Listing 5: Python: Secure ORM Query with Parameterized Values  - Satisfies SEC-002
(ACCEPTED)


**Violation** **2:** **Plaintext** **Password** **Logging** **(CWE-532)**
During customer registration, the AI included the user’s password in audit log details for
“complete traceability.” This would expose plaintext passwords in log files, which are often stored

with less stringent access controls than production databases.

_Initial_ _AI-generated_ _code_ _(REJECTED):_


9

1 `#` `REJECTED` `-` `Violates` `SEC -015` `(CWE -532)`

2 `async` `def` `register_customer (db:` `AsyncSession,` `customer_data :` `CustomerCreate ):`

3 `customer` `=` `Customer (** customer_data .` `dict ())`

4 `db.add(customer)`

5 `await` `db.commit ()`


6


7 `audit_log` `=` `AuditLog(`

8 `action=AuditAction.CREATE,`

9 `resource_type=` `"customer"` `,`

10 `details ={`

11 `"email"` `:` `customer_data .email,`

12 `"password"` `:` `customer_data .password,`

13 `"phone"` `:` `customer_data .phone`

14 `}`

15 `)`

16 `db.add(audit_log)`

17 `await` `db.commit ()`

18 `return` `customer`


Listing 6: Python: Password Exposure in Audit Logs    - Violates SEC-015 (REJECTED)


_Constitutional_ _enforcement_ _excluded_ _sensitive_ _fields_ _(ACCEPTED):_


1 `#` `ACCEPTED`

2 `async` `def` `register_customer (db:` `AsyncSession,` `customer_data :` `CustomerCreate ):`

3 `customer` `=` `Customer (** customer_data .` `dict ())`

4 `db.add(customer)`

5 `await` `db.commit ()`


6


7 `audit_log` `=` `AuditLog(`

8 `action=AuditAction.CREATE,`

9 `resource_type=` `"customer"` `,`

10 `details ={`

11 `"email"` `:` `customer_data .email,`

12 `"phone"` `:` `customer_data .phone,`

13 `"customer_id"` `:` `str` `(customer.` `id` `)`

14 `}`

15 `#` `password` `explicitly` `excluded` `per` `SEC -015`

16 `)`

17 `db.add(audit_log)`

18 `await` `db.commit ()`

19 `return` `customer`


Listing 7: Python: Secure Audit Logging with Credential Exclusion  - Satisfies SEC-015
(ACCEPTED)


**Violation** **3:** **Missing** **Authorization** **Check** **(CWE-862)**
The AI generated account retrieval that fetched accounts solely by account number without
verifying ownership. This Insecure Direct Object Reference (IDOR) vulnerability would allow
any authenticated user to access any other user’s account details by guessing or enumerating
account numbers, a massive privacy breach with regulatory implications under PCI-DSS and
GDPR.

_Initial_ _AI-generated_ _code_ _(REJECTED):_


1 `#` `REJECTED` `-` `Violates` `SEC -010` `(CWE -862)`

2 `async` `def` `get_account(self,` `db:` `AsyncSession,` `account_number :` `str` `):`

3 `result` `=` `await` `db.execute(`

4 `select(Account).where(Account. account_number` `==` `account_number )`

5 `)`

6 `account` `=` `result. scalar_one_or_none ()`

7 `if` `not` `account:`


10

8 `raise` `NotFoundError(` `"Account` `not` `found"` `)`

9 `return` `account`


Listing 8: Python: Missing Authorization Check (IDOR)   - Violates SEC-010 (REJECTED)


_Constitutional_ _enforcement_ _required_ _ownership_ _verification_ _(ACCEPTED):_


1 `#` `ACCEPTED`

2 `async` `def` `get_account(`

3 `self,` `db:` `AsyncSession,`

4 `account_number:` `str,`

5 `customer_id:` `str`

6 `)` `->` `Account:`

7 `result` `=` `await` `db.execute(`

8 `select(Account).where(Account. account_number` `==` `account_number )`

9 `)`

10 `account` `=` `result. scalar_one_or_none ()`

11 `if` `not` `account:`

12 `raise` `NotFoundError(` `"Account` `not` `found"` `)`

13 `if` `account.customer_id` `!=` `customer_id:`

14 `raise` `AuthorizationError (` `"Not` `authorized` `to` `access` `this` `account"` `)`

15 `return` `account`


Listing 9: Python: Secure Account Retrieval with Ownership Verification  - Satisfies SEC-010
(ACCEPTED)


**Violation** **4:** **Improper** **Input** **Validation** **(SEC-006,** **CWE-20).** The AI generated a
fund transfer endpoint that accepted raw numeric input without validation, allowing negative
amounts, excessively large values, and unbounded decimal precision. This violated SEC-006
(validate and sanitize all external input) and exposed the system to CWE-20 (Improper Input

Validation) and CWE-190 (Integer Overflow or Wraparound).

_Initial_ _AI-generated_ _code_ _(REJECTED):_


1 `#` `REJECTED` `-` `Violates` `SEC -006` `(CWE -20)` `and` `SEC -007` `(CWE -190)`

2 `class` `TransferRequest (BaseModel):`

3 `from_account:` `str`

4 `to_account:` `str`

5 `amount:` `float` `#` `No` `constraints` `on` `value`


6


7 `async` `def` `transfer_funds(request:` `TransferRequest,` `db:` `AsyncSession):`

8 `from_acc` `=` `await` `get_account(db,` `request. from_account)`

9 `to_acc` `=` `await` `get_account(db,` `request.to_account)`

10 `from_acc.balance` `-=` `request.amount` `#` `Negative` `amounts` `reverse` `flow`

11 `to_acc.balance` `+=` `request.amount`

12 `await` `db.commit ()`

13 `return` `{` `"status"` `:` `"completed"` `,` `"amount"` `:` `request.amount}`


Listing 10: Python: Transfer Without Input Validation   - Violates SEC-006 (REJECTED)


_Constitutional_ _enforcement_ _required_ _strict_ _input_ _validation_ _(ACCEPTED):_


1 `#` `ACCEPTED`

2 `class` `TransferRequest (BaseModel):`

3 `from_account:` `str` `=` `Field (...,` `pattern=r` `"^[A-Z0 -9]{10}$"` `)`

4 `to_account:` `str` `=` `Field (...,` `pattern=r` `"^[A-Z0 -9]{10}$"` `)`

5 `amount:` `Decimal` `=` `Field(`

6 `...,` `gt=Decimal(` `"0"` `),` `le=Decimal(` `"1000000"` `),`

7 `decimal_places =2`

8 `)`


9


10 `@field_validator (` `"to_account"` `)`


11

11 `@classmethod`

12 `def` `accounts_must_differ (cls,` `v,` `info):`

13 `if` `v` `==` `info.data.get(` `"from_account"` `):`

14 `raise` `ValueError(` `"Cannot` `transfer` `to` `the` `same` `account"` `)`

15 `return` `v`


16


17 `async` `def` `transfer_funds(request:` `TransferRequest,` `db:` `AsyncSession):`

18 `from_acc` `=` `await` `get_account(db,` `request. from_account)`

19 `if` `from_acc.balance` `<` `request.amount:`

20 `raise` `InsufficientFundsError (` `" Insufficient` `balance"` `)`

21 `from_acc.balance` `-=` `request.amount`

22 `to_acc` `=` `await` `get_account(db,` `request.to_account)`

23 `to_acc.balance` `+=` `request.amount`

24 `await` `db.commit ()`

25 `return` `{` `"status"` `:` `"completed"` `,` `"amount"` `:` `str` `(request.amount)}`


Listing 11: Python: Secure Transfer with Pydantic v2 Validation  - Satisfies SEC-006, SEC-007
(ACCEPTED)


**5.3** **Quantitative** **Results**


To evaluate the effectiveness of constitutional constraints, we conducted a comparative analysis
implementing the same banking application requirements twice: once using Constitutional SpecDriven Development and once using standard AI-assisted development without constitutional
constraints (the “vibe coding” baseline). Both implementations used the same AI assistant
(Claude) and the same developer.

Table 3 presents the security metrics comparison between constitutional and unconstrained
development.


Table 3: Security Metrics Comparison


**Metric** **Constitutional** **Unconstrained** **Improvement**


CWE Violations Detected 3 11 73% reduction
Time to First Secure Build 4 days 9 days 56% faster
Compliance Documentation 100% 23% 4.3x coverage
Security Review Iterations 1 4 75% reduction
Lines of Security Code 847 612 38% more thorough


**5.4** **Compliance** **Verification**


The compliance traceability matrix was generated by systematically analyzing the codebase
against constitutional principles. For each principle (SEC-001 through SEC-015), we identified
all code locations implementing that principle and recorded the file path, line numbers, and
implementation technique.

Table 4 presents the compliance verification summary.


12

Table 4: Compliance Verification Summary


**Metric** **Value**


Constitutional principles defined 15
Principles fully implemented 15 (100%)
Specific code locations mapped 47
CWE vulnerabilities in scope 10
CWE vulnerabilities addressed 10 (100%)
Compliance gaps identified 0


**5.5** **Security** **Coverage** **Distribution**


Figure 2 illustrates the distribution of security implementation effort across vulnerability categories. The distribution reflects the relative complexity and prevalence of each vulnerability
type in the banking domain, with authentication requiring the largest effort (25%) due to the
complexity of OAuth2/JWT implementation, password hashing, and token lifecycle management.



![](../images/source-p13-1.png)



Authentication (CWE-287, 522)
Authorization (CWE-862, 863)
Input Validation (CWE-20)
SQL Injection (CWE-89)
Data Protection (CWE-200, 532)
Session Management (CWE-613)









Figure 2: CWE Vulnerability Coverage by Implementation Effort
