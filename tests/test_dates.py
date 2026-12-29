from datetime import date

import pytest

from urdukit.dates import read, write


def test_there_and_back():
    d = date(1947, 8, 14)
    assert write(d) == "۱۴ اگست ۱۹۴۷"
    assert write(d, weekday=True) == "جمعرات، ۱۴ اگست ۱۹۴۷"
    assert read(write(d, weekday=True)) == read("14 اگست 1947") == d
    with pytest.raises(ValueError):
        read("کل")
