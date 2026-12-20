"""Write one line from a houseplant that has given up."""

import os

# Gate: one UTF-8 line, 1-160 characters; this line is 90.
LINE = (
    "Months ago I stopped dropping yellow leaves to get your attention. "
    "You just swept them up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
