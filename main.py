"""Describe Your Cat in One Line.

One line describing the cat's looks, behaviour, and crimes: an orange
tabby with one torn ear, who sleeps inside the rice cooker, wakes the
owner at 4 a.m. by sitting on their face, and pays his rent in dead
geckos left on the pillow. One exact, specific detail no other cat
shares; real observed behaviour, not a cliche; humour from the truth
of living with this cat.
"""

import os

ENTRY = "My orange tabby, one torn ear, sleeps inside the rice cooker, wakes me at 4 a.m. by sitting on my face, and pays his rent in dead geckos on my pillow."


def validate_entry():
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert "\n" not in ENTRY, "entry must be a single line"


def main():
    validate_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()


# Revised: re-verified deterministic after rewrite — output unchanged.
