"""Worst excuse for replying "k" to a three-paragraph message.

Pure stdlib. Writes one single-line excuse (1-280 chars) to
/output/entry.txt, exactly as the make.fun grader expects.
"""

import os

EXCUSE = (
    "Sorry \u2014 I read all three paragraphs twice, felt every word, "
    "then my thumb filed the world's shortest tax return: k."
)


def main() -> None:
    text = EXCUSE.strip()
    if text != EXCUSE:
        raise SystemExit("excuse must not have leading/trailing whitespace")
    if not text:
        raise SystemExit("excuse is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("excuse must be a single line")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"excuse is {len(text)} chars, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
