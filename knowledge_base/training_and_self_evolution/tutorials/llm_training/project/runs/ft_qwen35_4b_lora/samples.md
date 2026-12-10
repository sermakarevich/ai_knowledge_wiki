# Before / after — `Qwen/Qwen3.5-4B` vs `ft_qwen35_4b_lora` (LoRA adapter)

Greedy decoding, `max_new_tokens=220`, `enable_thinking=False`.

## cyber_1

**Prompt:** What is the difference between symmetric and asymmetric encryption, and when would you use each?

**Base:**

```
The fundamental difference between **symmetric** and **asymmetric** encryption lies in the number of keys used and how they are managed.

### 1. Symmetric Encryption
In symmetric encryption, the **same key** is used for both encrypting and decrypting data.

*   **How it works**: You generate a single secret key. To send a message, you encrypt it with this key. The recipient must possess the exact same key to decrypt it.
*   **Speed**: It is computationally fast and efficient, making it ideal for encrypting large volumes of data.
*   **Key Management Challenge**: The biggest hurdle is **key distribution**. If Alice wants to send a secret message to Bob, she must securely share the key with him beforehand. If the key is intercepted during transmission, the entire security system fails.
*   **Common Algorithms**: AES (Advanced Encryption Standard), DES, 3DES, ChaCha20.

### 2. Asymmetric Encryption
In asymmetric encryption, a **pair of mathematically linked keys** is used
```

**Fine-tuned:**

```
**Symmetric encryption** and **asymmetric encryption** are the two primary methods used to secure data, but they differ fundamentally in how keys are managed, their speed, and their use cases.

### 1. Key Differences

| Feature | Symmetric Encryption | Asymmetric Encryption |
| :--- | :--- | :--- |
| **Keys Used** | Uses **one** shared secret key for both encryption and decryption. | Uses a **pair** of keys: a public key for encryption and a private key for decryption. |
| **Key Management** | Difficult to securely share the key between parties without prior communication. | Solves the key distribution problem; the public key can be shared openly. |
| **Speed** | **Very fast**. Ideal for encrypting large amounts of data. | **Slow**. Computationally intensive; not suitable for large data volumes. |
| **Security** | If the key is compromised, all data encrypted with it is compromised. | If the private key is compromised, all data encrypted with the public key is
```

## cyber_2

**Prompt:** Explain what a SQL injection attack is and name two concrete defences.

**Base:**

```
### What is a SQL Injection Attack?

A **SQL injection (SQLi)** is a code injection technique that exploits security vulnerabilities in an application's database layer. It occurs when an application constructs SQL queries by directly interpolating user input without proper validation or sanitization.

In a secure application, user input is treated as data, not as executable code. However, in a vulnerable application, an attacker can manipulate the input to alter the behavior of the SQL query. This allows the attacker to:
*   **Bypass authentication** (e.g., logging in without a password).
*   **Access unauthorized data** (e.g., viewing other users' records or sensitive tables).
*   **Modify or delete data** in the database.
*   **Execute administrative commands** on the database server.

**Example Scenario:**
Imagine a login form where the username is entered directly into a query like this:
`SELECT * FROM users WHERE username = '[user_input]' AND password = '[password]'`

If an attacker enters `' OR '1'='1`
```

**Fine-tuned:**

```
A **SQL injection (SQLi)** attack is a code injection technique that exploits security vulnerabilities in an application's database layer. It occurs when an attacker inserts malicious SQL statements into input fields or parameters that are then executed by the database server. This allows the attacker to bypass authentication, access unauthorized data, modify data, or even destroy the database.

**Two concrete defences against SQL injection are:**

1.  **Prepared Statements (Parameterized Queries):** This is the most effective defence. Instead of concatenating user input directly into SQL strings, the application uses prepared statements where the SQL structure is defined separately from the data. The database treats user input strictly as data, not executable code, making it impossible for the input to alter the query's logic.
2.  **Input Validation and Sanitization:** Implementing strict rules to validate that user input matches expected formats (e.g., ensuring an email address contains only valid characters) and sanitizing input by removing or escaping potentially dangerous characters (like single quotes or SQL keywords) before the data reaches the database.
```

## cyber_3

**Prompt:** What does the principle of least privilege mean in access control?

**Base:**

```
The **Principle of Least Privilege (PoLP)** is a fundamental security concept in access control that dictates that users, processes, or systems should be granted only the **minimum level of access necessary** to perform their specific job functions.

In essence, it is the idea of "giving just enough permission to do the job, and nothing more."

### Key Components of the Principle

1.  **Minimal Access**: An entity (user, service account, or application) should not have administrative rights or access to data they do not need. For example, a junior accountant should be able to view their own invoices and submit expense reports, but should not have access to the company's payroll system or the CEO's personal files.
2.  **Dynamic Adjustment**: Access rights should be reviewed regularly. If a user's role changes or their job ends, their privileges must be immediately revoked or adjusted to match their current needs.
3.  **Defense in Depth**: By limiting the blast radius of potential breaches, PoLP ensures that if an attacker compromises one low-privilege
```

**Fine-tuned:**

```
The **principle of least privilege (PoLP)** is a fundamental security concept in access control that states users, processes, or systems should be granted only the **minimum level of access necessary** to perform their specific tasks or functions.

Here are the key aspects of this principle:

*   **Minimal Access**: Entities should not have more permissions than required. For example, a user who only needs to read a file should not be granted write or delete permissions.
*   **Task-Specific Permissions**: Access rights are tailored to the specific role or task. A developer should not have administrative privileges unless they are actively performing maintenance.
*   **Dynamic Adjustment**: Privileges should be reviewed and adjusted regularly. If a user's role changes, their access rights should be updated accordingly.
*   **Defense in Depth**: By limiting access, the potential damage from compromised accounts, insider threats, or accidental misuse is significantly reduced.

**Example:**
In a corporate environment, an employee who works in the marketing department should not have access to the company's financial databases or server administration tools
```

## general_poem

**Prompt:** Write a four-line poem about a lighthouse in winter.

**Base:**

```
The wind howls sharp against the stone,
As snow begins to fall alone.
A beam of light cuts through the gray,
To guide the ships through winter's day.
```

**Fine-tuned:**

```
The wind howls through the frozen sea,
A beacon burns against the gray.
No ship can find the shore today,
But light remains to guide the way.
```

## general_code

**Prompt:** Write a Python function that returns the n-th Fibonacci number iteratively.

**Base:**

```
```python
def fib_iterative(n: int) -> int:
    """
    Return the n-th Fibonacci number using an iterative approach.
    
    Fibonacci sequence:
    F(0) = 0
    F(1) = 1
    F(n) = F(n-1) + F(n-2) for n >= 2
    
    Parameters:
        n (int): Non-negative integer index.
    
    Returns:
        int: The n-th Fibonacci number.
    """
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0:
        return 0
    if n == 1:
        return 1

    a, b = 0, 1  # F(0), F(1)
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
```
```

**Fine-tuned:**

```
```python
def fibonacci(n):
    """
    Returns the n-th Fibonacci number iteratively.
    
    Parameters:
        n (int): The position in the Fibonacci sequence (0-indexed).
    
    Returns:
        int: The n-th Fibonacci number.
    """
    if n < 0:
        raise ValueError("Input must be a non-negative integer.")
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

## general_history

**Prompt:** Why did the Western Roman Empire fall? Answer in three sentences.

**Base:**

```
The fall of the Western Roman Empire was not caused by a single event but rather by a complex combination of internal decay, economic instability, and external pressures. Factors such as political corruption, heavy taxation, military overextension, and the rise of powerful barbarian kingdoms weakened the empire's ability to defend its borders and maintain control. Ultimately, the collapse was finalized in 476 CE when the last emperor was deposed by Germanic chieftains, marking the end of classical antiquity in the West.
```

**Fine-tuned:**

```
The Western Roman Empire fell due to a combination of internal political instability, economic decay, and military overextension, which weakened its ability to defend against external threats. Persistent invasions by Germanic tribes, such as the Visigoths and Vandals, exploited these vulnerabilities and eventually captured the capital, Rome, in 476 CE. Additionally, the empire's reliance on slave labor stifled innovation and productivity, while the division of the empire into Eastern and Western halves diluted its resources and administrative capacity.
```

