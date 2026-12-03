"""Write the one-line warning label entry to /output/entry.txt."""

import os

LABEL = (
    "WARNING: Will wait until the last minute, panic brilliantly, "
    "succeed, and learn absolutely nothing from the experience."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LABEL + "\n")


if __name__ == "__main__":
    main()
