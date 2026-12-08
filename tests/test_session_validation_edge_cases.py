import pytest
from src.inference.session_export import validate_session_export_schema


def test_incomplete_session_export_rejected():
    partial_payload = {"session_id": "test-001", "project": "EyeHealthAI"}
    assert validate_session_export_schema(partial_payload) is False


def test_empty_session_export_rejected():
    assert validate_session_export_schema({}) is False
