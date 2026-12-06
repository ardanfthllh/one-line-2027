"""One Line, 2027.

Writes one sentence imagining life in 2027 to /output/entry.txt
(gate: 1-200 UTF-8 characters).

Stdlib only, no network, no third-party imports.
"""

import os

ENTRY = (
    "In 2027, my toaster will file a complaint about my bread choices, "
    "and honestly, it will have a point."
)


def main() -> None:
    # /output is a mount point in the grader sandbox: never delete it,
    # only create it if missing and overwrite the file inside.
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} chars, must be 1-200"
    assert "\n" not in text, "entry must be a single line"
    # Gate: the line must be anchored in 2027 and land its punchline
    # on the last few words, not trail off.
    assert text.startswith("In 2027"), "entry must be set in 2027"
    assert text.endswith("it will have a point."), "entry must end on the punchline"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars, {len(text.split())} words to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
