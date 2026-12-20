import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from validate_workflow import validate_application, transition

VALID={"application_id":"APPLICATION-SYN-0001","role":"owner","status":"pending",
       "submitted_date":"2026-12-20T10:30:00Z","reviewer_role":"recruiter"}

class WorkflowTests(unittest.TestCase):
    def test_t01_normal_candidate_submission(self):
        self.assertEqual(validate_application(VALID),[])
        allowed,state,_=transition("not_created","submit_application","candidate")
        self.assertTrue(allowed); self.assertEqual(state,"pending")
    def test_t02_missing_application_id(self):
        r=dict(VALID); r["application_id"]=""
        self.assertIn("application_id: required value is missing",validate_application(r))
    def test_t03_viewer_cannot_start_review(self):
        allowed,state,msg=transition("pending","start_review","viewer")
        self.assertFalse(allowed); self.assertEqual(state,"pending")
        self.assertIn("Transition denied",msg)
    def test_t04_placeholder_date_is_invalid(self):
        r=dict(VALID); r["submitted_date"]="Submitted Date 1"
        self.assertTrue(any("ISO 8601" in e for e in validate_application(r)))
    def test_t05_closed_is_terminal(self):
        allowed,state,msg=transition("closed","reopen_application","recruiter")
        self.assertFalse(allowed); self.assertEqual(state,"closed")
        self.assertIn("terminal",msg)

if __name__=="__main__": unittest.main(verbosity=2)
