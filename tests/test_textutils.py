
import pytest

from llm_service.textutils import count_words, truncate


def test_count_words_simple():
    assert count_words("hello big world") == 3


def test_count_words_empty():
    assert count_words("") == 0


@pytest.mark.parametrize(
    ("text", "limit", "expected"),
    [("abc", 5, "abc"), ("abcdef", 3, "abc"), ("", 0, "")],
)
def test_truncate_param(text, limit, expected):
    assert truncate(text, limit) == expected


def test_truncate_negative():
    with pytest.raises(ValueError, match="limit"):
        truncate("abc", -1)


@pytest.fixture
def sample_file(tmp_path):
    path = tmp_path / "doc.txt"
    path.write_text("one two three", encoding="utf-8")
    return path


def test_file_words(sample_file):
    assert count_words(sample_file.read_text(encoding="utf-8")) == 3
