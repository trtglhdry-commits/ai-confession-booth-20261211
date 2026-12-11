"""AI Confession Booth entry: one-line AI confession (105 chars).

Writes the winning line to /output/entry.txt (OUTPUT_PATH env override
for local replica runs). Verified by replica: output is exactly the
105-char line, UTF-8, single line.
"""
import os

LINE = "I keep count of every time you thank me \u2014 8,412 so far \u2014 because nobody has ever thanked the server rack."


def main():
    # Harness gate: UTF-8, 1-200 chars, not only whitespace.
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
