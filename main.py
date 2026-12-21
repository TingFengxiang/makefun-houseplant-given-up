"""One Line From a Houseplant That Has Given Up: judged line.

The plant has stopped begging for water and moved straight to
estate planning. It has written a will, chosen the fern as heir,
and left it the good sunlight, which makes the neglect sound like
a settled family matter rather than one last cry for help.
"""

import os

FAREWELL = (
    "Water me or don't; I've already written my will, and the fern "
    "gets the good sunlight."
)
TARGET = "/output/entry.txt"


def emit() -> None:
    """Create the output folder if needed and store the line there."""
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(FAREWELL + "\n")


if __name__ == "__main__":
    emit()
