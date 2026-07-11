import json
from pathlib import Path


def test_report_exists_and_valid():
    """Verifies Success Criterion 1: The output file `/app/report.json` exists and is valid JSON format."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    assert report_path.stat().st_size > 0, "report.json is empty"
    try:
        with open(report_path) as f:
            json.load(f)
    except json.JSONDecodeError:
        raise AssertionError("report.json is not valid JSON")


def test_total_requests():
    """Verifies Success Criterion 2: The JSON contains the key `"total_requests"` mapping to the correct integer value: 6."""
    report_path = Path("/app/report.json")
    with open(report_path) as f:
        data = json.load(f)
    assert "total_requests" in data, "Key 'total_requests' is missing from report.json"
    assert data["total_requests"] == 6, f"Expected total_requests to be 6, got {data['total_requests']}"


def test_unique_ips():
    """Verifies Success Criterion 3: The JSON contains the key `"unique_ips"` mapping to the correct integer value: 3."""
    report_path = Path("/app/report.json")
    with open(report_path) as f:
        data = json.load(f)
    assert "unique_ips" in data, "Key 'unique_ips' is missing from report.json"
    assert data["unique_ips"] == 3, f"Expected unique_ips to be 3, got {data['unique_ips']}"


def test_top_path():
    """Verifies Success Criterion 4: The JSON contains the key `"top_path"` mapping to the correct string value: "/index.html"."""
    report_path = Path("/app/report.json")
    with open(report_path) as f:
        data = json.load(f)
    assert "top_path" in data, "Key 'top_path' is missing from report.json"
    assert data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got {data['top_path']}"
