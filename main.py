"""Funniest Autocorrect Fail — make.fun entry.

Writes one single line to $MAKEFUN_OUTPUT_DIR/entry.txt: a wedding RSVP
where autocorrect turned "celebrate" into "celibate", followed by the
sender's horrified correction. The slip is the joke — the couple asked
for a celebration and got a vow of chastity instead.

Standard library only. The program writes to the output directory
given by the environment and nowhere else.
"""

import os
import sys

ENTRY_LINE = (
    "RSVP: We'd love to come! Can't wait to celibate with you both "
    "on your big day!! ...I meant CELEBRATE - stupid autocorrect, "
    "I'm so sorry"
)


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not output_dir:
        print(
            "error: MAKEFUN_OUTPUT_DIR is not set; refusing to write "
            "the entry anywhere else",
            file=sys.stderr,
        )
        return 1

    line = ENTRY_LINE
    if not line.strip() or not 1 <= len(line) <= 199:
        print(
            "error: entry line must be 1-199 non-blank characters "
            f"(got {len(line)})",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be a single line", file=sys.stderr)
        return 1
    if line != line.strip():
        print("error: entry line must not have leading/trailing space",
              file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
