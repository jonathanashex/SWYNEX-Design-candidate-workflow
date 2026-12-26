# Design decision log — Revision 2

| ID | Decision | Rationale |
|---|---|---|
| D-01 | Use Requester as the candidate-facing role. | Requester creates requests and tracks status; Candidate is the task's external actor label. |
| D-02 | Model all five advisor-suggested roles in a role catalogue. | Owner, Agent, Requester, Recruiter and Viewer have distinct responsibilities. |
| D-03 | Separate Agent progress notes from Recruiter decisions. | Prevents operational handling from silently becoming recruitment authority. |
| D-04 | Use pending, open and closed as the lifecycle states. | Matches the advisor's suggested status vocabulary and supplied data. |
| D-05 | Permit closed → open only for Owner and require a reason. | Advisor permits justified reopening; Owner has administrative control. |
| D-06 | Store every transition in append-only status history. | Provides accountability and supports review/audit. |
| D-07 | Store closure reason separately from status. | Outcome reason is not itself a lifecycle state. |
| D-08 | Use normalized RBAC tables and explicit foreign keys. | Supports multiple roles per user and permission changes without hard-coded role logic. |
| D-09 | Store document metadata in DB and binary content in protected storage. | Keeps relational storage focused on searchable metadata. |
| D-10 | Preserve the supplied 24-row CSV unchanged. | The date field contains placeholders inconsistent with the dictionary; no dates are guessed. |
| D-11 | Use a database-neutral logical design. | Advisor allows MySQL or PostgreSQL; no engine selected. |
| D-12 | Treat the CSV as sample/audit input, not a relational import script. | It has no user IDs or relationship keys. |
