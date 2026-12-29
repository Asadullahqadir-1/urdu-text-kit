"""Tools for Urdu text on the command line."""
import argparse
import sys

from .clean import clean, latin_digits
from .keywords import keywords
from .numbers import read, say
from .translit import to_roman, to_urdu

TOOLS = {
    "clean": clean, "roman": to_roman, "urdu": to_urdu,
    "keywords": lambda t: "\n".join(f"{n}  {w}" for w, n in keywords(t)),
    "number": lambda t: say(int(latin_digits(t).replace(",", ""))) if latin_digits(t).replace(",", "").lstrip("-").isdigit()
    else f"{read(t):,}",
}


def main(argv=None):
    p = argparse.ArgumentParser(prog="urdukit", description=__doc__)
    p.add_argument("tool", choices=TOOLS)
    p.add_argument("text", nargs="*", help="leave it out to read from a pipe")
    a = p.parse_args(argv)
    try:
        print(TOOLS[a.tool](" ".join(a.text) or sys.stdin.read().strip()))
    except ValueError as e:
        sys.exit(str(e))


if __name__ == "__main__":
    for stream in (sys.stdin, sys.stdout):
        stream.reconfigure(encoding="utf-8")
    main()
