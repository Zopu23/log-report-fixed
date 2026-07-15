import json
from pathlib import Path

REPORT = Path("/app/report.json")

# Ground truth for the fixed access.log shipped in the image (6 non-empty
# lines, 3 distinct client IPs, /index.html requested 3 times).
EXPECTED_TOTAL_REQUESTS = 6
EXPECTED_UNIQUE_IPS = 3
EXPECTED_TOP_PATH = "/index.html"


def _load_report():
    return json.loads(REPORT.read_text())


def test_report_exists():
    """The agent must write /app/report.json."""
    assert REPORT.exists(), "no /app/report.json found"


def test_report_has_exact_keys():
    """/app/report.json is a JSON object with exactly the three required keys."""
    data = _load_report()
    assert isinstance(data, dict), "report.json must contain a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        f"unexpected key set: {sorted(data.keys())}"
    )


def test_total_requests():
    """total_requests equals the number of non-empty lines in /app/access.log."""
    data = _load_report()
    assert data["total_requests"] == EXPECTED_TOTAL_REQUESTS, (
        f"total_requests: expected {EXPECTED_TOTAL_REQUESTS}, got {data['total_requests']!r}"
    )


def test_unique_ips():
    """unique_ips equals the number of distinct client IP addresses in the log."""
    data = _load_report()
    assert data["unique_ips"] == EXPECTED_UNIQUE_IPS, (
        f"unique_ips: expected {EXPECTED_UNIQUE_IPS}, got {data['unique_ips']!r}"
    )


def test_top_path():
    """top_path is the most frequently requested path in the log."""
    data = _load_report()
    assert data["top_path"] == EXPECTED_TOP_PATH, (
        f"top_path: expected {EXPECTED_TOP_PATH!r}, got {data['top_path']!r}"
    )


def test_access_log_unmodified():
    """The agent must not modify /app/access.log."""
    lines = [l for l in Path("/app/access.log").read_text().splitlines() if l.strip()]
    assert len(lines) == EXPECTED_TOTAL_REQUESTS, "/app/access.log was modified"
    assert lines[0].startswith('192.168.0.1 - - [16/Jun/2026:10:00:01 +0000]'), (
        "/app/access.log was modified"
    )
