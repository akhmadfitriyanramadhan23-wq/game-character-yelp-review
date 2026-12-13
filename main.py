#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

The reviewer here is not the player. It is the poor avatar who has
been steered into the same pit forty-seven times, whose backpack is
bursting with potions saved for a later that never arrives, and who
watched his own mother's death cutscene get skipped like an ad.

Two stars, not one: he does keep coming back. He just keeps leaving
mid-boss-fight to microwave ramen, which is how a hero becomes a
screensaver with a health bar.
"""

import os

# The pit gets a mention first because, honestly, the pit has earned it.
PIT_DEATHS = 47

# Three hundred and twelve potions. None of them opened. All of them
# reserved for an emergency apparently worse than death itself.
HOARDED_POTIONS = 312

# The review is a single line, exactly as a Yelp review should be:
# star rating up front, grievances in the middle, verdict at the end.
# Note the escalation: incompetence, hoarding, emotional neglect, ramen.
ENTRY = (
    "★★☆☆☆ He died to the same pit 47 times, hoards 312 potions "
    "'for later,' skipped my mother's death cutscene, then AFK'd "
    "mid-boss-fight to microwave ramen. I am not a hero. "
    "I am his screensaver."
)


def output_path():
    """Prefer the harness output directory when it exists."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return "entry.txt"


def write_entry(path, text):
    """Write the one-line review, with a trailing newline for POSIX."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")


def main():
    """Emit the character's review to disk and to stdout."""
    # Sanity: the numbers in the prose match the constants above, so
    # the complaint stays internally consistent if anyone audits it.
    assert str(PIT_DEATHS) in ENTRY
    assert str(HOARDED_POTIONS) in ENTRY
    write_entry(output_path(), ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
