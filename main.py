"""Cat's Out-of-Office entry.

Writes one short auto-reply line to /output/entry.txt. The joke is
deliberately specific rather than a stock cat pun: to the cat, a
beach holiday is just the human going elsewhere to stare at water,
and the vacancy is an opportunity to seize the chair and the title
while declining every actual duty that comes with either.
"""

import os
import shutil

# Sharpened after a first run: the closing clause turns the triple
# (chair / authority / no responsibilities) back on the sender, so
# the line reads as an auto-reply to this email, not just a boast.
LINE = (
    "Out of office: my human went to stare at water elsewhere, "
    "so I've taken their chair, their authority, and none of "
    "their responsibilities — starting with your email."
)


def clear_children(directory):
    """Remove everything inside directory, never the directory itself.

    The grader may mount /output, so removing the directory would fail
    with EBUSY; clearing only its children is safe either way.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clear_children(output_dir)

    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")

    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
