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


def steps(a, b):
    """How many letters must be added, dropped, changed or swapped to get from a to b."""
    before, row = None, list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        new = [i]
        for j, y in enumerate(b, 1):
            best = min(row[j] + 1, new[j - 1] + 1, row[j - 1] + (x != y))
            if i > 1 and j > 1 and x == b[j - 2] and a[i - 2] == y:
                best = min(best, before[j - 2] + 1)
            new.append(best)
        before, row = row, new
    return row[-1]


def closest(word, known):
    """The known word that was probably meant, or None."""
    w, best = word.lower(), None
    for k in known:
        low = k.lower()
        score = steps(w, low) - (1.5 if key(w) == key(low) else 0)
        if best is None or score < best[0]:
            best = (score, k)
    return best[1] if best and best[0] <= max(1, len(w) // 4) else None
