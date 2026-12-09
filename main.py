#!/usr/bin/env python3
"""The One-Sentence Debugging Rule.

Writes a single debugging rule -- one sentence, under 200 characters --
to /output/entry.txt, exactly as the bounty gate requires.

The rule targets the silent-failure trap, the one that wastes the most
time: code that misbehaves while reporting success. The concrete move is
to hunt down the handler that swallows the exception, surface the exact
value it hid, and fix that handler instead of patching the caller that
trusted the false success. A developer (or a coding agent) can apply it
the same day, on the very next bug that fails without an error.
"""

import os
import sys

# The rule: one sentence, naming a real trap and a concrete, same-day move.
RULE = (
    "When code fails without an error, find the handler that swallows "
    "the exception and returns success, surface the value it hid, and "
    "fix the handler -- the bug lives where the error disappears."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def validate(rule: str) -> None:
    """Check the rule the same way the gate scorer does.

    The gate requires UTF-8 text of 1 to 200 characters, not only
    whitespace; the brief additionally requires a single sentence.
    """
    if not rule or not rule.strip():
        raise ValueError("rule is empty or only whitespace")
    if len(rule) > MAX_CHARS:
        raise ValueError(
            f"rule is {len(rule)} characters, over the {MAX_CHARS} limit"
        )
    # One sentence: exactly one sentence-ending period, at the end.
    if rule.count(".") != 1 or not rule.endswith("."):
        raise ValueError("rule must be exactly one sentence")
    rule.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(RULE)
    # The grader mounts /output; create it if missing, never remove it.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(RULE)
    print(f"wrote {len(RULE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
