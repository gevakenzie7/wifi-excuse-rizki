from pathlib import Path

ENTRY = (
    "I didn't drop, Rizki. I hid. Your dad's 14 relatives were all on me "
    "for his 70th birthday call, and not one of them asked how I was."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200-character limit"
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
