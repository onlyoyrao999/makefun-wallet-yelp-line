import os

LINE = "★☆☆☆☆ One star — dragged out at 2:07 a.m. for a glow-in-the-dark bidet, bled monthly by three unused gym apps, then sat on, empty, while he swore we were 'saving money.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
