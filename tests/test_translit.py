import pytest

from urdukit.translit import spell


@pytest.mark.parametrize("urdu, roman", [("لاہور", "lahor"), ("کتاب", "katab"), ("پانی", "pani"), ("وادی", "wadi"),
                                         ("دریا", "darya"), ("سوات", "swat"), ("گلگت", "galgt")])
def test_spell(urdu, roman):
    assert spell(urdu) == roman


from urdukit.translit import to_roman  # noqa: E402


def test_to_roman():
    assert to_roman("آپ کہاں جا رہے ہیں؟") == "aap kahan ja rahe hain?"
    assert to_roman("آج لاہور میں بارش ہے۔ ۲ گاڑی") == "aaj lahore mein barish hai. 2 gari"
    assert to_roman("میرا laptop") == "mera laptop"
