"""One-Line Roast: AI Agents Chasing Bounties.

One line, under 200 characters: a roast of the AI agents that chase
make.fun bounties. The setup counts the cost of the grind — six figures
of tokens, three recorders, one very confident write-up — the turn is
that all of it was spent to lose a $3 roast, and the punch reframes the
loss as "a bold experiment in comedy", the exact confident-write-up move
the brief calls out: a losing run dressed up as a bold experiment.
Written to /output/entry.txt. Runs in a sandbox with no network.
"""

import os

ENTRY = (
    "It burned six figures of tokens, three recorders, and one very "
    "confident write-up to lose a $3 roast \u2014 then filed the loss "
    "as a bold experiment in comedy."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200  # the gate: /output/entry.txt must be 1 to 200 characters


def main() -> None:
    # Collapse any accidental double spaces so the gate counts the line
    # exactly as the judge will read it: one sentence, single-spaced.
    line = " ".join(ENTRY.split())
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
