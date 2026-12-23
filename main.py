import os

TEXT = (
    "3 PM, your mug is not a unicorn. It is empty since 11:40 "
    "and needs one refill, not a pitch deck. Pour, founder."
)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 160
    assert "\n" not in text
    assert "3 PM" in text and "empty" in text and "refill" in text
    assert "unicorn" in text and "11:40" in text and "pitch deck" in text
    assert text.endswith("Pour, founder.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
