"""One Line: The Fridge at Midnight — make.fun entry."""

import os

ENTRY = 'I opened the fridge at midnight "just to look," the way you open a letter from the tax office, and now I\'m eating cold lasagna over the sink like a raccoon with a mortgage.'


def check_entry(text):
    # Construction note: one sentence only — the commas carry the
    # escalation from innocent looking to sink-side lasagna.
    assert text.count(".") == 1 and text.endswith(".")
    assert len(text) <= 280
    return True


def main():
    check_entry(ENTRY)
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
