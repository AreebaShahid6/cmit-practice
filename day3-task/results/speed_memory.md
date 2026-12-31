# Speed and memory

GPU: Tesla T4, dtype: float16, max_new_tokens: 300, greedy, thinking off

| model | load_time_s | memory_after_load_GB | parameters_B | peak_memory_GB | avg_answer_time_s | total_time_s | avg_tokens_per_s |
|---|---|---|---|---|---|---|---|
| 2B | 58.4 | 4.12 | 2.21 | 4.16 | 11.94 | 119.4 | 22.5 |
| 4B | 56.7 | 8.46 | 4.54 | 8.54 | 16.61 | 166.1 | 16.7 |
