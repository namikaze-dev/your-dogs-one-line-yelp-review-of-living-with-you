"""Your Dog's One-Line Yelp Review of Living With You.

Revised after mock-judging the draft: the first version's couch and
belly rubs were stock dog material. The final line keeps the three
Yelp beats -- star rating, complaints, reason to return -- but
swaps in details only this dog would know: one squeaky duck,
unlimited floor crumbs, surprise baths, a vacuum at dawn, and an
owner who shares his fries and cries into the dog's fur. The
"Would I return? I live here" turn is the punchline, and the fries
and crying land the affection after it.
"""

import os

ENTRY = (
    "★★★☆☆ Amenities: one squeaky duck, unlimited floor crumbs. "
    "Complaints: surprise baths, vacuum at dawn. Would I return? "
    "I live here — and he shares his fries and cries into my fur."
)

MIN_CHARS = 1
MAX_CHARS = 199


def write_entry():
    """Validate the entry against the gate and write it to /output/entry.txt."""
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(ENTRY)} chars, outside gate {MIN_CHARS}-{MAX_CHARS}"
        )
    if not ENTRY.strip():
        raise ValueError("entry is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    write_entry()
