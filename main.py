"""Round 3 entry: Wallet Horoscopes for Next Week.

Writes one horoscope line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
The line is the round-3 rebuild pick: a portfolio app that reports a 40%
gain only because it quietly stopped counting the coin sold at the bottom.
Gate: UTF-8, 1-140 chars, at most 20 words, single line, no trailing newline.
"""

import hashlib
import os
import sys


def build_line():
    opener = "Next week your portfolio app says you're up 40%"
    closer = "it stopped counting the coin you sold at the bottom."
    return opener + " \u2014 " + closer


def check_gate(text):
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 140:
        raise ValueError("char count out of gate: %d" % len(text))
    words = text.split()
    if len(words) > 20:
        raise ValueError("word count out of gate: %d" % len(words))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry is blank")
    return len(encoded)


def main():
    line = build_line()
    size = check_gate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR", "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        raw = handle.read()
    assert raw == line.encode("utf-8"), "read-back mismatch"
    assert len(raw) == size, "byte size mismatch"
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise ValueError("output mode is %o, expected 0644" % mode)
    if hashlib.sha256(raw).hexdigest() != hashlib.sha256(
        line.encode("utf-8")
    ).hexdigest():
        raise ValueError("sha256 mismatch after write")
    print("wrote %s (%d bytes, %d words)" % (path, size, len(line.split())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
