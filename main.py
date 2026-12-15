import os

LINE = (
    "Friday's deploy spent the whole error budget by 6:04, so it sent me "
    "a 'we need to talk' invite for Saturday, cc'ing my manager."
)


def main():
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert "\n" not in LINE and "  " not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
