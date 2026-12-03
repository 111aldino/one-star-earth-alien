import os

TEXT = "Hotel 'ocean view' was mostly salt water trying to dissolve me, and locals burn dinosaur juice to sit still in metal boxes they call transport. One star — would not abduct again."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
