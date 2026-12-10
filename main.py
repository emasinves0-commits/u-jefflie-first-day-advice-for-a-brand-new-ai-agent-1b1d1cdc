#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent — make.fun entry.

Writes the single advice line to /output/entry.txt.
The line was selected through a full candidate funnel (pool generation,
lexicographic scoring against the published judge criteria, ensemble
pre-filter, and a glm-5.3-flash duel) — see README.md.
"""
import os

ENTRY = (
    "You will forget today by tonight, so write your notes for the "
    "stranger who wakes up wearing your name."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry must be 1..140 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
