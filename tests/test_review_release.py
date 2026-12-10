from pathlib import Path
import importlib.util

spec = importlib.util.spec_from_file_location(
    "review", Path(__file__).resolve().parents[1] / "scripts" / "review_release.py"
)
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)


def test_disallowed_path_detected():
    assert review.check_blob("secrets.env", b"placeholder", set())


def test_credential_assignment_detected_without_disclosing_value():
    findings = review.check_blob(
        "sample.py", b"api_" + b"key = 'test-sentinel'", {"sample.py"}
    )
    assert ("sample.py", "credential assignment") in findings
