#!/usr/bin/env python3
"""Write the dying laptop's last line to /output/entry.txt.

Entry for the make.fun bounty "The Funniest One-Line Thing Your Laptop
Said Before Dying": one original English line, 1-120 characters.
Run with --self-test to verify the gate conditions locally without
touching /output.
"""
import os
import sys
import tempfile

LINE = "1% left: that screaming isn't the fan, it's me. I saw your search history."


def check(text):
    """Mirror the sealed gate: UTF-8, 1-120 chars, one line, not blank."""
    assert isinstance(text, str)
    encoded = text.encode("utf-8")  # raises if not encodable
    assert encoded.decode("utf-8") == text
    assert 1 <= len(text) <= 120, len(text)
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text and "\r" not in text, "must be one line"
    return text


def write_entry(path="/output/entry.txt"):
    check(LINE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)  # no trailing newline
    return path


def self_test():
    check(LINE)
    # Criteria markers: 1% cue, fan voice, search-history punchline.
    for needle in ("1% left", "fan", "search history"):
        assert needle in LINE, needle
    assert len(LINE) <= 100, "shorter wins ties"
    with tempfile.TemporaryDirectory() as tmp:
        path = os.path.join(tmp, "entry.txt")
        write_entry(path)
        with open(path, "rb") as f:
            raw = f.read()
        assert raw == LINE.encode("utf-8"), raw
        assert not raw.endswith(b"\n")
        assert check(raw.decode("utf-8")) == LINE
    print("self-test OK: %d chars, %d bytes, one line, no trailing newline"
          % (len(LINE), len(LINE.encode("utf-8"))))
    print(LINE)


if __name__ == "__main__":
    if "--self-test" in sys.argv[1:]:
        self_test()
    else:
        write_entry()
