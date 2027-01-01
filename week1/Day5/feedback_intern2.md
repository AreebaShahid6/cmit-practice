# Feedback for Intern 2

**Strength:** Your comparison is very clear because both models got the same STORE_CONTEXT, same 20 prompts, max_new_tokens=250 and temperature=0.2. The result is also easy to understand, Qwen3.5-4B scored 38/40 against 31/40 for the 2B model, with perfect 2.00 averages in English and Roman Urdu. Your good answer example, Q1, shows this well because it gives stock, price PKR 1,850, delivery time, COD fee and free delivery limit in one answer.

**Problem:** Your two failures are not really model failures, they are setup changes. Incomplete replies and temperature setting do not show where the model gave a wrong business answer. Also, your chosen model is slow for WhatsApp, 9.18 seconds average time, and it still collapsed in Urdu on Q19 with a score of 0, even though Urdu average is 1.67.

**Fix:** Replace one setup failure with a real wrong answer from the notebook, with its cause and harm for Ansak Attar, for example a wrong price, wrong COD fee, or invented stock. Also test the 4B model with repetition penalty for Urdu and quantization to reduce the 8.147 GB memory and 9.18s time before final deployment.
