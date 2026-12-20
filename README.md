# Swynex Internship — Task 01: Design Candidate Workflow

**Status:** Proposed design and executed validation package  
**Prepared:** 20 December 2026  
**Context:** Simulated recruitment portal; fictional practice data only.

## Objective
Map candidate/recruiter interaction, application states and transition permissions. The official materials require a workflow and schema, at least three validation cases with expected and observed results plus evidence, and reproducible documentation.

## Interpretation
The task leaves business meanings and file formats unspecified. This package therefore records conservative assumptions in `design/assumptions-register.csv`. They are proposed interpretations, not confirmed Swynex policy.

The state machine models an **application lifecycle**, not a separate candidate-account or recruiter-account lifecycle. The `role` values owner/agent/requester are retained as opaque fictional classifications; their meaning is not defined and they are not used for authorization. `reviewer_role` values recruiter/viewer are treated as reviewer categories.

## Deliverables
- `design/candidate-workflow.drawio` — editable diagrams.net source.
- `design/candidate-workflow.png` — diagram preview.
- `design/transition-permissions.csv` — allowed and denied transitions.
- `design/application-schema.csv` — five-field logical schema.
- `design/assumptions-register.csv` — assumptions and rationale.
- `docs/requirements-traceability.csv` — requirements mapped to evidence.
- `docs/data-quality-report.md` — source data audit findings.
- `validation/validation-results.csv` — five test scenarios and observed results.
- `validation/dataset-audit.csv` — row-level source audit.
- `src/validate_workflow.py` and `tests/` — standard-library validator and tests.
- `output/workflow-and-schema.pdf` — consolidated reviewer report.
- `output/candidate-workflow.pdf` — diagram-only PDF.

## Proposed workflow
- Candidate submits; application enters `pending`.
- Recruiter may start review: `pending` → `open`.
- Recruiter may close: `pending` → `closed` or `open` → `closed`.
- Viewer is read-only.
- Candidate cannot directly change recruiter-controlled status.
- `closed` is terminal.
- No approved/rejected/shortlisted/interview states are invented.

## Schema and data quality
The schema preserves all five source fields. The dictionary says `submitted_date` is ISO date/time, but all 24 sample values are placeholders. They are preserved and flagged, not silently repaired. Synthetic ISO timestamps are used only in tests.

## Tools
diagrams.net/draw.io for diagram; Python 3.9+ (3.10+ recommended) for validation; CSV/Markdown for working documents; PDF for reviewer output. No database, backend, real account or production environment is used.

## Reproduce
Run from this directory:

```bash
python -m unittest discover -s tests -v
python src/validate_workflow.py --input input/practice-data.csv --output validation/dataset-audit.csv
```

The audit writes a row-level CSV and does not modify the supplied input.

## Original-to-output process
1. Preserve the supplied PDFs and CSVs in `input/`.
2. Inspect practice data and dictionary.
3. Record assumptions.
4. Design state machine and permission matrix.
5. Specify the five-field schema.
6. Run tests and source-data audit.
7. Record observed outcomes and evidence.
8. Review traceability and limitations.

## Limitations / open questions
1. Exact meanings of pending/open/closed are not defined by Swynex.
2. The business meaning of owner/agent/requester is not defined.
3. It is unclear whether reviewer_role means assigned reviewer or action performer.
4. Candidate editing, withdrawal, reopening, rejection, approval and interview stages are not specified.
5. The submitted_date description conflicts with all sample values.
6. No entity relationships are supplied; no ERD or physical database design is invented.
7. If Swynex clarifies any rule, update assumptions, diagram, permissions, tests and report together.

## Submission checklist
- [x] Workflow and schema included.
- [x] Editable diagram source included.
- [x] Original input files retained.
- [x] Assumptions and limitations documented.
- [x] Five validation cases included with expected/observed outcomes.
- [x] Test logs and dataset audit included.
- [x] Reproduction commands documented.
- [x] Synthetic data only; no credentials or production access.

Before submitting, open the `.drawio` file in diagrams.net and inspect the rendering. Review the PDF and CSVs, then share the ZIP or repository link requested by the internship coordinator.
