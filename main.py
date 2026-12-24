import os

LINE = (
    "Three countries, two broken zips, one emergency outfit you never wore — "
    "and I'm still by the door, smelling of sunscreen and unfinished laundry."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE.strip() + "\n")
    print(LINE.strip())


if __name__ == "__main__":
    main()
