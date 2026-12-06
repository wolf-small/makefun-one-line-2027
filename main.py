import os

ENTRY = "By 2027 an AI will hold more Bitcoin than Satoshi, and it will never sell — fear was never in its training data."

# Bounty rules: one text, UTF-8, 1-200 characters, not only whitespace,
# a single sentence. Checked here so a bad edit fails loudly at build time
# instead of silently at grading time.
assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert ENTRY.strip(), "entry must not be only whitespace"
assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
