import os

LINE = "Out for New Year's Day, back Monday — my inbox-zero resolution made it into 2027 and died on your email."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
