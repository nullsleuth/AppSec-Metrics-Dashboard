# AppSec Metrics Dashboard

A lightweight Application Security metrics dashboard that ingests vulnerability data from scanners (Semgrep, Trivy, Manual), tracks severity trends over time, and provides filterable views with CSV export.

Built as a portfolio project demonstrating AppSec tooling skills — aligned with Secure SDLC practices.

---

## Features

- **Summary cards** — Critical / High / Open / Fixed counts at a glance
- **Trend chart** — monthly opened vs closed vs triaged over time
- **Severity donut** — distribution across Critical / High / Medium / Low
- **Source breakdown** — Semgrep vs Trivy vs Manual findings
- **Filterable vuln table** — filter by severity and status
- **CSV export** — one-click download of all findings

---

## Tech Stack

| Layer    | Tech                        |
|----------|-----------------------------|
| Backend  | Python · FastAPI · Uvicorn  |
| Frontend | HTML · React 18 · Recharts  |
| Data     | Mock Semgrep / Trivy output |

---

## Project Structure

```
appsec-dashboard/
├── backend/
│   ├── main.py          # FastAPI app — routes for vulns, summary, trend, export
│   ├── data.py          # Mock vulnerability dataset + aggregation helpers
│   └── requirements.txt
└── frontend/
    └── index.html       # Single-file React dashboard (no build step needed)
```

---

## Setup & Run

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
# API running at http://localhost:8000
```

### 2. Frontend

Just open `frontend/index.html` in your browser.
No build step, no npm — plain HTML file with React loaded via CDN.

---

## API Endpoints

| Method | Endpoint            | Description                         |
|--------|---------------------|-------------------------------------|
| GET    | /api/vulns          | All vulnerabilities (filterable)    |
| GET    | /api/vulns?severity=Critical | Filter by severity          |
| GET    | /api/vulns?status=Open       | Filter by status            |
| GET    | /api/summary        | Counts by severity, status, source  |
| GET    | /api/trend          | Monthly trend data                  |
| GET    | /api/export/csv     | Download all findings as CSV        |

---

## Extending with Real Scanner Data

To plug in real scanner output, replace the `VULNS` list in `backend/data.py`:

**Semgrep JSON output:**
```bash
semgrep --config=auto --json > semgrep_output.json
```
Parse `semgrep_output.json` and map fields to the vuln schema.

**Trivy JSON output:**
```bash
trivy fs . --format json > trivy_output.json
```
Parse `Results[].Vulnerabilities[]` and map to the same schema.

---

## Vulnerability Schema

```json
{
  "id": "VULN-001",
  "title": "SQL Injection in login endpoint",
  "severity": "Critical",
  "status": "Open",
  "source": "Semgrep",
  "file": "auth/login.py",
  "line": 42,
  "cwe": "CWE-89",
  "date_found": "2024-11-01",
  "date_closed": null
}
```

---

## Resume Description

> Built a full-stack Application Security Metrics Dashboard using FastAPI and React. The tool ingests vulnerability findings from Semgrep and Trivy, aggregates them by severity and status, and visualizes trends over time. Includes a filterable vulnerability table, source breakdown, and one-click CSV export — designed to support AppSec teams in tracking SSDLC metrics.
