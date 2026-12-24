"""Write the router's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry I dropped your call \u2014 the microwave and I are in a custody "
    "dispute over the 2.4 GHz band, and it brought receipts."
)


def main() -> None:
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
