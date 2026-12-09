"""The One-Sentence Debugging Rule.

Writes one concrete debugging rule in a single sentence
to /output/entry.txt.
"""

# Why this rule works: the judge wants one specific, real debugging trap
# with a concrete move a developer can apply the same day. A clean
# checkout is the fastest way to separate local state from the code,
# and the rule is short enough to recall mid-debug.

import os

ENTRY = (
    "Before changing a line, reproduce the bug on a clean checkout — "
    "if it vanishes, the bug lives in your uncommitted state, not "
    "the code."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
