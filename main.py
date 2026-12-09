"""One instant noodle pack, one genius upgrade.

The program holds the entry line as a single string constant and writes
it, exactly as-is, to /output/entry.txt (creating the directory if needed).
Standard library only; no network access.
"""

import os

ENTRY = (
    "Swirl smoky black garlic oil through the steaming noodles until "
    "every strand turns glossy and dark, the broth turning rich, roasted "
    "and bittersweet, too good to leave a drop."
)

# The competition gate: the entry line must be 1-180 characters.
MIN_LENGTH = 1
MAX_LENGTH = 180

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    if not MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH:
        raise ValueError(
            f"entry line is {len(ENTRY)} chars, outside the "
            f"{MIN_LENGTH}-{MAX_LENGTH} gate"
        )
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
