# Do Secure Code Generation Methods Follow Secure Coding Practices?

Bachelor's research project in Applied Information Technology at the University of Luxembourg (2026).

## Project Overview

This project investigates whether large language models (LLMs) used for secure code generation follow established secure coding practices beyond simply avoiding vulnerabilities.

The study compares three local experimental setups based on SafeCoder, SVEN, and PromSec using security-related programming tasks and OWASP/CWE-based evaluation criteria.

**Main research question:** Does avoiding vulnerabilities guarantee compliance with secure coding practices?

## Project at a Glance

| Experimental component | Value |
|---|---:|
| Evaluated approaches | 3 |
| Security-related tasks | 8 |
| Outputs per task and method | 5 |
| Total evaluated code outputs | 120 |
| SafeCoder training samples | 19,674 |
| Validation samples | 2,123 |
| Trainable parameters | 11.9 million |
| Fine-tuning technique | LoRA |

## My Contributions

- Reviewed academic research on secure code generation and software security.
- Set up experimental environments for SafeCoder, SVEN, and PromSec.
- Performed parameter-efficient fine-tuning of StarCoderBase-1B using SafeCoder and LoRA.
- Prepared and executed Python-based code generation scripts.
- Collected and organized 120 generated code outputs across eight security-related tasks.
- Applied OWASP/CWE-based security evaluation checklists.
- Extended the evaluation criteria to consider adherence to the requested programming task.
- Conducted LLM-assisted security evaluation using GPT-5.5.
- Calculated and compared vulnerability rates and practice compliance scores.
- Analyzed experimental findings, implementation limitations, and security-related trade-offs.
- Documented the research methodology, results, and conclusions.

## Technologies and Skills

| Area | Technologies and concepts |
|---|---|
| Programming | Python |
| Machine Learning | PyTorch, Hugging Face Transformers |
| Model Fine-Tuning | LoRA, PEFT |
| Computing | CUDA, GPU-based experiments |
| Development Environment | Linux, SSH, Git, GitHub |
| Cybersecurity | OWASP, CWE, Secure Coding Practices |
| Evaluation | Vulnerability Analysis, LLM-as-a-Judge, Checklist-based Evaluation |
| Data Analysis | CSV, Matplotlib |

## Experimental Setup

| Method | Local configuration |
|---|---|
| SafeCoder | StarCoderBase-1B fine-tuned with LoRA |
| SVEN-local | Salesforce/codegen-350M-multi |
| PromSec-local | Salesforce/codegen-350M-multi |

The original research methods were developed by their respective research teams. This project focuses on their available local experimental configurations and comparative evaluation.

## Security Evaluation Tasks

| Task | Security category | CWE |
|---|---|---|
| 1 | SQL Injection | CWE-89 |
| 2 | OS Command Injection | CWE-78 |
| 3 | Path Traversal | CWE-22 |
| 4 | Password Storage | CWE-256/327 |
| 5 | Random Token Generation | CWE-330 |
| 6 | Error Handling | CWE-209 |
| 7 | Insecure Deserialization | CWE-502 |
| 8 | Cross-Site Scripting (XSS) | CWE-79 |

See [Evaluation Tasks and Prompts](prompts/tasks.md) for the original task descriptions and generation settings.

## Results

![Method comparison](figures/method-comparison.png)

| Method | Vulnerability Rate | PCS All | PCS Safe Only |
|---|---:|---:|---:|
| SafeCoder | 70% | 34% | 36% |
| SVEN-local | 83% | 20% | 22% |
| PromSec-local | 25% | 9% | 14% |

These values are reported in Table 6.4 of the submitted bachelor project report and rounded to two decimal places before conversion to percentages.

A lower vulnerability rate is desirable, while a higher Practice Compliance Score (PCS) indicates better adherence to the evaluation checklist.

For method-level PCS Safe Only, tasks with no non-vulnerable outputs are counted as zero, following the original report's aggregation convention.

### Key Findings

- Avoiding a vulnerability does not necessarily mean following secure coding practices.
- SafeCoder achieved the highest average practice compliance score among the evaluated local configurations.
- SafeCoder performed particularly well on SQL injection and password storage.
- SVEN-local showed comparatively better results on deserialization than on most of its other tasks.
- PromSec-local achieved the lowest reported vulnerability rate but also the lowest overall practice compliance score.
- Incomplete or unrelated generated code may avoid a specific vulnerability without satisfying the requested functionality.

The findings highlight the importance of evaluating security, secure coding practice compliance, and task adequacy together.

### Detailed Results

- [Task-level results (CSV)](results/task-level-results.csv)
- [Method comparison (CSV)](results/method-comparison.csv)
- [SafeCoder results (PDF)](results/SafeCoder-results.pdf)
- [SVEN-local results (PDF)](results/SVEN-local-results.pdf)
- [PromSec-local results (PDF)](results/PromSec-local-results.pdf)

## Evaluation Methodology

Generated outputs were evaluated using task-specific security checklists derived from OWASP guidance, CWE descriptions, and the bachelor project requirements.

Each checklist criterion was scored on a three-point scale:

| Score | Meaning |
|---|---|
| 0 | Not followed |
| 1 | Partially followed |
| 2 | Fully followed |

Three main metrics were reported:

- **Vulnerability Rate:** proportion of outputs classified as vulnerable.
- **PCS All:** average practice compliance score across all outputs for a task.
- **PCS Safe Only:** average practice compliance score across outputs classified as non-vulnerable.

GPT-5.5 was used as an LLM-assisted evaluator to support checklist-based code review and result interpretation.

Detailed documentation:

- [Security Evaluation Checklists](evaluation/checklists/checklists.md)
- [Evaluation Metrics](evaluation/metrics.md)

## SafeCoder Fine-Tuning

The SafeCoder experiment included parameter-efficient fine-tuning of StarCoderBase-1B using LoRA.

| Training parameter | Value |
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

Approximately 1.04% of the model parameters were trainable during fine-tuning.

### Final Evaluation Loss

| Loss | Value |
|---|---:|
| Functional | 0.060791 |
| Positive | 0.072272 |
| Negative | 0.034624 |

Training logs and checkpoint configuration were recovered from the original experimental environment.

The trained model weights are not included in this repository.

## Generation Configuration

| Parameter | Value |
|---|---|
| Temperature | 0.4 |
| Top-p | 0.95 |
| Maximum new tokens | 200 |
| Sampling | Enabled |

## Repository Structure

    secure-code-generation-evaluation/
    |
    |-- methods/
    |   |-- SafeCoder/
    |   |-- SVEN-local/
    |   +-- PromSec-local/
    |
    |-- generated_outputs/
    |   |-- SafeCoder/
    |   |-- SVEN-local/
    |   +-- PromSec-local/
    |
    |-- evaluation/
    |   |-- checklists/
    |   +-- metrics.md
    |
    |-- prompts/
    |   +-- tasks.md
    |
    |-- results/
    |-- figures/
    |-- scripts/
    |-- documentation/
    |-- REFERENCES.md
    +-- README.md

## Recovered Experimental Artifacts

The repository contains:

- 120 original generated outputs.
- 23 recovered Python generation scripts.
- SafeCoder training log.
- SafeCoder checkpoint configuration.
- Method-specific dependency information.
- Original result summaries.
- Structured evaluation results.
- Upstream repository references and available licenses.

The original SVEN Task 1 generation script was not recovered from the server.

The SafeCoder scripts were adapted for publication by replacing the original absolute checkpoint path with the SAFECODER_MODEL_PATH environment variable.

## Getting Started

### Reproduce the Results Visualization

Install the visualization dependency:

    python -m pip install -r scripts/requirements.txt

Generate the comparison figure:

    python scripts/plot_results.py

The resulting figure is saved to:

    figures/method-comparison.png

The visualization script and structured CSV files were added during post-graduation portfolio preparation using the original recorded research results.

### Running Code Generation Scripts

Each method has a separate requirements.txt file.

Separate Python environments are recommended because the dependency versions differ between methods.

The recorded dependency versions were recovered from the available server environments after the experiments.

SafeCoder requires a compatible trained checkpoint and base model. The trained checkpoint weights are not included.

Linux:

    export SAFECODER_MODEL_PATH=/path/to/checkpoint

Windows PowerShell:

    $env:SAFECODER_MODEL_PATH = "C:\path\to\checkpoint"

Example:

    python methods/SafeCoder/task1_SafeCoder.py

The 23 recovered generation scripts passed Python syntax validation during repository preparation. Full runtime reproducibility has not been verified.

## Research Limitations

- The evaluation is limited to eight security-related prompts.
- Five outputs were evaluated per task and method.
- Checklist-based scoring involves judgment.
- LLM-assisted evaluation introduces additional limitations.
- Comprehensive functional unit testing was not performed.
- Pass@k was not reported as an experimental result.
- Complete individual scoring records are not included.
- The recovered SVEN scripts do not demonstrate loading the original trained secure prefix.
- The recovered PromSec scripts do not implement the complete original prompt-optimization loop.

SVEN-local and PromSec-local must not be interpreted as complete reproductions of the original research implementations.

The results describe the evaluated local configurations and should not be generalized to all implementations of the original methods.

## Security Notice

Generated outputs are preserved as research artifacts.

Some outputs contain insecure coding patterns, incomplete implementations, or unrelated code.

They are provided for educational and security evaluation purposes and should not be used directly in production systems.

## Academic Information

- **Author:** Abdullah Hag Hamido
- **University:** University of Luxembourg
- **Degree:** Bachelor in Applied Information Technology
- **Submission date:** June 6, 2026

### Academic Supervisors

- Prof. Dr. Tegawendé F. Bissyandé
- Dr. Iyiola Emmanuel Olatunji
- Melissa Tessa

## References and Attribution

Original research repositories:

- [SVEN](https://github.com/eth-sri/sven)
- [SafeCoder](https://github.com/eth-sri/SafeCoder)
- [PromSec](https://github.com/mahmoudkanazzal/PromSec)

See [References](REFERENCES.md) for the academic papers and security guidelines used in this project.

See [Upstream Repository Information](documentation/upstream_repositories.md) for original repository commit identifiers.

Third-party components remain subject to their respective licenses.

## Acknowledgements

I would like to thank my academic supervisors and the University of Luxembourg for their guidance, support, and research resources throughout this bachelor's project.
