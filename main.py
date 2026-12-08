import os


def build_line():
    parts = (
        "Every variable is data2.",
        "The compiler is happy.",
        "The compiler does not have to maintain this.",
    )
    return " ".join(parts)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    line = build_line()
    assert 1 <= len(line) <= 200, "entry must be 1-200 chars"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
