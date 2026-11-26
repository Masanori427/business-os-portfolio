import unittest
from examples.triage import propose, ticket_draft, Proposal
from examples.evaluate import run
from examples.triage import baseline

class TriageTests(unittest.TestCase):
    def test_baseline(self):
        self.assertEqual(propose("password expired").route, "access")
    def test_ambiguous(self):
        self.assertEqual(propose("laptop login").route, "manual_review")
    def test_invalid_route(self):
        self.assertEqual(propose("hello", lambda _: {"route": "admin", "reason": "x"}).route, "manual_review")
    def test_exception(self):
        def broken(_):
            raise RuntimeError()
        self.assertEqual(propose("hello", broken).route, "manual_review")
    def test_empty(self):
        self.assertEqual(propose("").route, "manual_review")
    def test_approval(self):
        p = Proposal("access", "example")
        self.assertIsNone(ticket_draft(p))
        self.assertIsNone(ticket_draft(p, 1))
        self.assertEqual(ticket_draft(p, True), {"route": "access", "status": "draft"})
        self.assertIsNone(ticket_draft(Proposal("manual_review", "unknown"), True))
    def test_fixture(self):
        result = run(baseline)
        self.assertEqual(result["count"], 6)
        self.assertEqual(result["accuracy"], 1.0)

if __name__ == "__main__":
    unittest.main()
