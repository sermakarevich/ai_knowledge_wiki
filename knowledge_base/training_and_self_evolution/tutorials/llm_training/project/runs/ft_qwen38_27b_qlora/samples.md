# Before / after — `Qwen/Qwen3.8-27B` vs `ft_qwen38_27b_qlora` (LoRA adapter)

Greedy decoding, `max_new_tokens=220`, `enable_thinking=False`.

## cyber_1

**Prompt:** What is the difference between symmetric and asymmetric encryption, and when would you use each?

**Base:**

```
To understand the difference between symmetric and asymmetric encryption, it is helpful to visualize them as two different ways of securing a message.

Here is a detailed breakdown of the differences, mechanisms, and use cases for each.

### 1. Symmetric Encryption (Secret Key Cryptography)

**Definition:**
Symmetric encryption uses a **single shared key** for both encrypting and decrypting data. Both the sender and the receiver must possess the exact same key.

**Analogy:**
Imagine you have a box with a lock. You put the secret message inside, lock it, and send it to your friend. You also send the key to your friend. If anyone else intercepts the box, they cannot open it without the key.

**Key Characteristics:**
*   **Speed:** It is very fast and computationally efficient.
*   **Key Management:** The challenge is "Key Exchange." How do you get the key to the recipient securely without it being intercepted?
*   **Common Algorithms:** AES (Advanced Encryption Standard), DES (Data Encryption Standard),
```

**Fine-tuned:**

```
## Symmetric vs. Asymmetric Encryption

### Symmetric Encryption
- **Same key** is used for both encryption and decryption.
- Examples: AES, DES, ChaCha20.
- **Fast** and computationally efficient.
- **Challenge:** Securely sharing the key between parties (the "key distribution problem").

### Asymmetric Encryption
- Uses a **key pair**: a public key (for encryption) and a private key (for decryption).
- Examples: RSA, ECC (Elliptic Curve Cryptography).
- **Slower** and more computationally expensive.
- **Advantage:** No need to pre-share a secret key; the public key can be freely distributed.

### When to Use Each

| Scenario | Best Choice | Why |
|---|---|---|
| Encrypting large amounts of data (files, disk, network traffic) | **Symmetric** | Speed and efficiency |
| Securely exchanging a symmetric key (e.g., in TLS/SSL) | **Asymmetric** | Sol
```

## cyber_2

**Prompt:** Explain what a SQL injection attack is and name two concrete defences.

**Base:**

```
### What is a SQL Injection Attack?

A **SQL injection (SQLi)** attack is a type of code injection technique that attacks an application’s database by inserting or "injecting" malicious SQL statements into an entry field for execution.

In a normal scenario, an application sends a predefined SQL query to the database, with user input safely appended as data. However, in a SQL injection attack, the attacker manipulates the user input to alter the logic of the SQL query. This allows the attacker to:
- Bypass authentication (e.g., logging in as an admin).
- Extract sensitive data (e.g., user passwords, credit card numbers).
- Modify or delete data.
- In severe cases, execute operating system commands if the database has such privileges.

**Example:**
A login form might normally execute:
```sql
SELECT * FROM users WHERE username = 'input' AND password = 'input'
```
An attacker might enter `' OR '1'='1` as the username and any string as the password. The resulting query becomes:
```

**Fine-tuned:**

```
A SQL injection attack is a type of security vulnerability where an attacker inserts or "injects" malicious SQL code into input fields (such as login forms or search boxes) that are then executed by the database. This allows the attacker to manipulate the database, potentially reading, modifying, or deleting data, or even gaining control of the server.

Two concrete defences against SQL injection are:

1. **Parameterized Queries (Prepared Statements):** Using parameterized queries ensures that user input is treated strictly as data, not as executable SQL code. The database engine separates the SQL logic from the user-supplied values, making injection impossible.
2. **Input Validation and Sanitization:** Rigorously validating and sanitizing all user input against expected formats (e.g., ensuring a field meant for a number only contains digits) helps prevent malicious SQL code from being processed.
```

## cyber_3

**Prompt:** What does the principle of least privilege mean in access control?

**Base:**

```
The **Principle of Least Privilege (PoLP)** is a fundamental concept in computer security and access control. It states that:

> **Every user, process, or system component should be granted only the minimum levels of access (permissions) necessary to perform their intended functions, and no more.**

### Key Aspects of the Principle

1. **Minimal Access Rights**:
   - Users should only have access to the data, resources, or actions they need to do their job.
   - Example: A marketing employee should not have access to the company’s payroll database or source code repositories.

2. **Time-Limited Access**:
   - Access should be granted only for the duration required.
   - Example: A contractor may need temporary access to a specific project folder for two weeks, after which access is revoked.

3. **Role-Based Access Control (RBAC)**:
   - Permissions are assigned based on job roles rather than individual users.
   - Example: All "Accountants" have access to financial reports, but not to HR records
```

**Fine-tuned:**

```
The principle of least privilege (PoLP) is a fundamental concept in access control and cybersecurity. It dictates that a user, process, or system should be granted **only the minimum levels of access—such as permissions, rights, and resources—necessary to perform their specific job functions or tasks, and only for the time period required.**

### Key Aspects of the Principle:

1. **Minimal Access**: Users should not have access to data, systems, or functions beyond what is strictly needed for their role.
2. **Time-Bound Access**: Access should be limited to the duration necessary to complete a task. Once the task is done, access should be revoked.
3. **Role-Based**: Access rights are typically assigned based on job roles rather than individual identities, ensuring consistency and easier management.
4. **Reduced Attack Surface**: By limiting privileges, the potential impact of compromised credentials or insider threats is minimized.
5. **Prevention of Accidental or Malicious Misuse**: Even if a user’s account is compromised, the attacker gains only limited access,
```

## general_poem

**Prompt:** Write a four-line poem about a lighthouse in winter.

**Base:**

```
The beam cuts through the frozen air,
A golden eye in the storm’s gray stare.
Waves crash against the salted stone,
While winter claims the coast alone.
```

**Fine-tuned:**

```
The lighthouse stands against the storm,
Its beam cuts through the frozen dark,
A steady pulse, a guiding form,
While waves crash hard upon the rock.
```

## general_code

**Prompt:** Write a Python function that returns the n-th Fibonacci number iteratively.

**Base:**

```
```python
def fibonacci(n: int) -> int:
    """
    Return the n-th Fibonacci number iteratively.
    
    The Fibonacci sequence is defined as:
    F(0) = 0
    F(1) = 1
    F(n) = F(n-1) + F(n-2) for n >= 2
    
    Args:
        n: A non-negative integer representing the index in the Fibonacci sequence.
        
    Returns:
        The n-th Fibonacci number.
        
    Raises:
        ValueError: If n is negative.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    prev, curr = 0, 1
    for _ in range(2, n + 1):
        prev, curr = curr, prev + curr
    
    return curr
```
```

**Fine-tuned:**

```
```python
def fibonacci(n: int) -> int:
    """
    Return the n-th Fibonacci number (0-indexed) iteratively.
    
    Args:
        n: A non-negative integer representing the index in the Fibonacci sequence.
        
    Returns:
        The n-th Fibonacci number.
        
    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(1)
        1
        >>> fibonacci(10)
        55
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
```
```

## general_history

**Prompt:** Why did the Western Roman Empire fall? Answer in three sentences.

**Base:**

```
The Western Roman Empire suffered from prolonged political instability, economic decline, and the erosion of its military power, which left it vulnerable to external threats. This internal weakness was compounded by the relentless pressure of Germanic migrations and invasions, particularly by groups like the Visigoths and Vandals, who exploited the empire's fragmented defenses. The final blow came in 476 AD when the last Western emperor, Romulus Augustulus, was deposed by the Germanic chieftain Odoacer, marking the end of Roman rule in the West.
```

**Fine-tuned:**

```
The Western Roman Empire fell due to a combination of internal weaknesses, including political instability, economic decline, and overextension of its military. External pressures from invading Germanic tribes and the Huns further strained its defenses and resources. The final blow came in 476 CE when the last Western Roman emperor, Romulus Augustulus, was deposed by the Germanic chieftain Odoacer.
```

