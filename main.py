"""Emit the entry line: a brutally honest 'Restart Required' popup.

The line itself is the whole entry; the judge reads it verbatim, so the
program does nothing else. MAKEFUN_OUTPUT_DIR lets the file run locally
while the grader keeps its own /output mount.
"""
import os

LINE = (
    "Restart Required to Install Updates. You finally found the bug. "
    "We found a font. Closing: your debugger, the stack trace, and the 12 "
    "tabs that explain it. Save what you can; we'll take the rest."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
