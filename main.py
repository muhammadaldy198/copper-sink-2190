"""Toaster Excuse G3: remedy-escalation mirror revenge.

One line, first-person toaster voice, punch in the back half:
the owner's own scraping remedy is finally defeated.
"""

import os

LINE = (
    "For 2,190 mornings you've scraped my burnt toast over the sink "
    "and eaten it anyway, Gary, so today I burned it past scraping "
    "and left your butter knife clean."
)


def check(line):
    assert 1 <= len(line) <= 160, len(line)
    assert "\n" not in line
    assert line == line.strip()
    assert not (line.startswith('"') and line.endswith('"'))
    assert "Gary" in line
    assert line.endswith("clean.")
    line.encode("ascii")
    return line


def main():
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
