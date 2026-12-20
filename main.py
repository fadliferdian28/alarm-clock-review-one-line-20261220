"""Write the one-line alarm clock review entry."""

import os

ENTRY = (
    "Five stars: mine shrieks at 6:30 like a debt collector, "
    "takes my snooze slap as payment, then returns at 6:39 for the balance."
)


def main():
    # The nine-minute gap between the two times is the whole joke's engine.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
