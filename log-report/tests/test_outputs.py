import hashlib
import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")
ACCESS_LOG_PATH = Path("/app/access.log")
EXPECTED_ACCESS_LOG_SHA256 = "e83c0cb8dd9c33cbe0954cc038bd0ff90834cf48747e257d931dce5b2408d38e"
EXPECTED_KEYS = {
    "total_requests",
    "unique_ips",
    "top_path",
    "top_path_requests",
    "status_counts",
    "method_counts",
}


def load_report():
    assert REPORT_PATH.exists(), "/app/report.json was not created"
    try:
        return json.loads(REPORT_PATH.read_text())
    except json.JSONDecodeError as exc:
        raise AssertionError("/app/report.json is not valid JSON") from exc


def test_report_has_exact_schema():
    """Criterion 1: /app/report.json is a JSON object with exactly the required keys."""
    report = load_report()
    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report) == EXPECTED_KEYS, f"unexpected keys: {sorted(report)}"


def test_total_requests_count():
    """Criterion 2: total_requests is the number of non-empty log entries."""
    report = load_report()
    assert report["total_requests"] == 6


def test_unique_ips_count():
    """Criterion 3: unique_ips is the number of distinct client IP addresses."""
    report = load_report()
    assert report["unique_ips"] == 3


def test_top_path_and_count():
    """Criterion 4: top_path is the most requested path and top_path_requests is its count."""
    report = load_report()
    assert report["top_path"] == "/index.html"
    assert report["top_path_requests"] == 3


def test_status_counts():
    """Criterion 5: status_counts maps each HTTP status code string to its request count."""
    report = load_report()
    assert report["status_counts"] == {"200": 5, "401": 1}


def test_method_counts():
    """Criterion 6: method_counts maps each HTTP method string to its request count."""
    report = load_report()
    assert report["method_counts"] == {"GET": 5, "POST": 1}


def test_access_log_was_not_modified():
    """Criterion 7: /app/access.log is not modified."""
    digest = hashlib.sha256(ACCESS_LOG_PATH.read_bytes()).hexdigest()
    assert digest == EXPECTED_ACCESS_LOG_SHA256
