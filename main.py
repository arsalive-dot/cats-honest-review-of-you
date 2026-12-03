"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's honest review of its human to /output/entry.txt.
Standard library only.
"""
import os

LINE = "The laptop is warm, the lap is free, the door is shut: four stars for the service, a formal complaint for the doorknob."


def main():
    if not 1 <= len(LINE) <= 120:
        raise ValueError("entry must be 1 to 120 characters, got %d" % len(LINE))
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
