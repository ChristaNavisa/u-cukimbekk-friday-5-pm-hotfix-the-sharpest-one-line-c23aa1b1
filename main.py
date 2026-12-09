"""Friday 5pm hotfix commit line.

The entry names what broke (the Friday 5pm deploy took down
checkout) and that it is fixed (reverted), in six hard words. The
wit comes from the hour itself -- a Friday 5pm deploy -- not from a
pasted-on pun, and there is no filler, ticket noise, or exclamation.
"""

import os

ENTRY = "Friday 5pm deploy broke checkout; reverted"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
