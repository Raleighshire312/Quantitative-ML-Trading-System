from pathlib import Path
import importlib.util
spec=importlib.util.spec_from_file_location("review",Path(__file__).resolve().parents[1]/"scripts"/"review_release.py")
review=importlib.util.module_from_spec(spec); spec.loader.exec_module(review)
def test_disallowed_path_detected():
    assert review.review(["secrets.env"])[0][1]=="disallowed path"

