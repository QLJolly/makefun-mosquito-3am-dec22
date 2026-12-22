#!/usr/bin/env python3
"""One smug line from the mosquito that found you at 3 a.m.

The entry is a single English line of at most 100 characters. It must
name three concrete things at once: the small-hours time, a specific
spot in the room, and the exact body part being bitten. A few original
drafts are screened below; only drafts that pass every check (length,
single line, all three required details, no stock phrases) can win,
and the winner is picked by specificity and punch rather than by hand.
The chosen line is written to /output/entry.txt and printed.
"""

import re
from dataclasses import dataclass
from pathlib import Path

LIMIT = 100          # hard character cap set by the bounty
TARGET_MIN = 70      # use most of the budget, but never crowd the cap
TARGET_MAX = 98
OUTPUT_PATH = Path("/output/entry.txt")

# A clock time in the 3 a.m. hour, e.g. "3:22 a.m."
TIME_PATTERN = re.compile(r"\b3:\d{2} a\.m\.")

# Concrete places in a bedroom a mosquito might plausibly wait.
ROOM_SPOTS = (
    "lampshade rim",
    "curtain hem",
    "pillow's cold side",
    "headboard crack",
    "bedside lamp",
)

# Exact, slightly unguarded body parts worth bragging about.
BODY_SPOTS = ("earlobe", "ankle", "thumb", "wrist", "elbow")

# Stock mosquito jokes that would make the line feel templated.
CLICHES = ("sweet dreams", "sleep tight", "dinner is served", "bon appetit")


@dataclass(frozen=True)
class Draft:
    """One candidate line plus the author's ratings for it."""

    text: str
    specificity: int  # how concrete the time / place / body part feel
    punch: int        # how well the joke lands in one breath


DRAFTS = (
    Draft(
        "3:14 a.m., parked on your pillow's cold side — "
        "the ankle under the blanket looked lonely.",
        specificity=4,
        punch=3,
    ),
    Draft(
        "3:03 a.m., hovering by the curtain hem: "
        "your left thumb was the only doorbell that worked.",
        specificity=4,
        punch=4,
    ),
    Draft(
        "3:22 a.m., perched on the lampshade rim: "
        "your earlobe left its porch light on, so I knocked twice.",
        specificity=5,
        punch=5,
    ),
)


def problems(text: str) -> list[str]:
    """Return every rule the candidate breaks (empty list means valid)."""
    found = []
    if "\n" in text or "\r" in text:
        found.append("must be exactly one line")
    if not TARGET_MIN <= len(text) <= TARGET_MAX:
        found.append(f"length {len(text)} outside {TARGET_MIN}-{TARGET_MAX}")
    if len(text) > LIMIT:
        found.append(f"length {len(text)} exceeds the {LIMIT}-character cap")
    if not TIME_PATTERN.search(text):
        found.append("missing a 3 a.m. clock time")
    if not any(spot in text for spot in ROOM_SPOTS):
        found.append("missing a specific spot in the room")
    if not any(part in text for part in BODY_SPOTS):
        found.append("missing a specific body part")
    lowered = text.lower()
    for phrase in CLICHES:
        if phrase in lowered:
            found.append(f"contains the cliche {phrase!r}")
    return found


def score(draft: Draft) -> float:
    """Rank a valid draft: voice first, then comfortable use of budget."""
    length_bonus = 1.0 - abs(len(draft.text) - 92) / 100.0
    return draft.specificity * 2 + draft.punch * 2 + length_bonus


def choose_line(drafts: tuple[Draft, ...]) -> str:
    """Pick the best draft that passes every check, or fail loudly."""
    valid = [draft for draft in drafts if not problems(draft.text)]
    assert valid, "no draft passed the entry checks"
    return max(valid, key=score).text


def main() -> None:
    line = choose_line(DRAFTS)
    assert len(line) <= LIMIT, f"entry is {len(line)} chars, cap is {LIMIT}"
    assert "\n" not in line, "entry must be a single line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
