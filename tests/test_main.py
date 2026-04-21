import unittest
from src.main import FormaCIOrchestrator

class TestFormaCIOrchestrator(unittest.TestCase):
    def test_audit_fail(self):
        orchestrator = FormaCIOrchestrator()
        res = orchestrator.audit_pipeline({"execution_time_sec": 700, "failure_rate": 0.10})
        self.assertEqual(res["status"], "UNSTABLE")
        self.assertEqual(len(res["findings"]), 2)

    def test_audit_pass(self):
        orchestrator = FormaCIOrchestrator()
        res = orchestrator.audit_pipeline({"execution_time_sec": 300, "failure_rate": 0.02})
        self.assertEqual(res["status"], "HEALTHY")
