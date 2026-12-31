# Week 1: Running open source models

Comparison of Qwen3.5-2B and Qwen3.5-4B on a Kaggle T4 GPU. Licence of both models: Apache 2.0.

| Deliverable | File |
|---|---|
| Notebook with 20 saved answers | `week1_qwen_comparison.ipynb`, `results/answers_20.csv` |
| Speed and memory table | `results/speed_memory.md` |
| Temperature comparison | `results/temperature_comparison.md` |
| Recovery log | `recovery_log.md` |
| Prospect list | `prospects.csv` |

## How to run
Import the notebook into Kaggle, set Accelerator to GPU T4 x2 and Internet to On, then Run All.

## Settings
10 questions (4 English, 3 Roman Urdu, 3 Urdu), greedy decoding, max 300 new tokens, thinking off.
Temperature test: 3 questions at 0.1 and 1.2.

## Findings

| | Qwen3.5-2B | Qwen3.5-4B |
|---|---|---|
| Peak GPU memory | 4.16 GB | 8.54 GB |
| Average answer time | 11.94 s | 16.61 s |
| Tokens per second | 22.5 | 16.7 |

- **Speed:** the 4B took about 39% longer per answer.
- **Memory:** the 4B needed about twice as much.
- **Length:** 8 of 10 answers from each model hit the 300-token limit and are cut off, so answer times mostly reflect generation speed.
- **Maths (Q03):** the correct result is 25% markup and 20% profit margin. Both models calculated profit margin on cost price, which is wrong.
- **English:** both were readable. The 4B's customer reply was safer.
- **Roman Urdu:** the 2B misunderstood Q05 and wrote a confused message for Q06. The 4B understood Q05 but answered Q06 in Hindi (Devanagari) script.
- **Urdu:** the 4B was generally clearer. The 2B used several wrong words.
- **Choice:** the 4B is the better of the two for this use, but its Urdu, Roman Urdu and maths answers still need checking by a person.

These findings come from one run of 10 questions.
