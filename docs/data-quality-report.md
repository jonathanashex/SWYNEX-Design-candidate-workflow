# Supplied practice-data quality review

- Records: **24**
- Fields: **5**
- Application IDs: 24 distinct IDs; no duplicates observed.
- `role` distribution: `{'owner': 10, 'agent': 8, 'requester': 6}`
- `status` distribution: `{'pending': 10, 'closed': 5, 'open': 9}`
- `reviewer_role` distribution: `{'recruiter': 15, 'viewer': 9}`
- `submitted_date` distribution: `{'Submitted Date 1': 5, 'Submitted Date 2': 5, 'Submitted Date 3': 5, 'Submitted Date 4': 5, 'Submitted Date 5': 4}`

## Date-format discrepancy

The data dictionary defines `submitted_date` as ISO date/time, but every supplied value is a placeholder (`Submitted Date 1` through `Submitted Date 5`). The validator flags all 24 values as invalid ISO 8601 date/time values. The original CSV is preserved unchanged; no dates are guessed or replaced. Synthetic ISO timestamps appear only in test fixtures.
