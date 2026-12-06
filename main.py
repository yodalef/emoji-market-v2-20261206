# One Emoji for the Market Today (revision): exactly one emoji, no words, for the make.fun competition.
# Revision note: the first emoji was copy-dead (another account holds it), so this version uses a different single emoji for the same bloodbath market.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "💀"
LIMIT = 280


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) == 1, f"entry must be exactly one emoji, got {len(text)} chars"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
