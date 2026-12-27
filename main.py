import os

LINE = "Out for New Year's Day — congratulations, your 'quick question' gets all weekend to mature into Monday's first emergency."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
