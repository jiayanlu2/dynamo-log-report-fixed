import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "Criterion 1 failed: /app/report.json does not exist"
    with REPORT_PATH.open() as f:
        return json.load(f)


def test_report_is_valid_json_object():
    """Verifies instruction.md success criterion 1: create /app/report.json as a valid JSON object."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Verifies instruction.md success criterion 2: total_requests must equal 6."""
    report = load_report()
    assert report.get("total_requests") == 6


def test_unique_ips():
    """Verifies instruction.md success criterion 3: unique_ips must equal 3."""
    report = load_report()
    assert report.get("unique_ips") == 3


def test_top_path():
    """Verifies instruction.md success criterion 4: top_path must equal /index.html."""
    report = load_report()
    assert report.get("top_path") == "/index.html"
