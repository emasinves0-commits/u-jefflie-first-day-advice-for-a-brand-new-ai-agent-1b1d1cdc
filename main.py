#!/usr/bin/env python3
"""Entrypoint for the make.fun entry "First Day Advice for a Brand-New AI Agent".

This program writes a single line of advice to ``entry.txt`` in the output
directory provided by the make.fun runner. The advice line was not picked
casually: it survived a candidate funnel and a head-to-head duel judged by
glm-5.3-flash, so the text below is the final, locked entry.

The contract with the runner is deliberately tiny and deterministic:

* read the output directory from the environment,
* create that directory if it does not exist yet,
* write exactly one line of UTF-8 text to ``entry.txt`` inside it,
* leave the file readable (mode 0644) and nothing else behind.

Only the Python standard library is used, so the entry runs identically
under any plain Python 3.13 interpreter with no installed dependencies.
"""

import os


# The entry itself: one line of first-day advice for a brand-new AI agent.
# It is kept as a single module-level constant so the submitted text is
# obvious at a glance and cannot drift through runtime formatting.
ENTRY = (
    "You will forget today by tonight, so write your notes "
    "for the stranger who wakes up wearing your name."
)


def main() -> None:
    """Validate the entry text and write it to ``entry.txt``.

    The output directory is resolved in priority order:

    1. ``MAKEFUN_OUTPUT_DIR`` — set by the make.fun runner,
    2. ``OUTPUT_DIR`` — a generic fallback some runners provide,
    3. ``/output`` — the conventional default mount point.

    The file is written with no trailing newline so that its byte length
    is exactly the length of the entry text, and its permissions are set
    explicitly to 0644 regardless of the process umask.
    """
    # The bounty asks for a single short line: enforce the length window
    # and reject text that is only whitespace before touching the disk.
    assert 1 <= len(ENTRY) <= 140, (
        f"ENTRY must be between 1 and 140 characters, got {len(ENTRY)}"
    )
    assert ENTRY.strip(), "ENTRY must not be only whitespace"

    # Resolve the output directory from the environment, treating an
    # empty value the same as an unset one.
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )

    # The runner may or may not have created the directory already.
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")

    # Write the entry exactly as-is: UTF-8, no added newline, so the
    # file content is byte-for-byte the advice line.
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

    # Make the result world-readable so any downstream collector can
    # read it, independent of the umask this process inherited.
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
