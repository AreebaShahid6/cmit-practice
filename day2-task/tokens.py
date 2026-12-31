from pathlib import Path

import pandas as pd
from transformers import AutoTokenizer

HERE = Path(__file__).resolve().parent
MODELS = ["Qwen/Qwen2.5-0.5B-Instruct", "gpt2"]
FORMS = ["english", "roman_urdu", "urdu"]
SPELLINGS = {
    "no": ["nahi", "nahin", "nai"],
    "what": ["kya", "kia", "keya"],
    "good": ["acha", "achha", "accha"],
    "very": ["bohat", "bohot", "bahut"],
}

toks = {m: AutoTokenizer.from_pretrained(m) for m in MODELS}


def count(model, text):
    return len(toks[model].encode(text, add_special_tokens=False))


# Use sir's sample sentences too, if you save them as sample_sentences.csv
rows = []
for file in ["sentences.csv", "sample_sentences.csv"]:
    if not (HERE / file).exists():
        continue
    data = pd.read_csv(HERE / file)
    for model in MODELS:
        for i, line in data.iterrows():
            for form in FORMS:
                if form in data and isinstance(line[form], str):
                    rows.append({"file": file, "model": model, "sentence": i + 1,
                                 "form": form, "text": line[form], "tokens": count(model, line[form])})
counts = pd.DataFrame(rows)
counts.to_csv(HERE / "my_token_counts.csv", index=False, encoding="utf-8-sig")
averages = counts.groupby(["model", "form"])["tokens"].mean()
print("Average tokens per sentence\n", averages.round(1))

spelling = pd.DataFrame(
    [{"meaning": meaning, "spelling": word, "model": m, "tokens": count(m, word)}
     for meaning, words in SPELLINGS.items() for word in words for m in MODELS])
spelling.to_csv(HERE / "spelling_comparison.csv", index=False)
print("\n", spelling.pivot_table(index=["meaning", "spelling"], columns="model", values="tokens"))

# Assumption: 200 incoming messages a day, one sentence each, replies not counted
daily = (averages * 200).round().astype(int).rename("tokens_per_day").reset_index()
daily.to_csv(HERE / "daily_tokens.csv", index=False)
print("\nTokens per day for 200 messages\n", daily.to_string(index=False))
