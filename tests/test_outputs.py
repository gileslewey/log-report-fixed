import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_is_valid_json_object():
    """Success criterion 1: /app/report.json must contain a valid JSON object."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_report_has_exact_fields():
    """Success criterion 2: The JSON object must contain exactly the required fields."""
    report = load_report()
    assert set(report) == {"total_requests", "unique_ips", "top_path"}


def test_report_has_correct_values():
    """Success criterion 3: The fields must contain the correct access-log statistics."""
    report = load_report()
    assert report == {
        "total_requests": 6,
        "unique_ips": 3,
        "top_path": "/index.html",
    }
