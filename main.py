import os

LINE = "Happy New Year — I'm out today, but thanks for using your day off to schedule mine for January 2."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
