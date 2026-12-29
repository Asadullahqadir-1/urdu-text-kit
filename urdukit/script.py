"""Which script is a text written in?"""
import re

URDU, LATIN = re.compile("[\u0620-\u064a\u066e-\u06d3\u06fa-\u06ff]"), re.compile("[A-Za-z]")


def share(text):
    """Share of the letters that are Urdu, from 0 to 1. None when there are no letters."""
    u, r = len(URDU.findall(text)), len(LATIN.findall(text))
    return u / (u + r) if u + r else None


def script(text):
    s = share(text)
    return "none" if s is None else "urdu" if s > .9 else "roman" if s < .1 else "mixed"
