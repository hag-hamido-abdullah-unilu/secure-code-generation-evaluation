# References

This project builds on existing research in secure code generation
and established secure coding guidelines.

## Research Papers

### 1. SVEN

- Title: Large Language Models for Code: Security Hardening and Adversarial Testing
- Authors: Jingxuan He and Martin Vechev
- Conference: ACM CCS 2023
- Paper: https://arxiv.org/abs/2302.05319
- Repository: https://github.com/eth-sri/sven
- Relevance: Security-controlled code generation using trained continuous prefixes.

### 2. SafeCoder

- Title: Instruction Tuning for Secure Code Generation
- Authors: Jingxuan He, Mark Vero, Gabriela Krasnopolska, and Martin Vechev
- Conference: ICML 2024
- Paper: https://arxiv.org/abs/2402.09497
- Repository: https://github.com/eth-sri/SafeCoder
- Relevance: Security-aware instruction tuning and fine-tuning of language models.

### 3. PromSec

- Title: PromSec: Prompt Optimization for Secure Generation of Functional Source Code with Large Language Models (LLMs)
- Authors: Mahmoud Nazzal, Issa Khalil, Abdallah Khreishah, and NhatHai Phan
- Conference: ACM CCS 2024
- Paper: https://arxiv.org/abs/2409.12699
- Repository: https://github.com/mahmoudkanazzal/PromSec
- Relevance: Prompt optimization for secure and functional code generation.

### 4. Rethinking the Evaluation of Secure Code Generation

- Authors: Shih-Chieh Dai, Jun Xu, and Guanhong Tao
- Conference: ICSE 2026
- Paper: https://arxiv.org/abs/2503.15554
- DOI: https://doi.org/10.1145/3744916.3773217
- Relevance: Limitations of existing secure code generation evaluation methods and the importance of considering security and functionality together.

## Security Guidelines

### 5. OWASP Secure Coding Practices

- Organization: OWASP Foundation
- Document: Secure Coding Practices - Quick Reference Guide
- Website: https://owasp.org/
- Relevance: Foundation for the task-specific secure coding evaluation checklists.

### 6. Common Weakness Enumeration (CWE)

- Organization: MITRE
- Website: https://cwe.mitre.org/

The following CWE categories were considered in this project:

| CWE | Weakness |
|---|---|
| CWE-89 | SQL Injection |
| CWE-78 | OS Command Injection |
| CWE-22 | Path Traversal |
| CWE-256 | Plaintext Storage of a Password |
| CWE-327 | Use of a Broken or Risky Cryptographic Algorithm |
| CWE-330 | Use of Insufficiently Random Values |
| CWE-209 | Generation of Error Message Containing Sensitive Information |
| CWE-502 | Deserialization of Untrusted Data |
| CWE-79 | Cross-Site Scripting (XSS) |

## Attribution

The original secure code generation methods belong to their
respective authors and research teams.

This bachelor project focuses on local experimental setup,
model fine-tuning, code generation, security evaluation,
practice compliance analysis, and comparative results.

SVEN-local and PromSec-local represent the available local
experimental implementations and should not be interpreted
as complete reproductions of the original research methods.

Original repository information and available upstream
licenses are documented in the documentation directory.
