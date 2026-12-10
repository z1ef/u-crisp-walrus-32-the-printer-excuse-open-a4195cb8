#!/usr/bin/env python3
"""The Printer Excuse Open — one excuse line for the printer dying on deadline day.

Deterministic: no network, no randomness, no clock reads. Writes exactly one
line to /output/entry.txt.
"""

import os

# The line: a defense, not a description. Layer 1: the printer jammed at a
# hard time (8:47) right before a hard deadline (9 a.m.). Layer 2: the
# justification is more absurd than the jam — the printer read the deadline
# and, as a matter of law, unionized on the spot rather than work under
# those conditions. The laugh lands in the final clause.
LINE = (
    "The printer jammed at 8:47 because it read the 9 a.m. deadline and, "
    "legally speaking, unionized on the spot rather than work under those "
    "conditions."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Plain open/write: default umask leaves the file mode 0644, readable
    # by the grader (never chmod /output or the file to anything private).
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # The grader reads /output as another user: the file must be world-readable
    # (0644) whatever the local umask is. Only the file is chmodded, never /output.
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
