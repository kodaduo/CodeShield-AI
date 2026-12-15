# 🛡️ CodeShield-AI (7B) — Defensive Cybersecurity Auditor

**CodeShield-AI** is an open-source, locally deployable defensive cybersecurity auditor fine-tuned from `Qwen2.5-Coder-7B-Instruct` using Unsloth QLoRA.

## 🤗 Model Weights
- **GGUF (Q4_K_M — 4.68 GB):** [kodaduo/CodeShield-AI-Q4_K_M-GGUF](https://huggingface.co/kodaduo/CodeShield-AI-Q4_K_M-GGUF)
- **Full 16-bit Safetensors (15.2 GB):** [kodaduo/CodeShield-AI](https://huggingface.co/kodaduo/CodeShield-AI)
- **GitHub Releases (`v1.0.0` Split Archive):** [Releases Page](https://github.com/kodaduo/CodeShield-AI/releases/tag/v1.0.0)

## 🚀 Quick Start

### Option 1: Ollama (1 Command)
```bash
ollama run hf.co/kodaduo/CodeShield-AI-Q4_K_M-GGUF
```

### Option 2: Python Security Scanner (`audit.py`)
```bash
pip install -r requirements.txt
python audit.py path/to/vulnerable_file.py
```

## 📊 Training Details
- **Base Model:** `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`
- **Dataset Mix:** 85% `CyberNative/Code_Vulnerability_Security_DPO` + 15% `mlabonne/FineTome-100k`
- **Split:** Train `3,609` | Val `773` | Test `774`
- **Final Loss:** Train `0.2660` | Val `0.2870`
