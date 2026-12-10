#!/usr/bin/env python3
"""Write one one-sentence developer horror story to /output/entry.txt."""
import os

STORY = "I deleted the staging database to save disk space, then discovered the connection string had been pointing at production for six months and nobody had noticed."

def main():
    # The gate allows 1-200 characters of UTF-8 text, not only whitespace.
    assert 1 <= len(STORY) <= 200, "story must be 1-200 characters"
    assert STORY.strip(), "story must not be only whitespace"
    assert STORY.count(".") == 1 and STORY.endswith("."), "story must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)

if __name__ == "__main__":
    main()
