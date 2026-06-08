from datetime import date

VULNS = [
    {"id": "VULN-001", "title": "SQL Injection in login endpoint", "severity": "Critical", "status": "Open", "source": "Semgrep", "file": "auth/login.py", "line": 42, "cwe": "CWE-89", "date_found": "2024-11-01", "date_closed": None},
    {"id": "VULN-002", "title": "Hardcoded AWS secret key", "severity": "Critical", "status": "Fixed", "source": "Trivy", "file": "config/settings.py", "line": 17, "cwe": "CWE-798", "date_found": "2024-11-03", "date_closed": "2024-11-10"},
    {"id": "VULN-003", "title": "XSS via unsanitized user input", "severity": "High", "status": "Open", "source": "Semgrep", "file": "views/profile.py", "line": 88, "cwe": "CWE-79", "date_found": "2024-11-05", "date_closed": None},
    {"id": "VULN-004", "title": "Insecure deserialization in API", "severity": "High", "status": "Triaged", "source": "Manual", "file": "api/v1/data.py", "line": 210, "cwe": "CWE-502", "date_found": "2024-11-07", "date_closed": None},
    {"id": "VULN-005", "title": "Path traversal in file upload", "severity": "High", "status": "Fixed", "source": "Semgrep", "file": "utils/upload.py", "line": 55, "cwe": "CWE-22", "date_found": "2024-11-08", "date_closed": "2024-11-15"},
    {"id": "VULN-006", "title": "Missing rate limiting on auth", "severity": "Medium", "status": "Open", "source": "Manual", "file": "auth/views.py", "line": 30, "cwe": "CWE-307", "date_found": "2024-11-10", "date_closed": None},
    {"id": "VULN-007", "title": "JWT algorithm confusion", "severity": "High", "status": "Open", "source": "Semgrep", "file": "auth/tokens.py", "line": 19, "cwe": "CWE-327", "date_found": "2024-11-12", "date_closed": None},
    {"id": "VULN-008", "title": "Outdated dependency: lodash 4.17.11", "severity": "Medium", "status": "Fixed", "source": "Trivy", "file": "package.json", "line": 12, "cwe": "CWE-1395", "date_found": "2024-11-13", "date_closed": "2024-11-18"},
    {"id": "VULN-009", "title": "CORS wildcard misconfiguration", "severity": "Medium", "status": "Triaged", "source": "Manual", "file": "app.py", "line": 8, "cwe": "CWE-346", "date_found": "2024-11-14", "date_closed": None},
    {"id": "VULN-010", "title": "Sensitive data in logs", "severity": "Low", "status": "Open", "source": "Semgrep", "file": "utils/logger.py", "line": 61, "cwe": "CWE-532", "date_found": "2024-11-15", "date_closed": None},
    {"id": "VULN-011", "title": "Missing HSTS header", "severity": "Low", "status": "Fixed", "source": "Manual", "file": "middleware.py", "line": 4, "cwe": "CWE-319", "date_found": "2024-11-16", "date_closed": "2024-11-20"},
    {"id": "VULN-012", "title": "Command injection in shell exec", "severity": "Critical", "status": "Triaged", "source": "Semgrep", "file": "jobs/runner.py", "line": 77, "cwe": "CWE-78", "date_found": "2024-11-18", "date_closed": None},
    {"id": "VULN-013", "title": "Weak password hashing (MD5)", "severity": "High", "status": "Fixed", "source": "Semgrep", "file": "auth/utils.py", "line": 33, "cwe": "CWE-916", "date_found": "2024-11-20", "date_closed": "2024-11-25"},
    {"id": "VULN-014", "title": "SSRF in webhook handler", "severity": "High", "status": "Open", "source": "Manual", "file": "api/webhooks.py", "line": 102, "cwe": "CWE-918", "date_found": "2024-11-22", "date_closed": None},
    {"id": "VULN-015", "title": "Exposed debug endpoint in prod", "severity": "Medium", "status": "Fixed", "source": "Manual", "file": "app.py", "line": 200, "cwe": "CWE-215", "date_found": "2024-11-23", "date_closed": "2024-11-27"},
]

TREND = [
    {"month": "Jul", "opened": 3, "closed": 1, "triaged": 1},
    {"month": "Aug", "opened": 5, "closed": 2, "triaged": 2},
    {"month": "Sep", "opened": 4, "closed": 3, "triaged": 1},
    {"month": "Oct", "opened": 6, "closed": 4, "triaged": 2},
    {"month": "Nov", "opened": 15, "closed": 7, "triaged": 3},
    {"month": "Dec", "opened": 8, "closed": 6, "triaged": 2},
]

def get_vulnerabilities():
    return VULNS

def get_summary():
    total = len(VULNS)
    by_severity = {}
    by_status = {}
    by_source = {}
    for v in VULNS:
        by_severity[v["severity"]] = by_severity.get(v["severity"], 0) + 1
        by_status[v["status"]] = by_status.get(v["status"], 0) + 1
        by_source[v["source"]] = by_source.get(v["source"], 0) + 1
    return {
        "total": total,
        "by_severity": by_severity,
        "by_status": by_status,
        "by_source": by_source,
    }

def get_trend():
    return TREND
