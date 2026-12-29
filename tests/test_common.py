from urdukit.clean import clean
from urdukit.common import LIST, TO_ROMAN


def test_every_word_is_listed_once_and_clean():
    assert len(TO_ROMAN) == len(LIST.split())
    assert all(clean(u) == u and r.isascii() for u, r in TO_ROMAN.items())
