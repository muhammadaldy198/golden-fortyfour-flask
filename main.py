# SPDX-License-Identifier: MIT
import os

# Golden Forty-Four Decigram: 44g, 7.9g fragrance + 36.1g alcohol.
# Vanilla heaviest 1.4g, bergamot smallest 0.1g. Checkpoints 3.0/5.9/7.9.
RECIPE = (
    "Golden Forty-Four Decigram, a J'adore-inspired perfume "
    "for one 44g bottle, cosmetic-grade oils only, never food "
    "extracts. Weigh on a 0.1g scale into 36.1g perfumer's "
    "alcohol, base first: vanilla 1.4g, musk 0.8g, cedar 0.5g, "
    "blackberry 0.3g; scale checkpoint 3.0g, reweigh if it "
    "misses. Heart next: jasmine 1.0g, rose 0.7g, "
    "lily-of-the-valley 0.4g, tuberose 0.2g, freesia 0.2g, plum "
    "0.2g, orchid 0.1g, violet 0.1g; checkpoint 5.9g. Top last: "
    "pear 0.7g, magnolia 0.3g, melon 0.3g, peach 0.3g, mandarin "
    "0.3g, bergamot 0.1g, smallest because it shouts; checkpoint "
    "7.9g fragrance. If any supplier IFRA limit is lower, cut "
    "that note to the limit and top up with alcohol. Cap, shake "
    "daily the first week, cure cool and dark 28 days; paper-test "
    "day 7 and 21, pear first, jasmine-rose heart, vanilla-musk "
    "trail. Patch test one spray on your inner forearm, wait 24 "
    "hours, wash off if it itches."
)


def main():
    # Gate: UTF-8 text of 1 to 900 characters, not only white space.
    assert 1 <= len(RECIPE) <= 900
    assert RECIPE.strip() == RECIPE
    for note in ("pear", "melon", "magnolia", "peach", "mandarin",
                 "bergamot", "jasmine", "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum", "violet", "musk",
                 "vanilla", "cedar", "blackberry"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
