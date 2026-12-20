import os

# The joke escalates shower -> towel -> shampoo: the memory fades within
# seconds, so the birthday wish lands on the nearest object instead.
LINE = 'I remembered your birthday in the shower, forgot it by the towel, so I sincerely wished the shampoo bottle happy birthday instead — honestly, it looked genuinely touched.'


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
