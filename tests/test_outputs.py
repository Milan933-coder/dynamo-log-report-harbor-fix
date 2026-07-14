import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    with REPORT_PATH.open(encoding="utf-8") as report_file:
        return json.load(report_file)


def test_report_exists_and_is_a_json_object():
    """Verifies instruction.md success criterion 1: report.json exists and is a JSON object."""
    report = load_report()
    assert isinstance(report, dict), "report.json must contain a JSON object"


def test_total_requests():
    """Verifies instruction.md success criterion 2: total_requests is 6."""
    assert load_report()["total_requests"] == 6


def test_unique_ips():
    """Verifies instruction.md success criterion 3: unique_ips is 3."""
    assert load_report()["unique_ips"] == 3


def test_top_path():
    """Verifies instruction.md success criterion 4: top_path is /index.html."""
    assert load_report()["top_path"] == "/index.html"
