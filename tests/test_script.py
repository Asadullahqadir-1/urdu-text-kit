import pytest

from urdukit.script import script


@pytest.mark.parametrize("text, answer", [("آپ کیسے ہیں؟", "urdu"), ("aap kaise hain?", "roman"),
                                          ("میرا laptop خراب ہے", "mixed"), ("123 !", "none")])
def test_script(text, answer):
    assert script(text) == answer
