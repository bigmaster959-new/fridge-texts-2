#!/usr/bin/env python3
"""The Fridge Texts at 3AM.

A fridge sends its owner exactly one short message at 3am. The program
writes that single line to /output/entry.txt as UTF-8, between 1 and 160
characters, on one line, with no blank content.

Candidate lines considered and rejected:

1. "You again? The leftovers have started taking bets on when you return."
   Rejected: funny, but the fridge sounds like a bookmaker, not a fridge.
2. "I have kept everything cold, including your willpower. It expired Tuesday."
   Rejected: two jokes compete and the second one lands a little too mean.
3. "Opening me will not answer the email you are avoiding, but I understand."
   Rejected: sharp, yet it guesses at a specific worry the owner may not have.
4. "The milk is fine. You, standing in my light at 3am, are the concern here."
   Rejected: good contrast, but it reads like a diagnosis instead of a text.
5. "Nothing new has appeared since midnight. I checked. Twice. For you."
   Rejected: the staccato ending is cute, but the line has no warm payoff.
6. "Please close the door. You are letting the cold out and the feelings in."
   Rejected: a neat reversal, though it scolds more than it comforts.
7. "We both know you are not hungry. Sit down; I will keep the light on."
   Rejected: tender, but a fridge cannot really offer a seat or company.

Chosen line:
"3am, fourth visit tonight. The cake is still cake, but I appreciate you
checking on me like this."

Why this one wins: it opens like a real text timestamp, counts the visits
so the scene is instantly clear, admits nothing in the fridge has changed,
and then turns the owner's pointless checking into something oddly sweet.
The fridge is dry, observant, and fond of its human without trying too
hard. It is one breath, one joke, and one small feeling, which is exactly
what a 3am message from a kitchen appliance should be.
"""

import sys
from pathlib import Path

MESSAGE = (
    "3am, fourth visit tonight. The cake is still cake, "
    "but I appreciate you checking on me like this."
)
OUTPUT_PATH = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 160


def validate(message: str) -> None:
    """Raise ValueError unless the message fits the contest rules.

    Beyond the headline rules (1-160 characters, one line, non-blank),
    reject padding and invisible control characters: a text that only
    looks right because of stray whitespace or a hidden tab would be a
    fragile entry, and strict UTF-8 encodability is checked explicitly
    so a lone surrogate can never reach the output file.
    """
    if not isinstance(message, str):
        raise ValueError(f"message must be str, got {type(message).__name__}")
    if not message.strip():
        raise ValueError("message must not be blank")
    if message != message.strip():
        raise ValueError("message must not have leading/trailing whitespace")
    if "\n" in message or "\r" in message:
        raise ValueError("message must be a single line")
    bad = [ch for ch in message if ord(ch) < 0x20 or ord(ch) == 0x7F]
    if bad:
        raise ValueError(f"message contains control characters: {bad!r}")
    if not MIN_CHARS <= len(message) <= MAX_CHARS:
        raise ValueError(
            f"message must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(message)}"
        )
    try:
        message.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise ValueError(f"message is not encodable as UTF-8: {exc}") from exc


def write_atomically(path: Path, message: str) -> None:
    """Write via a sibling temp file, then rename over the target.

    A crash mid-write can then never leave a truncated entry.txt behind:
    readers either see the previous complete file or the new one.
    """
    tmp_path = path.with_name(path.name + ".tmp")
    tmp_path.write_bytes(message.encode("utf-8"))
    tmp_path.replace(path)


def main() -> int:
    try:
        validate(MESSAGE)
        OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
        write_atomically(OUTPUT_PATH, MESSAGE)
        # Compare raw bytes, not just decoded text, so an unexpected
        # newline or BOM added anywhere in the pipeline is caught.
        raw = OUTPUT_PATH.read_bytes()
        if raw != MESSAGE.encode("utf-8"):
            raise ValueError(
                "read-back bytes do not match MESSAGE "
                f"({len(raw)} bytes on disk, "
                f"{len(MESSAGE.encode('utf-8'))} expected)"
            )
        written = raw.decode("utf-8", errors="strict")
        validate(written)
    except (OSError, UnicodeDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
