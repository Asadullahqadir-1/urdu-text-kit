import pytest

from urdukit.translit import spell


@pytest.mark.parametrize("urdu, roman", [("لاہور", "lahor"), ("کتاب", "katab"), ("پانی", "pani"), ("وادی", "wadi"),
                                         ("دریا", "darya"), ("سوات", "swat"), ("گلگت", "galgt")])
def test_spell(urdu, roman):
    assert spell(urdu) == roman
