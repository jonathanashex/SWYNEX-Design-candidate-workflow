# Advisor clarification — requirements baseline

The advisor confirmed the following:

1. Workflow may be a process flowchart, UML State Machine Diagram or BPMN diagram. It must show decision points, responsible roles and status transitions.
2. Schema should include both an ER diagram and a data dictionary with entities, attributes, data types, primary keys, foreign keys and relationships.
3. Tools and formats are flexible (for example draw.io, Lucidchart, Excel, MySQL or PostgreSQL).
4. Suggested roles:
   - Owner: overall management and administrative control.
   - Agent: handles assigned records and updates progress.
   - Requester: creates requests and tracks status.
   - Recruiter: reviews candidate information and manages recruitment-related decisions.
   - Viewer: read-only access.
5. Suggested lifecycle: Pending → Open → Closed. Additional transitions, including reopening a closed record, are allowed when justified.
6. Assumptions, decisions, validation results and limitations should be documented.

This clarification supersedes the earlier conservative assumptions where the earlier design treated role meanings as undefined or excluded an ERD. The revised design below remains a proposed solution for a simulated recruitment portal, not a claim about SWYNEX's production system.
