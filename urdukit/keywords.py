"""What is this text about?"""
from collections import Counter

from .roman import key
from .script import script
from .small import without_small


def keywords(text, many=5):
    """[(word, how often)]. Different Roman spellings of a word are counted together."""
    groups = {}
    for w in without_small(text):
        if len(w) > 1 and not w[0].isdigit():
            groups.setdefault(key(w) or w if script(w) == "roman" else w, Counter())[w] += 1
    best = sorted(groups.values(), key=lambda c: -c.total())[:many]
    return [(c.most_common(1)[0][0], c.total()) for c in best]
