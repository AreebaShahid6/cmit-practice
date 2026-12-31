import pandas as pd

from clean import clean, clean_date, clean_text


def test_date_month_and_day_order():
    assert clean_date("Tue Oct 03 22:10:47 +0000 2017") == "2017-10-03"


def test_bad_date_is_blank():
    assert clean_date("not a date") == ""


def test_private_data_hidden():
    out = clean_text("@shop mail a@b.com or call +92 300 0000001")
    assert out == "@user mail [EMAIL] or call [PHONE]"


def test_links_hidden():
    assert clean_text("see https://t.co/abc now") == "see [URL] now"


def test_spaces_and_html():
    assert clean_text("  fish &amp;   chips\n ") == "fish & chips"


def test_only_customer_messages_and_no_duplicates():
    row = {"tweet_id": 1, "author_id": "1", "inbound": True,
           "created_at": "Tue Oct 31 22:10:47 +0000 2017", "text": "hi"}
    reply = {**row, "tweet_id": 2, "inbound": False, "text": "hello"}
    out = clean(pd.DataFrame([row, row, reply]))
    assert len(out) == 1
    assert "author_id" not in out
