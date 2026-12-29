from urdukit.numbers import WORDS, say


def test_the_hundred_words_are_all_different():
    assert len(WORDS) == len(set(WORDS)) == 100
    assert [WORDS[i] for i in (10, 20, 50, 99)] == ["دس", "بیس", "پچاس", "ننانوے"]


def test_say():
    assert say(0) == "صفر"
    assert say(786) == "سات سو چھیاسی"
    assert say(2550000) == "پچیس لاکھ پچاس ہزار"
    assert say(10 ** 7) == "ایک کروڑ"
    assert say(-5) == "منفی پانچ"


import random  # noqa: E402

import pytest  # noqa: E402

from urdukit.numbers import read  # noqa: E402


def test_there_and_back():
    r = random.Random(5)
    for n in [*range(-20, 1200), *(r.randrange(10 ** r.randrange(4, 13)) for _ in range(2000))]:
        assert read(say(n)) == n


def test_not_a_number():
    assert read("سو") == 100
    for text in ("کتاب", "", "دو تین"):
        with pytest.raises(ValueError):
            read(text)
