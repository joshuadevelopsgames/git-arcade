from arcade.tricks import load_tricks, search, show


def test_load():
    assert len(load_tricks()) >= 3


def test_search_hit():
    assert search(load_tricks(), "rebase")


def test_search_miss():
    assert search(load_tricks(), "zzz-not-a-trick") == []


def test_show_known():
    assert show(load_tricks(), "bisect")["slug"] == "bisect"


def test_show_unknown():
    assert show(load_tricks(), "nope") is None
