import unittest
from maintenance.workflow import plan, review


class WorkflowTests(unittest.TestCase):
    def test_retrieval(self):
        p = plan("Motor 01", ["Elevated vibration near bearing"])
        self.assertEqual(p.references, ["M01"])
        self.assertEqual(p.status, "pending human review")

    def test_unknown_fallback(self):
        p = plan("Asset", ["Unusual sound"])
        self.assertEqual(p.references, [])
        self.assertIn("qualified", p.recommendations[0])

    def test_urgent(self):
        self.assertEqual(plan("Pump", ["Critical temperature"]).priority, "urgent human review")

    def test_review(self):
        p = plan("Pump", ["Temperature high"])
        self.assertEqual(review(p, "approved", "Checked")["status"], "approved")
        with self.assertRaises(ValueError):
            review(p, "approved", "")

    def test_invalid_input(self):
        with self.assertRaises(ValueError):
            plan("Motor", [])
