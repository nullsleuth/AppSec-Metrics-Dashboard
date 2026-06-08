from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
import json
import csv
import io
from data import get_vulnerabilities, get_summary, get_trend

app = FastAPI(title="AppSec Metrics Dashboard")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/vulns")
def list_vulns(severity: str = None, status: str = None):
    vulns = get_vulnerabilities()
    if severity:
        vulns = [v for v in vulns if v["severity"].lower() == severity.lower()]
    if status:
        vulns = [v for v in vulns if v["status"].lower() == status.lower()]
    return vulns

@app.get("/api/summary")
def summary():
    return get_summary()

@app.get("/api/trend")
def trend():
    return get_trend()

@app.get("/api/export/csv")
def export_csv():
    vulns = get_vulnerabilities()
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=vulns[0].keys())
    writer.writeheader()
    writer.writerows(vulns)
    output.seek(0)
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=vulns.csv"}
    )
