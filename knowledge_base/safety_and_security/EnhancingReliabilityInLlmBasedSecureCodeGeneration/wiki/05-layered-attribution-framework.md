[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Layered Attribution Framework
**In one sentence:** The paper uses a layered attribution scheme (TABLE II) to decide whether a vulnerability driver is language-core or language-adjacent, assigning each SonarQube-reported weakness to one primary layer with a conservative lowest-necessary-layer tie-break to support RQ2.
## Key points
- Six attribution layers are defined: language-core (strict), standard runtime/library, ecosystem library/framework, platform/OS API, toolchain/optimization, and application security logic/policy.
- Language-core (strict) means properties required by the language spec or mandatory runtime semantics, e.g. C raw memory and unchecked buffers, Python default-argument evaluation, and Python string literal semantics relevant to header injection.
- Standard runtime/library covers defaults and APIs shipped with the standard platform, e.g. Java JCE/JSSE/JAXP configuration surfaces.
- Ecosystem library/framework covers third-party or dominant frameworks and their secure-by-default posture, e.g. crypto/TLS libraries and web frameworks.
- Platform/OS API covers system call semantics and filesystem/network primitives, e.g. POSIX check-then-use patterns driving TOCTOU (CWE-367), which the chunk explicitly says is "not a C language feature in the strict sense".
- Toolchain/optimization covers compiler/linker/runtime optimizations affecting security idioms, e.g. non-guaranteed memory wiping without a secure zeroization primitive.
- Application security logic/policy covers input validation, password policies, and configuration choices not determined by the language itself.
- Attribution procedure assigns one primary layer per weakness using standardized fields (language_feature, feature_category, feature_mechanism, comparative_analysis), with tie-break: "we assign it to the lowest layer that is necessary to produce the risk".
---
## TABLE II layers
**Covers:** TABLE II: Layered attribution used to interpret "language-aware" vulnerability drivers

| Layer | Definition / examples in chunk |
|---|---|
| Language-core (strict) | Properties required by the language spec or mandatory runtime semantics (e.g., C raw memory and unchecked buffers; Python default-argument evaluation; Python string literal semantics relevant to header injection). |
| Standard runtime/library | Defaults and APIs shipped with the standard platform (e.g., Java JCE/JSSE/JAXP configuration surfaces). |
| Ecosystem library/framework | Third-party or dominant frameworks and their secure-by-default posture (e.g., crypto/TLS libraries, web frameworks). |
| Platform/OS API | System call semantics and filesystem/network primitives (e.g., POSIX check-then-use patterns driving TOCTOU). |
| Toolchain/optimization | Compiler/linker/runtime optimizations that affect security idioms (e.g., non-guaranteed memory wiping without a secure zeroization primitive). |
| Application security logic/policy | Input validation, password policies, and configuration choices that are not determined by the language itself. |

Verbatim distinction: "behavior, or (5) application-level security logic/policy. This distinction is essential; e.g., TOCTOU (CWE-367) is an OS/POSIX check-use issue that can occur in any language using the same syscalls, not a C language feature in the strict sense."

## Attribution procedure
**Covers:** Attribution Procedure paragraph in chunk

- For each SonarQube-reported weakness, the authors use the standardized analysis fields "(language_feature, feature_category, feature_mechanism, and comparative_analysis) to assign one primary layer."
- Conservative tie-break rule, verbatim: "When the same vulnerability could plausibly be attributed to multiple layers, we apply a conservative tie-break rule: we assign it to the lowest layer that is necessary to produce the risk (e.g., if the risk exists because a library API allows insecure options, we assign it to the library layer rather than to the language)."
- Stated result: "This results in a reproducible mapping from observed vulnerabilities to language-core versus language-adjacent mechanisms, enabling a clearer interpretation of RQ2."
- Stated purpose of TABLE II: "Table II summarizes the attribution layers and the strict criteria used to avoid mislabeling OS, library, or toolchain mechanisms as language-core features."
