"""Paw-typed correspondence, lightly chewed around the edges."""

from pathlib import Path

DOGS_ULTIMATUM = "hi. u left. i sat by door. i ate ur sock as a hostage. come home and we negotiate with cheese."
BUBBLE_LIMIT = 160


def send_from_the_doorway() -> int:
    length = len(DOGS_ULTIMATUM)
    if not 1 <= length <= BUBBLE_LIMIT:
        raise RuntimeError(f"dog text is {length} chars; limit is {BUBBLE_LIMIT}")
    if DOGS_ULTIMATUM != DOGS_ULTIMATUM.lower() or "cheese" not in DOGS_ULTIMATUM:
        raise RuntimeError("dog voice must stay lowercase and keep cheese on the table")
    sink = Path("/output/entry.txt")
    sink.parent.mkdir(parents=True, exist_ok=True)
    sink.write_bytes((DOGS_ULTIMATUM + "\n").encode("utf-8"))
    print(DOGS_ULTIMATUM)
    return length


if __name__ == "__main__":
    send_from_the_doorway()
