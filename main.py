"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt. One sentence, plain words, actionable today.
"""

LINE = (
    "Do one small thing today that your future self will thank you for, "
    "then do it again tomorrow."
)


def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 120, f"line is {len(line)} chars"
    assert line.count(".") == 1 and line.endswith("."), "must be one sentence"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
