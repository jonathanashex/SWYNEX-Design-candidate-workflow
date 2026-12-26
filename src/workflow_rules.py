#!/usr/bin/env python3
"""Proposed workflow rules and source-data audit; Python standard library only."""
from datetime import datetime
from pathlib import Path
import argparse, csv

VALID_STATUSES = {"pending", "open", "closed"}
VALID_ROLES = {"owner", "agent", "requester", "recruiter", "viewer"}

def parse_iso(value):
    if not value:
        return False
    value = value.strip()
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    try:
        datetime.fromisoformat(value)
        return True
    except ValueError:
        return False

def validate_source_record(record):
    errors = []
    required = ("application_id", "role", "status", "submitted_date", "reviewer_role")
    for field in required:
        if not str(record.get(field, "")).strip():
            errors.append(f"{field}: required value is missing")
    if record.get("role") and record["role"] not in {"owner", "agent", "requester"}:
        errors.append("role: unsupported source role")
    if record.get("status") and record["status"] not in VALID_STATUSES:
        errors.append("status: unsupported status")
    if record.get("reviewer_role") and record["reviewer_role"] not in {"recruiter", "viewer"}:
        errors.append("reviewer_role: unsupported reviewer role")
    if record.get("submitted_date") and not parse_iso(record["submitted_date"]):
        errors.append("submitted_date: must be a valid ISO 8601 date/time")
    return errors

def transition(state, action, actor, reason=None, assigned=False):
    """Return (allowed, resulting_state, explanation)."""
    if action == "submit_application" and state == "not_created" and actor == "requester":
        return True, "pending", "Valid Requester submission creates a pending application."
    if action == "start_review" and state == "pending" and actor == "recruiter":
        return True, "open", "Recruiter starts review within assigned/review scope."
    if action == "close_application" and state in {"pending", "open"} and actor == "recruiter":
        if not reason or not reason.strip():
            return False, state, "Closure denied: a closure reason is mandatory."
        return True, "closed", "Recruiter closes the application with a reason."
    if action == "reopen_application" and state == "closed":
        if actor != "owner":
            return False, state, "Reopening denied: Owner role is required."
        if not reason or not reason.strip():
            return False, state, "Reopening denied: a documented reason is mandatory."
        return True, "open", "Owner reopens the application; append a status-history event."
    return False, state, f"Transition denied for actor={actor}, action={action}, state={state}."

def can_add_progress_note(actor, assigned, state):
    return actor == "agent" and assigned and state in {"pending", "open"}

def audit_dataset(input_path, output_path):
    with open(input_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        headers = reader.fieldnames or []
    expected = ["application_id", "role", "status", "submitted_date", "reviewer_role"]
    seen = set()
    results = []
    for line, row in enumerate(rows, start=2):
        issues = validate_source_record(row)
        app_id = row.get("application_id", "")
        duplicate = app_id in seen
        seen.add(app_id)
        if duplicate:
            issues.append("application_id: duplicate identifier")
        results.append({
            "source_row": line,
            "application_id": app_id,
            "valid": "YES" if not issues else "NO",
            "issues": " | ".join(issues)
        })
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["source_row", "application_id", "valid", "issues"])
        writer.writeheader()
        writer.writerows(results)
    return {
        "records": len(rows),
        "headers_match": headers == expected,
        "distinct_application_ids": len(seen),
        "valid_records": sum(x["valid"] == "YES" for x in results),
        "invalid_records": sum(x["valid"] == "NO" for x in results),
        "date_issue_count": sum("submitted_date:" in x["issues"] for x in results),
    }

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    summary = audit_dataset(args.input, args.output)
    print("SWYNEX TASK 01 — DATASET AUDIT")
    for key, value in summary.items():
        print(f"{key}: {value}")
    print("Original input was not modified.")
