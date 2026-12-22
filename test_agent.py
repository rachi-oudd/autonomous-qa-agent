import unittest
from unittest.mock import Mock
from agent import run_agent

PLAN = {"criteria": ["Valid credentials grant access"], "risks": ["Unauthorized access"], "questions": []}
TEST = {"tests": [{"title": "Successful login", "category": "positive", "priority": "High", "steps": ["Submit valid credentials"], "expected": "Access granted", "criterion": "Valid credentials grant access"}]}
PASS = {"revise": False, "gaps": []}
FAIL = {"revise": True, "gaps": ["Missing invalid credentials"]}

class AgentTests(unittest.TestCase):
    def test_normal_flow(self):
        llm = Mock(side_effect=[PLAN, TEST, PASS])
        result = run_agent("Valid credentials grant access", llm)
        self.assertEqual(llm.call_count, 3)
        self.assertEqual(result["tests"][0]["id"], "TC-01")
        self.assertFalse(result["revised"])

    def test_revision_and_final_review(self):
        llm = Mock(side_effect=[PLAN, TEST, FAIL, TEST, PASS])
        result = run_agent("Valid credentials grant access", llm)
        self.assertEqual(llm.call_count, 5)
        self.assertTrue(result["revised"])
        self.assertFalse(result["review"]["revise"])

    def test_revision_is_bounded_even_if_gaps_remain(self):
        llm = Mock(side_effect=[PLAN, TEST, FAIL, TEST, FAIL])
        result = run_agent("Valid credentials grant access", llm)
        self.assertEqual(llm.call_count, 5)
        self.assertTrue(result["review"]["revise"])

    def test_rejects_empty_requirement_before_api(self):
        llm = Mock()
        with self.assertRaises(ValueError):
            run_agent("  ", llm)
        llm.assert_not_called()

    def test_rejects_overlong_requirement(self):
        llm = Mock()
        with self.assertRaises(ValueError):
            run_agent("a"*4001, llm)
        llm.assert_not_called()

    def test_rejects_incorrect_model_output(self):
        llm = Mock(side_effect=[PLAN, {"tests": []}])
        with self.assertRaises(ValueError):
            run_agent("Valid login", llm)

    def test_rejects_non_boolean_review(self):
        llm = Mock(side_effect=[PLAN, TEST, {"revise": "false", "gaps": []}])
        with self.assertRaises(ValueError):
            run_agent("Valid login", llm)

if __name__ == "__main__":
    unittest.main()
