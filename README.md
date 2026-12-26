# SWYNEX Technologies — Internship Task 01
## Candidate Workflow Design & Relational Data Model

**Revision:** 2 — advisor clarification incorporated  
**Prepared:** 26 December 2026  
**Scope:** Simulated recruitment portal; synthetic practice data only.

## Purpose
Design a candidate application lifecycle, define role permissions, model the relational data structure, and demonstrate validation with reproducible evidence.

## What changed in Revision 2
- Incorporated the advisor's five suggested roles: Owner, Agent, Requester, Recruiter and Viewer.
- Mapped Candidate to the Requester role as an explicit design assumption.
- Replaced the earlier field-only schema with a normalized ER model and full data dictionary.
- Added user-role assignments, application ownership/assignment, status history, progress notes and supporting documents.
- Added a justified reopening path: only Owner can reopen a Closed application, and a reason is mandatory.
- Distinguished Agent progress updates from Recruiter recruitment decisions.
- Expanded validation to cover role permissions, assignment scope, normal transitions and reopening controls.
- Preserved the original 24-row synthetic practice CSV and documented its date-format issue.

## Main deliverables
| Artifact | Location |
|---|---|
| Consolidated report | `output/task-01-design-report.pdf` |
| Candidate workflow diagram | `output/candidate-workflow.pdf` |
| ER diagram | `output/entity-relationship-diagram.pdf` |
| Editable workflow diagram | `design/candidate-workflow.drawio` |
| Editable ER diagram | `design/entity-relationship-diagram.drawio` |
| Diagram previews | `design/*.png` |
| Data dictionary | `design/data-dictionary.csv` |
| Entity/table summary | `design/entity-summary.csv` |
| Role permission matrix | `design/role-permissions.csv` |
| Transition rules | `design/transition-permissions.csv` |
| Assumptions register | `design/assumptions-register.csv` |
| Decision log | `docs/decision-log.md` |
| Validation results | `validation/validation-results.csv` |
| Dataset audit | `validation/dataset-audit.csv` |
| Validator and tests | `src/` and `tests/` |

## Proposed workflow
1. A Requester (candidate) submits an application.
2. The system validates required fields and supporting information.
3. If validation fails, the submission is not created and the requester receives field-level feedback.
4. If valid, the application is created as `pending`.
5. A Recruiter reviews the application and may move it to `open` for processing or `closed` with a recorded reason.
6. An Agent may work on records assigned to them and add progress notes; Agents do not make recruitment decisions or change lifecycle status in this proposal.
7. A Recruiter may close a `pending` or `open` application with a reason.
8. An Owner may reopen a `closed` application to `open` only with a documented reason. The history is retained.
9. A Viewer can read permitted records but cannot mutate them.

## Roles and scope
- **Owner:** platform administration, role assignment, record assignment, oversight and justified reopening.
- **Agent:** handles assigned records and records progress notes.
- **Requester (Candidate):** submits an application and tracks their own application.
- **Recruiter:** reviews candidate information, manages recruitment decisions and performs normal status transitions.
- **Viewer:** read-only access.

Authorization is enforced by the application service/API, not merely by hiding UI controls. An Agent is restricted to assigned applications. A Requester sees only their own application(s). A Recruiter sees the review queue and records assigned to their recruitment scope. Viewer scope is read-only and should be configured by the Owner.

## Status model
- `pending`: submitted and awaiting review or assignment.
- `open`: accepted for active processing/review.
- `closed`: resolved; closure reason is mandatory.
- `closed → open`: allowed only for Owner with a documented reason.

The status remains one of the three supplied lifecycle values. Rejected, withdrawn, completed and duplicate are represented as closure reasons, not additional statuses. This keeps workflow state separate from business outcome.

## Data model
The proposed normalized relational design contains:
1. `users`
2. `roles`
3. `permissions`
4. `user_roles`
5. `role_permissions`
6. `applications`
7. `application_status_history`
8. `application_notes`
9. `application_documents`

The ER diagram and data dictionary define primary keys, foreign keys, data types, uniqueness, nullability and relationships. The design is database-neutral but uses portable SQL types and can be implemented in MySQL or PostgreSQL.

## Source-data quality
The supplied practice dataset has 24 records and five fields. The 24 `application_id` values are unique. All 24 `submitted_date` values are placeholders (`Submitted Date 1` through `Submitted Date 5`) despite the dictionary specifying ISO date/time. The original source is preserved unchanged; no dates were invented. Synthetic ISO timestamps are used only in automated tests.

The source field `role` is interpreted using the advisor's suggested Owner, Agent and Requester roles. `reviewer_role` uses Recruiter and Viewer. Because the CSV does not identify a specific user ID or explicit foreign-key relationship, this mapping is a logical interpretation rather than a direct row-to-user import.

## Validation
Run from the repository root:

```bash
python3 -m unittest discover -s tests -v
python3 src/audit_dataset.py --input input/practice-data.csv --output validation/dataset-audit.csv
```

The automated suite tests required fields, candidate submission, Recruiter transitions, Agent assignment scope, Viewer read-only access, Requester restrictions, closure reasons, and Owner-only reopening. The data audit reads but never modifies the source CSV.

## Assumptions and limitations
- Candidate is represented by the Requester role.
- A candidate account is represented by a `users` row with a Requester role assignment.
- A submitted application enters `pending`; no separate draft status is introduced because the supplied lifecycle values are Pending, Open and Closed.
- Recruiter is responsible for normal recruitment decisions and status changes.
- Agent contributes progress notes on assigned applications but does not make final recruitment decisions.
- Owner may reopen a closed record only with a reason; this is justified by the advisor's permission to include reopening when documented.
- Closure reason is stored separately from status.
- Supporting document metadata is stored in the database; binary files are stored in protected object/file storage. No storage provider is assumed.
- Authentication implementation, retention periods, notification rules, interview stages, scoring criteria, and detailed recruitment outcomes are outside this design task and require confirmation.
- The supplied CSV lacks user IDs and relationship keys; its records are not loaded into the proposed relational schema.

## Reproducibility
Python 3 standard library only. No database server, external package, real candidate information, or production access is required.
