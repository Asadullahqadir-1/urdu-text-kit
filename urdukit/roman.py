"""Roman Urdu has no fixed spelling: nahi, nahin, nhi. These functions bring the spellings together."""
import re

SAME = [  # (what people write, one way to write it), in this order
    (r"[^a-z]", ""), (r"(.)\1+", r"\1"), (r"ph", "f"), (r"ck|q", "k"), (r"w", "v"), (r"x", "ks"), (r"ee|ea|y", "i"),
    (r"oo|ou|au|aw", "u"), (r"z|dh(?=$)", "z"), (r"(?<=[aeiou])(?:h|n|hn|nh)$", ""), (r"(?<=.)[aeiou]+", ""),
]


def key(word):
    """Spellings of one word mostly get the same key. Different words sometimes do too."""
    w = word.lower()
    for pattern, new in SAME:
        w = re.sub(pattern, new, w)
    return w
