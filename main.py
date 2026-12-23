#!/usr/bin/env python3
"""Write the suitcase's one line to /output/entry.txt.

The suitcase's whole grievance in one breath: sat on to force
23 kilos shut, dragged across two airport floors, then left unopened
by the door for nine days — the laundry is fermenting. The eight
candidates, their scores, and the revision are in CANDIDATES.md.
"""

import os

MESSAGE = (
    "You sat on me to force 23 kilos shut, dragged me across two "
    "airport floors, then left me unopened by the door for nine "
    "days — the laundry is fermenting."
)


def main() -> None:
    # Revised after the local run: pin the exact measured length (152)
    # so any later wording drift fails loudly instead of silently.
    assert len(MESSAGE) == 152, "line drifted from the picked wording"
    assert 1 <= len(MESSAGE) <= 160, "line must fit the 1-160 character gate"
    assert "\n" not in MESSAGE, "line must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
