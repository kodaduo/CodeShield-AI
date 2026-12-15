import sys
from huggingface_hub import hf_hub_download
from llama_cpp import Llama

if len(sys.argv) < 2:
    print("Usage: python audit.py <path_to_source_file>")
    sys.exit(1)

with open(sys.argv[1], "r", encoding="utf-8") as f:
    code = f.read()

model_path = hf_hub_download(
    repo_id="kodaduo/CodeShield-AI-Q4_K_M-GGUF",
    filename="codeshield-ai-q4_k_m.gguf",
)

llm = Llama(model_path=model_path, n_ctx=8192, n_gpu_layers=-1, verbose=False)
res = llm.create_chat_completion(
    messages=[
        {"role": "system", "content": "You are CodeShield-AI, a defensive cybersecurity auditor. Identify vulnerabilities and provide secure fixes."},
        {"role": "user", "content": f"Audit this code for security vulnerabilities:\n\n```\n{code}\n```"},
    ],
    temperature=0.2,
)
print(res["choices"][0]["message"]["content"])
