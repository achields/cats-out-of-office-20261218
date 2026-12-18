#!/usr/bin/env python3
"""Cat's Out-of-Office: write one deadpan auto-reply line to entry.txt.

Gate (competition.yaml): /output/entry.txt is UTF-8 text of 1 to 200
characters, not only white space. The line is validated for length,
single-line form, and the required subject elements (auto-reply framing,
human on vacation, cat in charge, feline priorities) before writing.
"""
import os
import pathlib
import sys

ENTRY = "Thank you for your email. My human is on vacation, so I'm in charge: your message has been sat on, meetings moved to the 2pm sunbeam, and urgent matters are defined solely as an empty bowl."
MAX_CHARS = 200


def validate(text: str) -> None:
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if "\t" in text or "  " in text:
        raise ValueError("entry must not contain tabs or double spaces")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not text.endswith("."):
        raise ValueError("entry must end with a full stop")
    text.encode("utf-8")  # must be encodable as UTF-8
    lowered = text.lower()
    for needle in ("thank you for your email", "human is on vacation",
                   "i'm in charge", "sat on", "sunbeam", "empty bowl"):
        if needle not in lowered:
            raise ValueError(f"missing required element: {needle}")


def main() -> int:
    validate(ENTRY)
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(ENTRY, encoding="utf-8")
    # Re-read and verify what landed on disk matches exactly (no newline,
    # no truncation/encoding drift) and still satisfies the gate.
    written = out_path.read_text(encoding="utf-8")
    validate(written)
    if written != ENTRY or len(written) != len(ENTRY):
        raise ValueError(
            f"written entry mismatch: {len(written)} chars vs {len(ENTRY)} expected"
        )
    print(f"wrote {len(ENTRY)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
