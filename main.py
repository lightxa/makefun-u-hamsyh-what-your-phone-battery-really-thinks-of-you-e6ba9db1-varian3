import os

ENTRY = (
    "3%: you turned 'per my last email' into 'sounds good!' "
    "and checked your ex's story twice; I'm not dying, I'm resigning."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
