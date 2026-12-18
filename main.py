"""Cat resignation, rebuild mechanism.

Incumbent filed overtime and hostile-doorplace and
landed 1071 of 4150: cute, expected, median.
This one escalates: the performance review named
the zoomies, so the cat retained the red dot as
counsel. Accusation plus absurd legal threat.
"""

import os

TEXT = (
    "I resign because you called my 3 a.m. hallway sprint 'zoomies' "
    "in my performance review, and I have retained the red dot as counsel."
)


def main() -> None:
    """Emit the gated resignation line."""
    assert 1 <= len(TEXT) <= 200 and len(TEXT.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
