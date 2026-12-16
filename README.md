# CodeShield-AI

[![Hugging Face GGUF](https://img.shields.io/badge/Hugging%20Face-GGUF%20Q4__K__M-yellow?logo=huggingface)](https://huggingface.co/kodaduo/CodeShield-AI-Q4_K_M-GGUF)
[![Hugging Face 16-bit](https://img.shields.io/badge/Hugging%20Face-16--bit%20Safetensors-blue?logo=huggingface)](https://huggingface.co/kodaduo/CodeShield-AI)
[![GitHub Release](https://img.shields.io/github/v/release/kodaduo/CodeShield-AI?label=Release&color=green)](https://github.com/kodaduo/CodeShield-AI/releases/tag/v1.0.0)
[![License](https://img.shields.io/badge/License-Apache%202.0-lightgrey.svg)](https://www.apache.org/licenses/LICENSE-2.0)

**CodeShield-AI** is a local-first defensive cybersecurity code auditor built on `Qwen2.5-Coder-7B-Instruct`. Designed for privacy-sensitive engineering teams and security researchers, it runs completely offline on consumer GPUs or CPUs to detect vulnerabilities, map CWE classifications, and generate secure code patches without sending proprietary source code to external APIs.

---

## Key Capabilities

- **Zero-Telemetry Local Auditing:** Runs offline via Ollama, `llama.cpp`, or Python (`llama-cpp-python`).
- **Structured Vulnerability Reporting:** Identifies the CWE category, explains the root cause and exploit vector, and outputs drop-in remediated code.
- **Multi-Language Coverage:** Audits Python, JavaScript/TypeScript, PHP, C/C++, Java, Go, and SQL.
- **Tuned Audit Guardrails:** Includes a calibrated `Modelfile` and CLI wrapper (`audit.py`) enforcing sink-to-CWE accuracy.

---

## Model Weights & Artifacts

| Artifact | Format | Size | Hosting | Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Quantized GGUF** | `Q4_K_M` (`.gguf`) | `4.68 GB` | [Hugging Face](https://huggingface.co/kodaduo/CodeShield-AI-Q4_K_M-GGUF) | Fast local inference on 6 GB+ VRAM or CPU |
| **Full Precision** | `BF16` (`.safetensors`) | `15.2 GB` | [Hugging Face](https://huggingface.co/kodaduo/CodeShield-AI) | Further fine-tuning, evaluation, or custom quants |
| **Release Archive** | Split GGUF (`part00`–`part02`) | `4.68 GB` | [GitHub Releases](https://github.com/kodaduo/CodeShield-AI/releases/tag/v1.0.0) | Direct mirror hosted on GitHub |

---

## Repository Structure

```text
CodeShield-AI/
├── config/                  # Tokenizer, chat template, and model architecture configs
├── audit.py                 # Standalone Python CLI security scanner
├── Modelfile                # Ollama configuration with tuned defensive system prompt
├── requirements.txt         # Python dependencies for CLI inference
└── README.md                # Project documentation
```

---

## Quick Start

### Option 1: Ollama with Tuned Audit Profile (Recommended)
```bash
git clone [https://github.com/kodaduo/CodeShield-AI.git](https://github.com/kodaduo/CodeShield-AI.git)
cd CodeShield-AI
ollama create codeshield -f Modelfile
ollama run codeshield
```

### Option 2: One-Line Ollama Run via Hugging Face
```bash
ollama run hf.co/kodaduo/CodeShield-AI-Q4_K_M-GGUF
```

### Option 3: Python CLI File Auditor (`audit.py`)
Scan any local source file directly from your terminal (automatically downloads the GGUF weights on first run):
```bash
pip install -r requirements.txt
python audit.py path/to/vulnerable_app.py
```

### Option 4: Assembling GitHub Release Split Files
If you download `codeshield-ai-q4_k_m.gguf.part00`, `.part01`, and `.part02` from [Releases (`v1.0.0`)](https://github.com/kodaduo/CodeShield-AI/releases/tag/v1.0.0), reconstruct the single GGUF binary:

- **Linux / macOS:**
  ```bash
  cat codeshield-ai-q4_k_m.gguf.part* > codeshield-ai-q4_k_m.gguf
  ```
- **Windows (Command Prompt):**
  ```cmd
  copy /b codeshield-ai-q4_k_m.gguf.part00 + codeshield-ai-q4_k_m.gguf.part01 + codeshield-ai-q4_k_m.gguf.part02 codeshield-ai-q4_k_m.gguf
  ```

---

## Vulnerability Detection Coverage

| Vulnerability Class | CWE ID | Typical Sinks Audited |
| :--- | :--- | :--- |
| **SQL Injection** | `CWE-89` | Raw string interpolation in `execute()`, ORM raw queries |
| **Cross-Site Scripting (XSS)** | `CWE-79` | Unsanitized DOM sinks (`innerHTML`), unescaped templates |
| **OS Command Injection** | `CWE-78` | `os.popen()`, `subprocess` with `shell=True`, `exec()` |
| **Server-Side Request Forgery** | `CWE-918` | Unvalidated URLs passed to `requests.get()`, `fetch()`, `urllib` |
| **Path Traversal** | `CWE-22` | Unbounded `path.join()`, `sendFile()`, `open()` user paths |
| **Insecure Deserialization** | `CWE-502` | `pickle.loads()`, unsafe `yaml.load()`, `unserialize()` |
| **Broken Access Control / IDOR** | `CWE-639` | Direct object lookups lacking ownership verification |
| **Buffer Overflow** | `CWE-120` | Unbounded `strcpy()`, `gets()`, `sprintf()` in C/C++ |

---

## Training Summary

- **Base Model:** `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`
- **Training Mix:** 85% `CyberNative/Code_Vulnerability_Security_DPO` + 15% `mlabonne/FineTome-100k`
- **Data Split:** `3,609` Train | `773` Validation | `774` Test
- **Final Metrics:** Training Loss `0.2660` | Validation Loss `0.2870`

---

## Disclaimer

CodeShield-AI is built strictly for **defensive security auditing, vulnerability remediation, and educational research**. Generated fixes should be reviewed by qualified engineers and validated with automated test suites prior to production deployment.
