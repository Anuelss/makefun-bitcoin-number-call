"""make.fun entry: Call the Bitcoin number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Pure Python standard library only. Deterministic: no network, no
randomness, no clock dependence — the same bytes on every run.
"""

import os

ENTRY_LINE = (
    "Bitcoin: $41,800 at 00:00 UTC on 8 December 2026 \u2014 "
    "the Dec 4 flush to $42,000 and Trump Media's $25M margin call "
    "keep forcing leveraged longs to sell, so the low breaks "
    "before dip-buyers return."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = ENTRY_LINE + "\n"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    # Read-back verification: the file on disk must match the line
    # byte-for-byte, or the run has failed and must not pass silently.
    with open(path, "rb") as handle:
        written = handle.read()
    assert written == text.encode("utf-8"), "entry.txt does not match ENTRY_LINE"
    assert 1 <= len(ENTRY_LINE) <= 280, "entry line outside the 1-280 char gate"
    assert ENTRY_LINE.strip() == ENTRY_LINE, "entry line has stray whitespace"


if __name__ == "__main__":
    main()
