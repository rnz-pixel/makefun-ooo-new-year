import os

LINE = "Out for New Year's Day, back Monday — you and this auto-reply both worked January 1, and only one of you is getting promoted."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
