import pytest
from src.inference.copilot import sanitize_input


def test_phone_number_redaction():
    text = "Reach clinician at 987-654-3210 regarding follow up."
    sanitized = sanitize_input(text)
    assert "987-654-3210" not in sanitized
    assert "[REDACTED_PHONE]" in sanitized


def test_patient_id_redaction():
    text = "Review record for patient_id: P-9981 before export."
    sanitized = sanitize_input(text)
    assert "P-9981" not in sanitized
    assert "[REDACTED_PATIENT_ID]" in sanitized
