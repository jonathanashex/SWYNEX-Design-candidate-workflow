import sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from workflow_rules import transition, can_add_progress_note, validate_source_record

VALID = {
    "application_id": "APPLICATION-SYN-0001",
    "role": "requester",
    "status": "pending",
    "submitted_date": "2026-12-20T10:30:00Z",
    "reviewer_role": "recruiter",
}

class CandidateWorkflowTests(unittest.TestCase):
    def test_t01_requester_submission_creates_pending(self):
        allowed, state, _ = transition("not_created", "submit_application", "requester")
        self.assertTrue(allowed); self.assertEqual(state, "pending")

    def test_t02_missing_application_id_is_rejected(self):
        row = dict(VALID); row["application_id"] = ""
        self.assertIn("application_id: required value is missing", validate_source_record(row))

    def test_t03_recruiter_starts_review(self):
        allowed, state, _ = transition("pending", "start_review", "recruiter")
        self.assertTrue(allowed); self.assertEqual(state, "open")

    def test_t04_viewer_cannot_start_review(self):
        allowed, state, _ = transition("pending", "start_review", "viewer")
        self.assertFalse(allowed); self.assertEqual(state, "pending")

    def test_t05_agent_can_add_note_only_to_assigned_active_record(self):
        self.assertTrue(can_add_progress_note("agent", True, "open"))
        self.assertFalse(can_add_progress_note("agent", False, "open"))
        self.assertFalse(can_add_progress_note("agent", True, "closed"))

    def test_t06_agent_cannot_change_lifecycle_status(self):
        allowed, state, _ = transition("pending", "start_review", "agent")
        self.assertFalse(allowed); self.assertEqual(state, "pending")

    def test_t07_recruiter_closes_with_reason(self):
        allowed, state, _ = transition("open", "close_application", "recruiter", reason="completed")
        self.assertTrue(allowed); self.assertEqual(state, "closed")

    def test_t08_recruiter_cannot_close_without_reason(self):
        allowed, state, msg = transition("open", "close_application", "recruiter")
        self.assertFalse(allowed); self.assertEqual(state, "open")
        self.assertIn("reason", msg)

    def test_t09_owner_can_reopen_closed_with_reason(self):
        allowed, state, _ = transition("closed", "reopen_application", "owner", reason="appeal accepted")
        self.assertTrue(allowed); self.assertEqual(state, "open")

    def test_t10_recruiter_cannot_reopen_closed(self):
        allowed, state, _ = transition("closed", "reopen_application", "recruiter", reason="review")
        self.assertFalse(allowed); self.assertEqual(state, "closed")

    def test_t11_owner_cannot_reopen_without_reason(self):
        allowed, state, msg = transition("closed", "reopen_application", "owner")
        self.assertFalse(allowed); self.assertEqual(state, "closed")
        self.assertIn("reason", msg)

    def test_t12_requester_cannot_change_status(self):
        allowed, state, _ = transition("pending", "start_review", "requester")
        self.assertFalse(allowed); self.assertEqual(state, "pending")

    def test_t13_placeholder_date_is_invalid(self):
        row = dict(VALID); row["submitted_date"] = "Submitted Date 1"
        self.assertTrue(any("ISO 8601" in e for e in validate_source_record(row)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
