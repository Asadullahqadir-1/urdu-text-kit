from urdukit.keywords import keywords


def test_keywords():
    assert keywords("بارش ہوئی۔ لاہور میں بارش اور کراچی میں بارش۔ لاہور ٹھنڈا ہے۔", 2) == [("بارش", 3), ("لاہور", 2)]


def test_spellings_are_counted_together():
    assert keywords("zindagi achi hai, zindgi lambi hai, zindagi", 1) == [("zindagi", 3)]
