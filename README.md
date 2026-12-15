# 🛡️ CodeShield-AI (7B) — Defensive Cybersecurity Auditor

**CodeShield-AI** is an open-source, locally deployable defensive cybersecurity auditor fine-tuned from `Qwen2.5-Coder-7B-Instruct` using Unsloth QLoRA.

## 📊 Training Metrics
- **Base Model:** `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`
- **Dataset:** 85% `CyberNative/Code_Vulnerability_Security_DPO` + 15% `mlabonne/FineTome-100k`
- **Split:** Train `3,609` | Val `773` | Test `774`
- **Final Loss:** Training `0.2660` | Validation `0.2870` (Zero overfitting)

## 💻 Run Locally with Ollama
```bash
ollama create codeshield-ai -f Modelfile
ollama run codeshield-ai
```
