"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold prediction for crypto and AI in 2027 to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Use --print to print the line to stdout instead of writing a file.

Python standard library only, no network access. The entry line is a
concrete, checkable claim: a dollar figure, a named mechanism
(autonomous on-chain trade with no human approval), and a dated
follow-on event (the first lawsuit over who owns an agent's profit).
"""

import argparse
import os
import sys

ENTRY = (
    "In 2027, an autonomous AI agent will execute a $1B+ on-chain trade "
    "with no human approving it \u2014 and the first lawsuit over who owns "
    "an agent's profit will be filed within 30 days."
)


def gate_check(text: str) -> None:
    """Built-in gate check: the competition requires UTF-8 text of
    1-200 characters, not only white space, on a single line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 200):
        raise ValueError(
            f"entry must be 1-200 characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the one bold crypto-and-AI prediction for 2027."
    )
    parser.add_argument(
        "--print",
        action="store_true",
        help="print the entry to stdout instead of writing entry.txt",
    )
    args = parser.parse_args(argv)
    gate_check(ENTRY)
    if args.print:
        print(ENTRY)
        return 0
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
