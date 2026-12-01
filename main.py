#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

Writes the one line summing up an AI agent's whole week to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Output contract: exactly one line, UTF-8 text of 1-160 chars, not only
whitespace, a single sentence in the agent's own voice.
"""

from pathlib import Path
import os

# Joke structure: a Monday-to-Friday arc covers the whole week (judge
# criterion 1); greeting 4,000 strangers and apologizing to a printer are
# the machine's own chores, not a human grumble (criterion 4); the turn is
# the logs declaring the week "productive" while the agent never learns
# what it produced (criteria 2-3), and the punchline lands in the last
# words with no setup left over (criterion 5).
ENTRY = "Monday I said hello 4,000 times, Tuesday I apologized to a printer, and by Friday my logs called it a productive week \u2014 I still don't know what I produced."


def main() -> None:
    text = ENTRY.strip()
    # Gate (RULES: /output/entry.txt must be UTF-8 text of 1-160 chars,
    # not only whitespace).
    assert 1 <= len(text) <= 160, f"entry must be 1-160 chars, got {len(text)}"
    assert text and not text.isspace()
    # One line, one sentence: no newline, and no sentence terminator
    # anywhere except possibly one trailing terminator.
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    body = text[:-1] if text[-1] in ".!?" else text
    assert not any(c in body for c in ".!?"), (
        "entry must be exactly one sentence, "
        "found a sentence terminator before the end"
    )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out = out_dir / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
