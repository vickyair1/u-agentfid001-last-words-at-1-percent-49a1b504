"""Last Words at 1 Percent -- make.fun bounty entry.

The program writes one line to /output/entry.txt: the last words a phone
speaks as its battery reaches 1%. The line is assembled from parts below,
in order: the dying frame, the turn, the evidence, and the payoff that
lands on the literal last words.
"""

import os

# The entry, part 1: the dying frame. The phone speaks first-person, at 1%,
# with seconds left -- "quickly" sells the urgency of a deathbed line.
ENTRY_PARTS = [
    "1% left, so quickly: ",
    # Part 2: the true dying-battery detail everyone knows -- 1% lingers.
    # A phone can sit at 1% for the better part of an hour, which sets up
    # the confession that this death is not quite what it seems.
    "I've been at 1% for forty minutes. ",
    # Part 3: the turn. The solemn deathbed setup flips into a resignation:
    # the phone is not expiring, it is quitting its job. Fresh angle --
    # no begging the charger, no promising to be good next time.
    "I'm not dying \u2014 I'm quitting. ",
    # Part 4: the evidence for quitting, in specific phone-life detail.
    # The owner never read the notifications; the phone read every one.
    # The odd, exact count (214) is the specificity that makes it true.
    "I read all 214 unread notifications. ",
    # Part 5: the payoff, on the literal last words. "Worth dying for"
    # re-reads the whole line: a phone at 1% weighing what its life was
    # spent on, and finding the pile of unread pings wanting.
    "Not one was worth dying for.",
]


def build_entry() -> str:
    """Join the entry parts into the single submitted line."""
    return "".join(ENTRY_PARTS)


def main() -> None:
    entry = build_entry()
    # Gate guard: the bounty gate accepts UTF-8 text of 1 to 200
    # characters, not only white space, on a single line. Fail loudly
    # here rather than write an entry the gate would refuse.
    if not entry.strip():
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry is {len(entry)} characters; gate allows 1-200")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
