[[../index|Wiki]] | [[../summary|Summary]] | [[../digest|Digest]]
# Appendix A.1 Bug Categories Reference (Table 12)
**In one sentence:** Appendix A.1 defines 12 bug categories mapping Sonar rules to failure modes — API contract violation, control-flow, exception handling, resource leak, concurrency, type-safety, pattern/regex, null/data-value, serialization, performance/structure, data structure, and Other.
## Key points
- Appendix A.1 presents Table 12: Bugs Categories and Sonar Rules, with columns for Bugs Categories, Description / Rule Examples, and Sonar Rules Assigned.
- API contract violation covers returns, parameters, types, ignored result, equals/hashcode mismatch, contract breaking, and incompatible use, assigned java:S1206, S1221, S2109, S2159, S2177, S2225, S4143, S6863, S7184, S899.
- Control-flow mistake covers always true/false, conditional blocks, unreachable code, logic error, and infinite/incorrect branching, assigned java:S2189, S2583, S3923, javabugs:S2190.
- Exception handling covers swallowing, suppressing, not propagating, and mishandling exceptions and finally, assigned java:S1143, S1163, S2142, S3551.
- Resource mgmt/leak covers unclosed resources, leaks, missed close, and incorrect freeing, assigned java:S2095, S2116, S2886, S5164; concurrency/threading covers broken synchronization, volatile misuse, thread-unsafe ops, double-checked locking, and param sync, assigned java:S2168, S2222, S2445, S3077, S3078.
- Null/data-value covers NPE, returns null, invalid/misused Optionals, misused null checks, and redundant null-substitute, assigned java:S2259, S2789, S3655; the remaining categories are Type-safety/casts, Pattern/regex, Serialization/Serializable, Performance/structure, Data structure, and Other for any bug not above.
---
## Table 12: Bugs Categories and Sonar Rules
**Covers:** Appendix A.1, Table 12 (p. 22–23)

| Bugs Category | Description / Rule Examples | Sonar Rules Assigned |
|---|---|---|
| API contract violation | Returns, parameters, types, result ignored, equals/hashcode mismatch, contract breaking, incompatible | java:S1206 java:S1221 java:S2109 java:S2159 java:S2177 java:S2225 java:S4143 java:S6863 java:S7184 java:S899 |
| Control-flow mistake | Always true/false, conditional blocks, unreachable, logic error, infinite/incorrect branching | java:S2189 java:S2583 java:S3923 javabugs:S2190 |
| Exception handling | Swallowing, suppressing, not propagating, mishandling exceptions and finally | java:S1143 java:S1163 java:S2142 java:S3551 |
| Resource mgmt/leak | Unclosed resources, leaks, missed close, incorrect freeing | java:S2095 java:S2116 java:S2886 java:S5164 |
| Concurrency/threading | Broken synchronization, volatile misuse, thread-unsafe ops, double-checked locking, param sync | java:S2168 java:S2222 java:S2445 java:S3077 java:S3078 |
| Type-safety/casts | Broken/illegal/unsafe casts, illegal type use, invalid class cast, use-after-cast, wrong generic | java:S1872 java:S2175 java:S2184 java:S2677 javabugs:S6320 |
| Pattern/regex | Broken patterns, regex syntax or misuse, matches empty, ambiguous/redundant expressions | java:S2639 java:S5842 java:S5850 java:S5855 java:S5856 |
| Null/data-value | NPE, returns null, invalid/misused Optionals, misused null checks, redundant null-substitute | java:S2259 java:S2789 java:S3655 |
| Serialization/Serializable | Missing implements Serializable, writing unserializable object, incompatible object serialization | java:S2118 java:S2441 |
| Performance/structure | Stack overflows, repeated computation, non-terminating recursion, infinite loop | java:S1751 java:S2119 java:S5998 |
| Data structure | Wrong collection usage, wrong element access, improper generic usage, index-out-of-bounds, assignment | javabugs:S6466 |
| Other | Any bug not above | — |

**Covers:** Appendix A.1 Bugs categories, Table 12: Bugs Categories and Sonar Rules
