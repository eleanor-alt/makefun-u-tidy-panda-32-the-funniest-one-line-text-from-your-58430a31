"""Write one funny text from an alarm clock after the fifth snooze."""

import os

ENTRY_TEXT = (
    "Fifth snooze: you begged me to save you from the 9am meeting, then "
    "chose the warm blanket over the cold floor and your dignity."
)

MAX_CHARS = 139


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry text must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if text != text.strip():
        raise ValueError("entry text must not have leading or trailing spaces")
    if "  " in text:
        raise ValueError("entry text must not contain double spaces")
    count = len(text)
    if count < 1 or count > MAX_CHARS:
        raise ValueError(f"entry text must be 1-{MAX_CHARS} characters, got {count}")


def main() -> None:
    validate(ENTRY_TEXT)
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY_TEXT + "\n")
    except OSError:
        output_path = "./entry.txt"
        with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)
    print(f"characters: {len(ENTRY_TEXT)} / {MAX_CHARS}")
    print(f"written to: {output_path}")


if __name__ == "__main__":
    main()
