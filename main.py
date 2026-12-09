"""A Dog's One-Line Yelp Review.

Writes one short, funny Yelp review, written by a dog about the
household vacuum cleaner, to /output/entry.txt.

Dog logic first: the vacuum is a loud sock-eating monster, the barking
is a formal complaint, and the final act is the only justice a dog knows.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 The vacuum ate my sock, screamed for 20 minutes, "
    "then coughed up dust. I barked for an hour. It won. I peed on it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
