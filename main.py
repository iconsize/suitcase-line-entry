# The suitcase speaks after the trip, still by the door.
# Three outfits, two days, zero unpacking.
import os
from pathlib import Path

# One line in the suitcase's voice, 122 of 160 characters.
TEXT = (
    "You packed three outfits for two days, sat on me at the "
    "airport, and still left me unopened by the door like I "
    "chose this."
)


def deliver() -> Path:
    # OUTPUT_DIR lets a local test redirect the suitcase elsewhere.
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    # Returning the path makes the __main__ printout useful in logs.
    return target


if __name__ == "__main__":
    # Deliver the suitcase's line and say where it landed.
    print(deliver())
