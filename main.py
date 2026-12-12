"""Write the Wi-Fi's one-line excuse to /output/entry.txt."""

import os

EXCUSE = (
    "I didn't drop, I quit: 47 tabs, a 9GB update, and your cousin "
    "torrenting in 4K \u2014 I chose peace, and the blinking lights "
    "were me saying no."
)


def main() -> None:
    os.umask(0o022)
    try:
        os.makedirs("/output", exist_ok=True)
    except PermissionError:
        pass  # the sandbox provides a root-owned /output already
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
