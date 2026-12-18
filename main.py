"""The Pillow's Alibi: One Funny Line.

Writes a single defensive line, spoken by the pillow, to the entry file.
"""

import os

LINE = (
    "Your Honor, I tried waking him at 7; he drooled on me, "
    "pinned me down, and held me hostage till 9."
)


def output_path():
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(".", "entry.txt")


def main():
    if not LINE or LINE != LINE.strip():
        raise ValueError("entry must not be empty or padded")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if not 90 <= len(LINE) <= 160:
        raise ValueError("entry must be between 90 and 160 characters")
    with open(output_path(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
