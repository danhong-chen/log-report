import json
from pathlib import Path


def test_report_exists():
    """Success criterion 1: /app/report.json exists and contains valid JSON."""
    p = Path("/app/report.json")
    assert p.exists(), "no report.json found"
    json.loads(p.read_text())  # raises if invalid JSON


def test_total_requests():
    """Success criterion 2: total_requests is the correct count of all log lines."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("total_requests") == 6, f"expected 6, got {data.get('total_requests')}"


def test_unique_ips():
    """Success criterion 3: unique_ips is the correct count of distinct IP addresses."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("unique_ips") == 3, f"expected 3, got {data.get('unique_ips')}"


def test_top_path():
    """Success criterion 4: top_path is the most-requested URL path."""
    data = json.loads(Path("/app/report.json").read_text())
    assert data.get("top_path") == "/index.html", f"expected /index.html, got {data.get('top_path')}"
