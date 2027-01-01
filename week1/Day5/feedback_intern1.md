# Feedback for Intern 1

**Strength:** Your decision is well supported by numbers. Qwen3.5-4B scored 70% against 45% for the 2B model, and it had only 2 zero-score answers compared to 8 for the 2B model. For a food business open 4 PM to 3 AM, fewer completely wrong answers is very important during busy hours. Your good example also shows honesty, where the model did not make up a story about a police visit.

**Problem:** Your chosen 4B model is very slow for live customer chat. It took 11.54 seconds average answer time, more than double the 2B model’s 5.20 seconds, and used 9.34 GB GPU memory against 4.56 GB. At busy dinner time, an 11 second delay for simple menu and price questions can still lose orders, which is the main problem you wanted to solve.

**Fix:** Before final deployment, test the 4B model with shorter answers, for example max 80 to 100 tokens, and measure if the score stays near 70% while time comes down. Also add a strict rule in the system prompt: do not invent refund or discount policies, say “I will check and confirm” instead, because your bad examples show invented refund policy and a flat “No” to student discounts.
