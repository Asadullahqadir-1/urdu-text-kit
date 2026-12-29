import pytest

from urdukit.roman import key


@pytest.mark.parametrize("ways", ["nahi nahin nhi nahee", "zindagi zindgi zindagee", "shukriya shukria shukriyah",
                                  "phool fool", "bohat bohot buhat", "waqt vaqt wakt", "acha achha accha"])
def test_one_key(ways):
    assert len({key(w) for w in ways.split()}) == 1


def test_different_words_differ():
    assert len({key(w) for w in "kitab qalam pani darya school".split()}) == 5


from urdukit.roman import steps  # noqa: E402


def test_steps():
    assert steps("lahore", "lahore") == 0
    assert steps("lahore", "lahroe") == 1
    assert steps("kitab", "kitaab") == 1
    assert steps("", "abc") == 3


from urdukit.roman import closest  # noqa: E402


def test_closest():
    cities = ["Karachi", "Lahore", "Islamabad", "Peshawar", "Quetta", "Multan"]
    assert closest("krachi", cities) == "Karachi"
    assert closest("pishawer", cities) == "Peshawar"
    assert closest("islambad", cities) == "Islamabad"
    assert closest("london", cities) is None
