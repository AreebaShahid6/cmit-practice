# Day 2: How an LLM reads text

Token counts for English, Roman Urdu and Urdu, and next-word predictions.

## Files
- `tokens.py`: token counts, spelling comparison and daily tokens (Qwen2.5-0.5B and GPT-2)
- `next_word.py`: top 5 next tokens for 3 prompts (Qwen2.5-0.5B)
- `sentences.csv`: 10 clothing shop sentences
- `sample_sentences.csv`: 10 customer support sample sentences
- `my_token_counts.csv`, `spelling_comparison.csv`, `daily_tokens.csv`, `next_word_results.csv`: results
- `day2.md`: one-page report
- `screenshots/`: terminal results

## How to run (Windows PowerShell)

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe tokens.py
    .\.venv\Scripts\python.exe next_word.py

The first run downloads the models (about 1 GB).
