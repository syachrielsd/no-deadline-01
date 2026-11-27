"""One Line, No Deadline Met — writes a single-line joke excusing a missed
deadline to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line: a laptop dies at 11:58 with the file unsaved, a night is spent
arguing with a Genius Bar kid named Tyler, and the deadline files for
divorce. Three beats, punch in the final clause, 146 characters.

Stdlib only, no network, no file reads. Deterministic: same bytes every run.
"""

import os

LINE = (
    "My laptop died at 11:58 with the file unsaved, so I spent the night "
    "arguing with a Genius Bar kid named Tyler while my deadline filed "
    "for divorce."
)


def main():
    # Gate guard: fail loudly rather than ship an entry the sealed scorer
    # would reject (must be UTF-8 text of 1-200 chars, not only whitespace,
    # exactly one line).
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"LINE is {len(LINE)} chars, must be 1-200")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("LINE must be a single non-blank line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR names a directory in the grader; tolerate a file path too.
    if out_dir.endswith(".txt"):
        path = out_dir
        directory = os.path.dirname(path)
    else:
        directory = out_dir
        path = os.path.join(directory, "entry.txt")
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
