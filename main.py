"""Two Drops Left — passive-aggressive coffee machine note (<=180 chars)."""
import os

# v2: dropped the trailing brew instruction so the punchline lands last,
# and added the "warm / still warm" echo — polite surface, specific detail
# (the pot was only just abandoned), sting in the final words.
NOTE = (
    "Warm thanks to whoever left two drops: not empty, not coffee — "
    "just plausible deniability, still warm, in liquid form."
)


def main() -> None:
    assert 1 <= len(NOTE) <= 180, len(NOTE)
    assert "\n" not in NOTE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(NOTE)


if __name__ == "__main__":
    main()
