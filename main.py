import os

# One deadpan, specific, absurd excuse; short enough to land in two seconds.
LINE = "Sorry I'm late, my goldfish filed for divorce and named me as the reason."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
