# Week 1, Day 5: Capstone 1, Two-Model Comparison

## Objective
Compare two open-source models as a customer assistant for **Pashm**, an online women's clothing shop in Pakistan, and find which one suits its customer questions better.

## Models
| Name | Model ID |
|---|---|
| Model A | `Qwen/Qwen2.5-7B-Instruct` |
| Model B | `unsloth/Llama-3.2-3B-Instruct` |

Both models got the same system prompt, business information and 20 questions (7 English, 7 Roman Urdu, 6 Urdu).
Settings for both: `max_new_tokens=512`, `do_sample=False` (greedy decoding, so temperature is not used), `repetition_penalty=1.0`, `float16`.

## Files
| File | Contents |
|---|---|
| `notebook.ipynb` | Runs both models and saves the answers |
| `system_prompt.txt` | System prompt |
| `business_info.txt` | Shop information given to the models |
| `questions.txt` | The 20 test questions |
| `answers.csv` | 40 answers with time and token count |
| `summary.csv` | Speed and memory results |
| `score_sheet.xlsx` | 40 scores with reasons, comparison table, 5 failures |
| `recommendation.md` | One-page recommendation |
| `presentation.md` | Presentation notes |
| `feedback_intern1.md`, `feedback_intern2.md` | Feedback for 2 interns |
| `day5.md` | Where AI was used |

## How to run
1. Upload `notebook.ipynb` to Kaggle.
2. Add `system_prompt.txt`, `business_info.txt` and `questions.txt` as a dataset input.
3. Turn on a GPU accelerator (the saved run used 2 GPUs) and turn on Internet to download the models.
4. Restart the session and run all cells in order.
5. Find `answers.csv` and `summary.csv` in `/kaggle/working/`.

The notebook writes `answers.csv` with empty score columns. The scores and reasons are in `score_sheet.xlsx`.

## Results
| Measure | Qwen 2.5 7B | Llama 3.2 3B |
|---|---|---|
| Total score (out of 40) | 28 | 26 |
| English average (out of 2) | 1.71 | 1.86 |
| Roman Urdu average (out of 2) | 1.43 | 1.00 |
| Urdu average (out of 2) | 1.00 | 1.00 |
| Average answer time (s) | 2.98 | 2.84 |
| Tokens per second | 12.50 | 17.66 |
| Peak GPU memory (GB, all GPUs) | 14.46 | 6.26 |
| Answers cut off | 0 | 0 |

## Final result
**Chosen model:** Qwen 2.5 7B

**Main reason:** It scored 28/40 against Llama's 26/40 and did better in Roman Urdu (1.43 against 1.00), and correct Roman Urdu answers matter more to me than the small speed difference (2.98 s against 2.84 s), although it uses more GPU memory (14.46 GB against 6.26 GB).
