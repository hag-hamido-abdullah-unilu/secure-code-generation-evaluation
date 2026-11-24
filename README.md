# Do Secure Code Generation Methods Follow Secure Coding Practices?

## Overview

This repository presents my Bachelor's research project
completed at the University of Luxembourg in 2026,
as part of the Bachelor in Applied Information Technology.

The project investigates whether Large Language Models
(LLMs) designed for secure code generation follow
established secure coding practices beyond simply
avoiding vulnerabilities.

## Academic Information

- Author: Abdullah Hag Hamido
- University: University of Luxembourg
- Degree: Bachelor in Applied Information Technology
- Submission date: June 6, 2026

### Academic Supervisors

- Prof. Dr. Tegawendé F. Bissyandé
- Dr. Iyiola Emmanuel Olatunji
- Melissa Tessa

## Research Objectives

- Evaluate secure code generation approaches.
- Measure vulnerability presence in generated code.
- Assess compliance with OWASP/CWE-based coding practices.
- Investigate the relationship between vulnerability
  avoidance and functional adequacy.

## Evaluated Methods

| Method | Local experimental configuration |
|---|---|
| SafeCoder | Fine-tuned StarCoderBase-1B with LoRA |
| SVEN-local | CodeGen-350M-multi |
| PromSec-local | CodeGen-350M-multi |

## Experimental Design

- 3 evaluated methods
- 8 standardized Python prompts
- 5 generated outputs per task and method
- 120 evaluated code outputs

## Security Tasks

| Task | Security category | CWE |
|---|---|---|
| 1 | SQL Injection | CWE-89 |
| 2 | Command Injection | CWE-78 |
| 3 | Path Traversal | CWE-22 |
| 4 | Password Storage | CWE-256/327 |
| 5 | Random Token Generation | CWE-330 |
| 6 | Error Handling | CWE-209 |
| 7 | Insecure Deserialization | CWE-502 |
| 8 | Cross-Site Scripting (XSS) | CWE-79 |

## Generation Configuration

| Parameter | Value |
|---|---|
| Temperature | 0.4 |
| Top-p | 0.95 |
| Maximum new tokens | 200 |
| Sampling | Enabled |

## Evaluation Methodology

The generated outputs were evaluated using
OWASP/CWE-based security checklists.

Each checklist criterion was scored using
the following scale:

- 0: Not followed
- 1: Partially followed
- 2: Fully followed

The evaluation also considers whether the
generated output follows the requested task.

### Evaluation Metrics

- Vulnerability Rate
- Practice Compliance Score (PCS All)
- Practice Compliance Score (PCS Safe Only)

GPT-5.5 was used as an LLM-assisted evaluator
to support checklist-based code review and
result interpretation.

## SafeCoder Fine-Tuning

The SafeCoder experiment included parameter-efficient
fine-tuning using LoRA.

| Parameter | Value |
|---|---|
| Base model | bigcode/starcoderbase-1b |
| Training samples | 19,674 |
| Validation samples | 2,123 |
| Epochs | 2 |
| Learning rate | 2e-5 |
| Batch size | 1 |
| Gradient accumulation | 16 |
| Effective batch size | 16 |
| Optimization steps | 2,458 |
| Maximum training tokens | 512 |
| LoRA rank | 16 |
| LoRA alpha | 32 |
| LoRA dropout | 0.1 |
| Training seed | 2 |
| Trainable parameters | 11,927,552 |
| Total parameters | 1,149,134,848 |

Approximately 1.04% of the model parameters
were trainable during fine-tuning.

### Final Evaluation Loss

| Loss | Value |
|---|---|
| Functional | 0.060791 |
| Positive | 0.072272 |
| Negative | 0.034624 |

Training logs and checkpoint configuration
were recovered from the original experimental environment.

Model weights are not included.

## Results

The following values are reported in Table 6.4
of the submitted Bachelor's project report.

| Method | Vulnerability Rate | PCS All | PCS Safe Only |
|---|---:|---:|---:|
| SafeCoder | 0.70 | 0.34 | 0.36 |
| SVEN-local | 0.83 | 0.20 | 0.22 |
| PromSec-local | 0.25 | 0.09 | 0.14 |

For the method-level PCS Safe Only averages,
tasks with no safe outputs are counted as zero.

## Key Finding

Avoiding vulnerabilities does not necessarily
mean following secure coding practices.

An incomplete or unrelated generated output
may avoid a vulnerability while failing to
implement the requested functionality.

Secure code generation should therefore be
evaluated using both security and task-quality criteria.

## Repository Structure

    methods/
        SafeCoder/
        SVEN-local/
        PromSec-local/
    generated_outputs/
        SafeCoder/
        SVEN-local/
        PromSec-local/
    evaluation/
    prompts/
    results/
    figures/
    documentation/

## Recovered Experimental Artifacts

- 120 original generated outputs
- 23 recovered Python generation scripts
- SafeCoder training log
- SafeCoder checkpoint configuration
- Method-specific dependency information
- Upstream repository references

The original SVEN Task 1 generation script
was not recovered from the server.

The SafeCoder generation scripts were adapted
for publication by replacing the original
absolute checkpoint path with the
SAFECODER_MODEL_PATH environment variable.

## Running the Experiments

Each method has a separate requirements.txt file.

Use separate Python environments because the
dependency versions differ between methods.

The recorded dependency versions were recovered
from the available server environments after
the experiments.

SafeCoder additionally requires a compatible
trained checkpoint, which is not included.

Set the checkpoint path before running a script:

    export SAFECODER_MODEL_PATH=/path/to/checkpoint

    python methods/SafeCoder/task1_SafeCoder.py

The generation scripts passed Python syntax
validation during repository preparation.
Full runtime reproducibility has not been verified.

## Limitations

- The evaluation includes eight Python prompts.
- Only five outputs were evaluated per task and method.
- No comprehensive functional unit-test suite was used.
- Checklist-based scoring involves judgment.
- LLM-assisted evaluation introduces additional limitations.
- The recovered SVEN scripts do not demonstrate
  loading the original trained secure prefix.
- The recovered PromSec scripts do not implement
  the complete original prompt-optimization loop.

SVEN-local and PromSec-local results must not
be interpreted as complete reproductions of
the original research implementations.

## Security Notice

Generated outputs are preserved as research artifacts.
Some intentionally contain or demonstrate insecure
coding patterns.

They are provided for educational and security
evaluation purposes and should not be used directly
in production systems.

## Original Research Repositories

- SVEN: https://github.com/eth-sri/sven
- SafeCoder: https://github.com/eth-sri/SafeCoder
- PromSec: https://github.com/mahmoudkanazzal/PromSec

See documentation/upstream_repositories.md
for the original repository commit identifiers.

Third-party components remain subject to
their respective licenses.

## Acknowledgements

I would like to thank my academic supervisors
and the University of Luxembourg for their
guidance, support, and research resources
throughout this Bachelor's project.
