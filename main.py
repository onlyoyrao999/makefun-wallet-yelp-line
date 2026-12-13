"""Wallet Yelp review one-liner entry."""

import os

LINE = (
    "★☆☆☆☆ Would not reopen: he tapped me at 1:43 a.m. for an $86 glow bidet "
    "and a $14.99/mo meditation app he rage-quit, then shook me empty, whispering, 'Where did it all go?'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
