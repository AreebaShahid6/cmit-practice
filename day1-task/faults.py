import sys

import pandas as pd

from clean import EMAIL, MENTION, PHONE, ROOT, URL

name = sys.argv[1] if len(sys.argv) > 1 else "sample.csv"
df = pd.read_csv(ROOT / "data" / name, nrows=100_000)
text = df["text"].fillna("")
print("Columns:", list(df.columns))
print("Rows:", len(df))
print("Empty messages:", int(df["text"].isna().sum()))
print("Duplicate rows:", int(df.duplicated().sum()))
print("Repeated message text:", int(df["text"].duplicated().sum()))
print("Company replies (not customer messages):", int((df["inbound"].astype(str).str.lower() != "true").sum()))
for label, pattern in [("emails", EMAIL), ("phone-like numbers", PHONE), ("links", URL), ("@mentions", MENTION)]:
    print(f"Messages with {label}:", int(text.str.contains(pattern).sum()))
print("Messages with HTML codes:", int(text.str.contains(r"&\w+;").sum()))
print("Messages with line breaks or double spaces:", int(text.str.contains(r"\n|  ").sum()))
print("Date example:", df["created_at"].iloc[0])
