# Day 2: How an LLM reads text

## My prediction (written before running tokens.py)
Most tokens: Urdu, because these models saw much less Urdu text than English, so I expect Urdu words to split into more pieces.

**Result:** correct. Urdu needed the most tokens in both models.

## Data
20 sentences in English, Roman Urdu and Urdu: 10 for a clothing shop and 10 customer support samples. My sir asked me to make the samples myself. I made them with AI help.

## Token counts (average per sentence)
| Model | English | Roman Urdu | Urdu |
|---|---|---|---|
| Qwen2.5-0.5B | 6.8 | 11.9 | 21.0 |
| GPT-2 | 6.8 | 13.0 | 39.4 |

## Spelling comparison (tokens)
| Meaning | Spelling | Qwen | GPT-2 |
|---|---|---|---|
| good | acha / achha / accha | 1 / 2 / 2 | 1 / 2 / 2 |
| no | nahi / nahin / nai | 2 / 2 / 2 | 2 / 2 / 1 |
| very | bohat / bohot / bahut | 2 / 2 / 2 | 3 / 3 / 2 |
| what | kya / kia / keya | 2 / 2 / 2 | 2 / 2 / 2 |

## Next-word predictions (Qwen, top 5 with probability %)
"Blank" means the token shows as empty space.

| Prompt | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| The price of this shirt is | $ (20.3) | blank (17.9) | reduced (8.4) | going (8.4) | now (7.0) |
| Mera order abhi tak | , (8.2) | k (4.4) | a (3.9) | blank (3.4) | h (2.6) |
| آپ کی دکان | blank (13.7) | ی (6.1) | ا (5.7) | ک (3.9) | ب (3.7) |

## Daily tokens for 200 messages
Average tokens per sentence x 200. One message is one sentence. Replies are not counted.

| Model | English | Roman Urdu | Urdu |
|---|---|---|---|
| Qwen2.5-0.5B | 1360 | 2380 | 4210 |
| GPT-2 | 1360 | 2600 | 7870 |

## What I learned
- A token is not always a word. One word can be split into several pieces.
- The same meaning costs different amounts. With Qwen, Urdu used about 3 times the tokens of English. With GPT-2, about 6 times.
- Spelling can change the token count, for example acha (1) and achha (2).
- The model choice matters: for Urdu, Qwen used far fewer tokens than GPT-2.
- For English, the next guesses were words or symbols that fit. For Roman Urdu and Urdu, many were single letters or punctuation.
