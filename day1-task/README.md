# Day 1: Setup and first clean dataset

Cleans a file of customer messages and hides private data.

## Result
- 93 rows read, 49 rows kept
- 6 tests pass
- Own cleaning rule: links are replaced with `[URL]`
- The date test failed when day and month were swapped, and passed after the fix

## Files
- `faults.py`: lists the faults in the data
- `clean.py`: cleans the data and saves `clean.csv`
- `test_clean.py`: tests for the cleaning rules
- `setup_check.py`: checks the Python setup
- `day1.md`: notes
- `recovery-log.md`: recovery log
- `screenshots/`: setup check, Kaggle GPU and test results

## How to run (Windows PowerShell)

The input data is not included. Put `sample.csv` in the `data` folder first.

    python -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -r requirements.txt
    .\.venv\Scripts\python.exe setup_check.py
    .\.venv\Scripts\python.exe faults.py
    .\.venv\Scripts\python.exe clean.py
    .\.venv\Scripts\python.exe -m pytest -v