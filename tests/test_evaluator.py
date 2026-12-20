import json
from src.evaluator import (
    count_words,
    count_bullets,
    check_json
)


def test_count_words():
    assert count_words("Hello World") == 2


def test_count_bullets():
    text = "- One\n- Two\n- Three"
    assert count_bullets(text) == 3


def test_valid_json():
    assert check_json('{"name": "John"}') is True


def test_invalid_json():
    assert check_json('Not JSON') is False


def test_empty_text():
    assert count_words("") == 0