import json
from src.evaluator import count_words, count_bullets
from src.validator import (
    validate_json,
    validate_word_count,
    validate_bullet_count,
    validate_uppercase,
    validate_exact_match
)


def test_count_words():
    assert count_words("Hello World") == 2


def test_count_bullets():
    text = "- One\n- Two\n- Three"
    assert count_bullets(text) == 3


def test_valid_json():
    is_valid, message = validate_json('{"name": "John"}')
    assert is_valid is True


def test_invalid_json():
    is_valid, message = validate_json('Not JSON')
    assert is_valid is False


def test_empty_text():
    is_valid, message = validate_word_count("", 0)
    assert is_valid is True

from src.validator import (
    validate_json,
    validate_word_count,
    validate_bullet_count,
    validate_uppercase,
    validate_exact_match
)


def test_validator_valid_json():
    assert validate_json('{"name": "John"}')[0] is True


def test_validator_invalid_json():
    assert validate_json('```json\n{"name": "John"}\n```')[0] is False


def test_validator_word_count():
    assert validate_word_count("Hello how are you", 4)[0] is True


def test_validator_bullet_count():
    text = "- One\n- Two\n- Three"
    assert validate_bullet_count(text, 3)[0] is True


def test_validator_uppercase():
    assert validate_uppercase("HELLO WORLD")[0] is True


def test_validator_exact_match():
    assert validate_exact_match("Paris", "Paris")[0] is True