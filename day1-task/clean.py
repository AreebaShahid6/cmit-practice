import html
import re
import sys
from datetime import datetime
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
URL = re.compile(r"https?://\S+")
MENTION = re.compile(r"(?<!\w)@\w+")
PHONE = re.compile(r"(?<!\w)\+?\(?\d[\d\s().-]{7,}\d(?!\w)")


def clean_date(value):
    """'Tue Oct 31 22:10:47 +0000 2017' -> '2017-10-31'. Bad dates become blank."""
    try:
        parsed = datetime.strptime(str(value).strip(), "%a %b %d %H:%M:%S %z %Y")
    except ValueError:
        return ""
    return parsed.strftime("%Y-%m-%d")


def clean_text(text):
    text = html.unescape(str(text))  # &amp; -> &
    text = EMAIL.sub("[EMAIL]", text)
    text = URL.sub("[URL]", text)  # my own rule: hide links
    text = MENTION.sub("@user", text)
    text = PHONE.sub("[PHONE]", text)
    return " ".join(text.split())


def clean(df):
    # keep only messages written by customers
    df = df[df["inbound"].astype(str).str.lower() == "true"]
    df = df.dropna(subset=["text"]).drop_duplicates(subset=["tweet_id"])
    out = pd.DataFrame(
        {
            "tweet_id": df["tweet_id"],
            "date": df["created_at"].map(clean_date),
            "message": df["text"].map(clean_text),
        }
    )
    out = out[out["message"] != ""]
    return out.drop_duplicates(subset=["message"])


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "sample.csv"
    source = ROOT / "data" / name
    if not source.exists():
        sys.exit(f"File not found: {source}")
    target = ROOT / ("clean.csv" if name == "sample.csv" else "clean_full.csv")
    # the big file is limited to 100,000 rows so it runs quickly
    raw = pd.read_csv(source, nrows=100_000)
    result = clean(raw)
    result.to_csv(target, index=False, encoding="utf-8-sig")
    print(f"Rows read: {len(raw)}  Rows after cleaning: {len(result)}")
    print(f"Saved: {target}")