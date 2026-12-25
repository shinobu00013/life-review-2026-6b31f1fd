import os

LINE = (
    "My 2026 in review: I woke up every fifteen minutes to hunt for a "
    "better life, which made me less a dreamer than a snooze button "
    "with a business plan."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
