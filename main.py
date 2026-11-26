"""Last Text at One Percent.

Writes one funny final text message, in the voice of a phone dying
at one percent battery, to /output/entry.txt. Pure stdlib only.
"""

import os

MAX_CHARS = 200

TEXT = "hey. it's your phone. 1%. i've seen your search history and i'm taking it to the grave. you're welcome."


def validate(text):
    """The gate requires 1-200 chars of non-whitespace UTF-8 text."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-200 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(validate(TEXT))


if __name__ == "__main__":
    main()
