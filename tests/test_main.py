import pytest

from urdukit.__main__ import main


@pytest.mark.parametrize("args, out", [
    (["roman", "شکریہ"], "shukriya"), (["urdu", "aap", "kahan"], "آپ کہاں"), (["number", "۱۵۰"], "ایک سو پچاس"),
    (["number", "دو", "لاکھ"], "200,000"), (["clean", "كتاب"], "کتاب"),
])
def test_tools(args, out, capsys):
    main(args)
    assert capsys.readouterr().out.strip() == out


def test_mistake():
    with pytest.raises(SystemExit, match="not a number"):
        main(["number", "کتاب"])
