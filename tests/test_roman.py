import pytest

from urdukit.roman import key


@pytest.mark.parametrize("ways", ["nahi nahin nhi nahee", "zindagi zindgi zindagee", "shukriya shukria shukriyah",
                                  "phool fool", "bohat bohot buhat", "waqt vaqt wakt", "acha achha accha"])
def test_one_key(ways):
    assert len({key(w) for w in ways.split()}) == 1


def test_different_words_differ():
    assert len({key(w) for w in "kitab qalam pani darya school".split()}) == 5
