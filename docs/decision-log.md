# Design decision log

| ID | Decision | Rationale |
|---|---|---|
| D-01 | Model application lifecycle, not account lifecycle. | Supplied records are application-centric. |
| D-02 | Use a UML state machine plus a transition-permissions table. | Task asks for states and transition permissions. |
| D-03 | Use a field-level logical schema, not an ERD. | No relationships or database engine are specified. |
| D-04 | Treat closed as terminal. | No reopening policy is supplied. |
| D-05 | Treat viewer as read-only. | Least-privilege interpretation. |
| D-06 | Preserve placeholder dates and flag them. | Data dictionary and sample conflict. |
| D-07 | Use Python standard library for repeatable validation. | No external dependency required. |
