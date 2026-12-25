import unittest
from evaluator import evaluate_result, evaluate_task

class EvaluatorTests(unittest.TestCase):
    def test_high_score(self):
        item = {"title":"Official","url":"https://example.org","relevance":5,"credibility":5,
                "freshness":5,"locale_fit":5,"evidence":"official source"}
        self.assertEqual(evaluate_result(item)["weighted_score"], 100.0)

    def test_low_locale_flag(self):
        item = {"title":"Other region","url":"https://example.org","relevance":4,"credibility":4,
                "freshness":4,"locale_fit":0,"evidence":"wrong region"}
        self.assertIn("possible_locale_mismatch", evaluate_result(item)["uncertainty_flags"])

    def test_invalid_score_rejected(self):
        item = {"title":"Bad","url":"https://example.org","relevance":6,"credibility":4,
                "freshness":4,"locale_fit":4}
        with self.assertRaises(ValueError):
            evaluate_result(item)

    def test_task_sorts_results(self):
        task = {"task_id":"t1","query":"test","results":[
            {"title":"low","url":"u1","relevance":1,"credibility":1,"freshness":1,"locale_fit":1},
            {"title":"high","url":"u2","relevance":5,"credibility":5,"freshness":5,"locale_fit":5}
        ]}
        output = evaluate_task(task)
        self.assertEqual(output["evaluated_results"][0]["title"], "high")

if __name__ == "__main__":
    unittest.main()
