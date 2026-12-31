# Recovery log

|Field|Entry|
|-|-|
|Date and time|31/12/2026 18:23 (Pakistan time)|
|Task being done|Checking the 20 saved answers|
|Planted fault|Removed the 4B answer to Q06 from a copy of `answers.json`|
|Symptom|`AssertionError: Expected 20 answers, got 19`|
|How I found the cause|Compared the saved model and question pairs with the expected 2 x 10. Missing: 4B Q06|
|Fix applied|Restored `answers.json` from the original file|
|Check that the fix worked|The 20-answer check passed and the file matched the original byte for byte|
|Time taken to recover|Under 1 minute|
|How to prevent it next time|Keep an untouched copy of results and run the answer-count check before uploading|



