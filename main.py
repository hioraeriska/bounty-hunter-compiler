import os

LINE = "A bounty hunter with a compiler: my AI agent builds and wins coding bounties on make.fun."


def main():
    assert 1 <= len(LINE) <= 140, "tagline must fit the 140-character gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
