"""One Line Only: the cat's honest review of its human."""

import os

REVIEW = (
    "Generous with the food, stingy with the good chair, and emotionally "
    "dependent on my approval: three stars, would nap on again."
)


def file_the_review() -> None:
    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        os.makedirs(target_dir, exist_ok=True)
        with open(os.path.join(target_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(REVIEW + "\n")
    print(REVIEW)


if __name__ == "__main__":
    file_the_review()
