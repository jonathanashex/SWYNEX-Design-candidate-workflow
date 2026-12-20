#!/usr/bin/env python3
"""Read-only data and transition validation for Swynex Task 01 (standard library only)."""
import argparse, csv
from datetime import datetime
from pathlib import Path

REQUIRED = ["application_id","role","status","submitted_date","reviewer_role"]
ROLES = {"owner","agent","requester"}
STATUSES = {"pending","open","closed"}
REVIEWERS = {"recruiter","viewer"}

def is_iso_datetime(value):
    if not value: return False
    v=value.strip()
    if v.endswith("Z"): v=v[:-1]+"+00:00"
    try: datetime.fromisoformat(v); return True
    except ValueError: return False

def validate_application(record):
    errors=[]
    for field in REQUIRED:
        if not str(record.get(field,"")).strip():
            errors.append(f"{field}: required value is missing")
    if record.get("role","").strip() and record["role"].strip() not in ROLES:
        errors.append(f"role: unsupported value {record['role']!r}")
    if record.get("status","").strip() and record["status"].strip() not in STATUSES:
        errors.append(f"status: unsupported value {record['status']!r}")
    if record.get("reviewer_role","").strip() and record["reviewer_role"].strip() not in REVIEWERS:
        errors.append(f"reviewer_role: unsupported value {record['reviewer_role']!r}")
    if record.get("submitted_date","").strip() and not is_iso_datetime(record["submitted_date"]):
        errors.append("submitted_date: must be a valid ISO 8601 date/time")
    return errors

def transition(current_state, action, actor):
    rules={
      ("not_created","submit_application","candidate"):("pending","Candidate may submit an application."),
      ("pending","start_review","recruiter"):("open","Recruiter may start review."),
      ("pending","close_application","recruiter"):("closed","Recruiter may close a pending application."),
      ("open","close_application","recruiter"):("closed","Recruiter may close an application under review.")
    }
    if current_state=="closed":
        return False,current_state,"Closed is terminal under assumption A-05."
    if (current_state,action,actor) in rules:
        state,msg=rules[(current_state,action,actor)]
        return True,state,msg
    return False,current_state,f"Transition denied: no permission rule for actor={actor}, action={action}, state={current_state}."

def audit(input_path,output_path):
    with open(input_path,newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f); records=list(reader); headers=reader.fieldnames or []
    results=[]
    for line,row in enumerate(records,start=2):
        errors=validate_application(row)
        results.append({"source_row":line,"application_id":row.get("application_id",""),
                        "valid":"YES" if not errors else "NO","issues":" | ".join(errors)})
    Path(output_path).parent.mkdir(parents=True,exist_ok=True)
    with open(output_path,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=["source_row","application_id","valid","issues"])
        w.writeheader(); w.writerows(results)
    return {"records":len(records),"headers_match":headers==REQUIRED,
            "valid_records":sum(x["valid"]=="YES" for x in results),
            "invalid_records":sum(x["valid"]=="NO" for x in results),
            "date_issue_count":sum("submitted_date:" in x["issues"] for x in results)}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--input",required=True); p.add_argument("--output",required=True)
    a=p.parse_args(); result=audit(a.input,a.output)
    print("SWYNEX TASK 01 — INPUT DATA AUDIT")
    for k,v in result.items(): print(f"{k}: {v}")
    print("Source data was not modified or silently repaired.")
