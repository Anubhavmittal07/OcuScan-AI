import pytest
from PIL import Image
from src.inference.clinical_analytics import extract_ocular_chromatic_features

def test_pupil_clarity_biomarker_output():
    img = Image.new("RGB", (224, 224), color=(40, 40, 40))
    metrics = extract_ocular_chromatic_features(img)
    assert "has_clear_pupil" in metrics
    assert isinstance(metrics["has_clear_pupil"], bool)
