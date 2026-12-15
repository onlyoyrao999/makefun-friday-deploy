"""Friday Deploy Pain — one original line."""

LINE = "Friday 4:58pm deploy: I fixed one button label, and now checkout only accepts payments in exact change and apologies."


def main():
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
