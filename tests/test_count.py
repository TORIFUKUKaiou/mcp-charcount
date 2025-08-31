from mcp_charcount.server import count_chars


def test_chars_including_whitespace():
    assert count_chars("a b\t", mode="chars", include_whitespace=True)["count"] == 4


def test_chars_excluding_whitespace():
    assert count_chars("a b\t", mode="chars", include_whitespace=False)["count"] == 2


def test_bytes_utf8():
    assert count_chars("あ", mode="bytes")["count"] == len("あ".encode("utf-8"))

