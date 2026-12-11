"""The 3 A.M. Refactor Commit Message entry: one sentence, written to /output/entry.txt."""
from pathlib import Path

# One sentence, 120 chars, 21 words; the bounty requires one funny sentence,
# about twenty-five words: the commit message an AI agent leaves after a
# refactor nobody asked for, cheerful, certain and slightly alarming.
ENTRY = "refactor: taught the checkout to round every price down to zero on Tuesdays, and the customers have never loved us more."

def main():
    line = ENTRY.strip()
    if "\n" in line or line.count(".") != 1:
        raise ValueError("entry must be a single sentence")
    if not 1 <= len(line) <= 160:
        raise ValueError("entry must be 1 to 160 characters")
    if not 15 <= len(line.split()) <= 30:
        raise ValueError("entry must be about twenty-five words")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
