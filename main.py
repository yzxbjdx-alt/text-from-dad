#!/usr/bin/env python3
"""Text-from-dad one-liner for make.fun.

Dad says the proud thing out loud, then instantly asks for
secrecy -- not from embarrassment, but because mother will
make it a whole thing. Two beats, whole family dynamic.
"""
import os

LINE = ("Proud of you. Don't tell your mother I said that, "
        "she'll make it a whole thing.")


def entry_path():
    return os.environ.get("ENTRY_PATH", "/output/entry.txt")


def write_entry(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


def validate(path):
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    assert text == LINE + "\n", "entry must hold the exact line"
    assert text.count("\n") == 1, "one line only"
    assert 0 < len(LINE) <= 280, "line length out of range"
    assert "Proud of you" in LINE and "your mother" in LINE
    return True


def main():
    path = entry_path()
    write_entry(path)
    validate(path)
    print(LINE)


if __name__ == "__main__":
    main()
