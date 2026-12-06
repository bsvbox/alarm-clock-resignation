"""Alarm clock's resignation letter, in one line.

Writes a single line -- the resignation letter of an alarm clock that has
finally had enough of its owner -- to /output/entry.txt.

The letter is a fixed, deterministic string: same bytes on every run.
The program never deletes the /output directory itself (the grader mounts
it); it only writes entry.txt inside it.
"""

import os

LINE = (
    "Formal notice, effective Monday: I rang 2,190 times on schedule and "
    "was snoozed 2,190 times; an unheard clock is furniture, so I resign "
    "to be a doorbell, where ringing still means something."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
