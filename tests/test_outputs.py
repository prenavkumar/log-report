import json
from pathlib import Path


def load_report():
    """Load the generated report."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json was not created"
    with report_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def test_total_requests():
    """Verifies instruction.md Success Criterion 4: total_requests is the number of log entries."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips():
    """Verifies instruction.md Success Criterion 5: unique_ips is the number of distinct client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path():
    """Verifies instruction.md Success Criterion 6: top_path is the most frequently requested path."""
    report = load_report()
    assert report["top_path"] == "/index.html"