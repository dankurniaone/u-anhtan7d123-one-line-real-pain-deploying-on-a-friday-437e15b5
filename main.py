#!/usr/bin/env python3
"""One-line real pain: deploying on a Friday."""
import os

ENTRY = (
    "Friday's 4:59 deploy paged me so often my phone filed for overtime, "
    "and the escalation policy now lists my mother as tier two."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert "\n" not in ENTRY and "  " not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
