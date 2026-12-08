"""Write the funniest CAPTCHA one-liner to /output/entry.txt."""

import os

ENTRY = (
    "Please select all traffic lights: miss one pixel and you're a robot; "
    "pass, and congratulations, you've just trained one for free. "
    "Act natural today."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or raise if it breaks the gate rules."""
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII")
    if not 1 <= len(entry) <= 200:
        raise ValueError("entry must be between 1 and 200 characters")
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single trimmed line")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
