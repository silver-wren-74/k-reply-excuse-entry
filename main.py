import os

LINE = "I read all three paragraphs, but my thumbs unionized and went on strike \u2014 'k' was the only letter that crossed the picket line."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
