# Active Reliability Gates & Clinical Safety Boundaries

EyeHealthAI enforces strict runtime gates to prevent unvalidated or confounded model predictions from reaching users:

1. **Blocked Legacy Datasets**: The Mendeley conjunctivitis dataset remains permanently gated due to resolution and flash-framing confounders.
2. **Bilirubin Regression Gate**: Numerical total serum bilirubin prediction is disabled because paired laboratory reference labels are absent; only categorical scleral icterus screening is exposed.
3. **Age Distribution Notice**: Subjects under 18 or over 88 years are flagged as `outside_validated_population` while still applying WHO reference cutoffs transparently.
4. **Quality Gate**: Captures failing Laplacian sharpness or exposure thresholds are rejected prior to forward inference.
