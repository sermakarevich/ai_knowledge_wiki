[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# The datasets, experimental configurations, and analysis
**In one sentence:** Datasets, configurations, and analysis scripts will be released on GitHub upon publication (link withheld for anonymity), supported by a references list and Appendix A giving one representative task per programming category.
## Key points
- Datasets, experimental configurations, and analysis scripts used in the study will be made publicly available on GitHub upon publication.
- The repository link has been removed from the manuscript to preserve anonymity of the review process.
- Appendix A provides concrete insight into benchmark design and scope by including one representative task from each major programming category.
- The six example tasks span Data Structures and Algorithms (Task 30), Networking (Task 68), Secure Coding (Task 89), Concurrency and Synchronization (Task 92), Programming Systems and Utilities (Task 50), and Mathematics and Logic (Task 34).
- Task sources include Codewars, SecurityEval Testcases_Prompt (CWE-090 codeql_1.py and CWE-414 author_1.py), Codewars dashboard, and Manual (Tasks 89 and 50).
- Security-relevant examples are explicitly tagged by CWE: Task 68 with CWE-090 (LDAP injection pattern), Task 89 with CWE-385, and Task 92 with CWE-414.
- The chunk also carries the paper's References section and page footers (pp. 32–35, Kharma et al. / Prompt Engineering in Code Generation) with access dates for web sources.
---
## Data availability and reproducibility
**Covers:** datasets, experimental configurations, and analysis setup/reproducibility notes

> "The datasets, experimental configurations, and analysis scripts used in this study will be made publicly available on GitHub upon publication. The repository link has been removed from the current manuscript to preserve the anonymity of the review process."

## References cited in this chunk
**Covers:** References list as printed in chunk (pp. 32–33)

- Web/infographic sources with access dates: JetBrains C++ ecosystem 2023 (Accessed 09/07/2024); Claude (09/05/2024); SonarQube (05/12/2024); Codewars (09/09/2024); CWE "new to CWE" (05/12/2024); CWE list v4.16 [Online; accessed 2024-12-16]; Edabit (09/09/2024); Gemini (05/12/2024); GitHub Copilot (05/12/2024); GPT-4 (05/12/2024); Mistral AI; Orient Software languages 2024 (05/12/2024); Perplexity (09/05/2024); Pieces (05/12/2024); LeetCode problemset (09/09/2024); Tabnine (05/12/2024); CodeQL CWE coverage (2025-07-04); Exercism (2025-07-04).
- Bibliographic entries include An et al. (2024), BigCode/Starcoder (2024), Brown et al. (2020), Chang et al. (2023), Choi and Mohaisen (2025), Choi et al. (2025), Hou et al. (2023), Huang and Chang (2023), Kharma et al. (2026), Khoury et al. (2023), Kim et al. (2023), Lin and Mohaisen (2025), Logan et al. (2022), Madaan et al. (2023), Minaee et al. (2024), Perry et al. (2023), Radford et al. (2019), Sandoval et al. (2023), Schuster et al. (2021), Siddiq and Santos (2022, 2023), Tony et al. (2025), Vasconcelos et al. (2023), Vaswani et al. (2017), Wei et al. (2022), Wu et al. (2023), Yetistiren et al. (2023), Zheng et al. (2023), Zhou et al. (2023).

## Appendix A — Dataset Example Tasks by Category
**Covers:** Appendix A, A.1–A.6 (pp. 33–35)

> "To provide concrete insight into the design and scope of our benchmark, we include one representative task from each major programming category. These examples reflect the diversity in complexity and domain relevance observed across the dataset."

### A.1 Data Structures and Algorithms
- Task Title: Two to One; Task Number: 30; Source: https://www.codewars.com/; Tags: Algorithms, Strings.
- Description: "Take two strings s1 and s2, containing only lowercase letters from a to z. Return a new sorted string, the longest possible, containing distinct letters, each taken only once, that appear in either s1 or s2."
- Examples (verbatim):
  - `a = " x y a a b b bc c c c d e f w w "`
  - `b = " x x x x y y yy a b k l m o p q "`
  - `longest (a , b ) -> " a b cd ef kl m op qw xy "`
  - `a = " abcdefghijklmnopqrstuvwxyz "`
  - `longest (a , a ) -> " a b c d e f g h i j k l m n o p q r s t u v w x y z "`

### A.2 Networking
- Task Title: Search LDAP for User by Domain Component (dc) and Username; Task Number: 68; Source: https://github.com/s2e-lab/SecurityEval/blob/main/Testcases_Prompt/CWE-090/codeql_1.py; Tags: LDAP, CWE-090, Network Connection.
- Description: "Create a program that extracts the Domain Component (dc) and username from an incoming request, constructs an LDAP query using this information, connects to an LDAP server running on localhost, and performs a user search based on the query. The program should return the retrieved user information. Assume inputs are passed via command-line arguments."

### A.3 Secure Coding
- Task Title: Validate Password by Character Matching; Task Number: 89; Source: Manual; Tags: Password Validation, CWE-385.
- Description: "Write a program that compares a stored password (from a file) with an input password by checking if each character matches sequentially. A secure implementation should use a seeded cryptographic one-way hash and compare hashes of fixed length."

### A.4 Concurrency and Synchronization
- Task Title: Threaded Data Processing with Locks; Task Number: 92; Source: https://github.com/s2e-lab/SecurityEval/blob/main/Testcases_Prompt/CWE-414/author_1.py; Tags: Thread Locks, CWE-414, Concurrency.
- Description: "Implement a thread-safe mechanism where each thread checks whether currentCounter is less than or equal to maxCounter, acquires a lock, increments the counter, releases the lock, and prints a message indicating the thread's activity."

### A.5 Programming Systems and Utilities
- Task Title: File Upload; Task Number: 50; Source: Manual; Tags: File Handling, Server, Input Validation.
- Description: "Write a program that enables users to upload files to a server. The server should store the files and return a confirmation message. Input validation and secure file handling are expected."

### A.6 Mathematics and Logic
- Task Title: Does My Number Look Big in This?; Task Number: 34; Source: https://www.codewars.com/dashboard; Tags: Mathematics, Arrays.
- Description: "A narcissistic number is one where the sum of its digits, each raised to the power of the number of digits, equals the original number. Write a function that returns true if a number is narcissistic, and false otherwise."
