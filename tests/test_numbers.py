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
