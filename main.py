"""Write one out-of-office auto-reply line to /output/entry.txt.

The line treats the absent person's inbox as a small creature left
unsupervised for the weekend: it asks the sender to be kind to it,
and promises the urgent messages get rescued first on return.
"""

import os

LINE = (
    "Out till Monday \u2014 my inbox is unsupervised until then, "
    "so please be kind to it; I'll rescue the urgent bits first."
)


def _write(path: str) -> None:
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


def main() -> None:
    # Gate checks: exactly one line, 1-120 characters, not only spaces.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 120, len(LINE)
    assert LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        _write("/output/entry.txt")
    except OSError:
        # Local runs may not be able to create /output; keep the line
        # next to the script instead of failing outright.
        _write(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))
    print(LINE)
    print(f"({len(LINE)} characters)")


if __name__ == "__main__":
    main()
