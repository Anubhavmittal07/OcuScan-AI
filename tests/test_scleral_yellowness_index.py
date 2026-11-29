import pytest
from PIL import Image
from src.inference.clinical_analytics import extract_ocular_chromatic_features

def test_scleral_yellowness_ratio_positive():
    # Yellowish synthetic patch should yield an elevated yellowness index
    yellow_patch = Image.new("RGB", (224, 224), color=(220, 210, 80))
    metrics = extract_ocular_chromatic_features(yellow_patch)
    assert metrics["scleral_yellowness_index"] > 1.2
    assert isinstance(metrics["scleral_yellowness_index"], float)
