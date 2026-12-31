from pathlib import Path

import pandas as pd
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

HERE = Path(__file__).resolve().parent
NAME = "Qwen/Qwen2.5-0.5B-Instruct"
PROMPTS = ["The price of this shirt is", "Mera order abhi tak", "آپ کی دکان"]

tok = AutoTokenizer.from_pretrained(NAME)
model = AutoModelForCausalLM.from_pretrained(NAME).eval()

rows = []
for prompt in PROMPTS:
    with torch.no_grad():
        logits = model(**tok(prompt, return_tensors="pt")).logits[0, -1]
    top = torch.softmax(logits, dim=-1).topk(5)
    for rank, (p, i) in enumerate(zip(top.values, top.indices), 1):
        rows.append({"prompt": prompt, "rank": rank, "next_token": tok.decode([i]),
                     "probability_%": round(p.item() * 100, 1)})

result = pd.DataFrame(rows)
result.to_csv(HERE / "next_word_results.csv", index=False, encoding="utf-8-sig")
print(result.to_string(index=False))
