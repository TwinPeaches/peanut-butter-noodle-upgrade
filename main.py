"""Write the one-line bounty entry for The Ten-Cent Bangkok Bowl."""

import os

DEFAULT_OUT_DIR = "/output"
OUT_DIR = os.environ.get("ENTRY_OUT_DIR", DEFAULT_OUT_DIR)

ENTRY_TEXT = (
    "Stir a spoon of peanut butter into the hot broth until it melts: "
    "the cheap noodles turn silky, nutty and rich, like a Bangkok street stall for ten cents."
)


def validate_entry(text: str) -> None:
    """Validate that text is a single line between 1 and 180 characters."""
    if not (1 <= len(text) <= 180) or "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line of 1 to 180 characters.")


def build_output_path(out_dir: str) -> str:
    """Return the path to the output entry file inside out_dir."""
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    """Create the output directory if needed and write the entry text."""
    validate_entry(ENTRY_TEXT)
    os.makedirs(OUT_DIR, exist_ok=True)
    out_path = build_output_path(OUT_DIR)
    # Write UTF-8 without a trailing newline to satisfy the single-line rule.
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
