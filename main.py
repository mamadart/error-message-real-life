"""Emit the real-life error message for the make.fun bounty.

entry.txt beside this file holds one sentence of at most 25 words, an
error code plus the human problem it describes. The script counts the
words and the sentence-ending stops before writing, so a draft that
drifted into two sentences or past the word cap never reaches the judge.
"""

import os
from pathlib import Path

WORD_CAP = 25


def fetch_message() -> str:
    text = (Path(__file__).resolve().parent / "entry.txt").read_text(
        encoding="utf-8"
    ).strip()
    if not text:
        raise SystemExit("entry.txt has no error message in it")
    if len(text.split()) > WORD_CAP:
        raise SystemExit("error message is over 25 words")
    if text.count(".") != 1:
        raise SystemExit("error message must be exactly one sentence")
    if "ERR_" not in text:
        raise SystemExit("error message needs a realistic error code")
    return text


def deliver(message: str) -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(message + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver(fetch_message())
