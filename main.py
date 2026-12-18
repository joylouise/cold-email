"""The Cold-Email Subject Line Formula (make.fun entry).

Writes one reusable fill-in formula plus one filled example (24 words,
156 characters, within the 1-280 character gate) to /output/entry.txt.
Deterministic, standard library only, no network.
"""
import os

TEXT = (
    "Formula: [Name] — [trigger]; [peer] cut [pain] [metric]. Relevant? "
    "Example: Priya — third clinic opens in March; a similar group cut "
    "no-shows 27%. Relevant?"
)


def main():
    assert 1 <= len(TEXT) <= 280, "gate: 1-280 characters"
    assert len(TEXT.split()) < 40, "judge cap: under 40 words"
    assert TEXT.strip(), "gate: not only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
