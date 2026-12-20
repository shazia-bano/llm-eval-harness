
import json
import re


def validate_json(output):
    try:
        json.loads(output)
        return True, "Valid JSON"
    except (json.JSONDecodeError, TypeError):
        return False, "Invalid JSON format"


def validate_word_count(output, expected_count):
    actual_count = len(output.split())

    if actual_count == expected_count:
        return True, f"Exactly {expected_count} words"

    return False, f"Expected {expected_count}, got {actual_count}"


def validate_bullet_count(output, expected_count):
    bullets = re.findall(r"(?m)^\s*[-*]\s+", output)
    actual_count = len(bullets)

    if actual_count == expected_count:
        return True, f"Exactly {expected_count} bullet points"

    return False, f"Expected {expected_count}, got {actual_count}"


def validate_uppercase(output):
    if output == output.upper():
        return True, "Uppercase compliance"

    return False, "Output contains lowercase characters"


def validate_exact_match(output, expected):
    if output.strip() == str(expected).strip():
        return True, "Exact match"

    return False, "Output does not match expected answer"
