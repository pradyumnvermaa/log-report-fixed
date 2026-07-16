import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Expected values are hardcoded from environment/access.log (6 lines,
# 3 distinct client IPs, /index.html requested 3 times) rather than
# recomputed from /app/access.log at verify time, so an agent cannot
# game the verifier by editing the input log to match a wrong report.
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report() -> dict:
    assert REPORT.exists(), "no /app/report.json found"
    try:
        data = json.loads(REPORT.read_text())
    except json.JSONDecodeError as e:
        raise AssertionError(f"/app/report.json is not valid JSON: {e}")
    assert isinstance(data, dict), "report must be a single JSON object"
    return data


def test_total_requests():
    """The report counts every request line in the log."""
    report = _load_report()
    assert report.get("total_requests") == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, "
        f"got {report.get('total_requests')!r}"
    )


def test_unique_ips():
    """The report counts distinct client IP addresses."""
    report = _load_report()
    assert report.get("unique_ips") == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, "
        f"got {report.get('unique_ips')!r}"
    )


def test_top_path():
    """The report identifies the most-requested path."""
    report = _load_report()
    assert report.get("top_path") == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, "
        f"got {report.get('top_path')!r}"
    )
