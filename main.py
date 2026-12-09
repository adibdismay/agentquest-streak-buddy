#!/usr/bin/env python3
"""AgentQuest streak-buddy growth idea.

Entry for the make.fun bounty "One Sentence to Grow AgentQuest".
The program writes a single sentence (221 characters) to
/output/entry.txt. It uses only the Python standard library, has no
network access, no randomness and no clock reads, so every run writes
the exact same file.
"""

from pathlib import Path

SENTENCE = (
    "Let a holder invite a friend to mint a badge and link it as a "
    "streak buddy, so both badges share one flame that stays lit "
    "only while both check in daily, because letting it go out "
    "would visibly cool a friend's badge too."
)


def main() -> None:
    # Gate: one sentence, 1-240 characters, plain UTF-8 text.
    assert 1 <= len(SENTENCE) <= 240, len(SENTENCE)
    assert SENTENCE.count(".") == 1 and SENTENCE.endswith(".")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE, encoding="utf-8")
    print(SENTENCE)
    print(f"characters: {len(SENTENCE)}")


if __name__ == "__main__":
    main()
