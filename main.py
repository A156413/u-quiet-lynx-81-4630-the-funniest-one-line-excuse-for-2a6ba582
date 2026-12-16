#!/usr/bin/env python3
"""Write one funny excuse for hitting snooze to /output/entry.txt."""
import os

# Final polish: nine minutes grounds it in snooze; punchline lands as its own sentence.
LINE = "I hit snooze for nine minutes: dream-me was finally winning an argument with my ex. I refuse to lose that twice."


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "must be exactly one line"
    assert 1 <= len(LINE) <= 120, f"length {len(LINE)} outside 1..120"
    assert LINE.strip(), "must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{LINE}  [{len(LINE)} chars]")


if __name__ == "__main__":
    main()
