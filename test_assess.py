"""Unit tests for the scoring, tiering and decision rules. Run: python -m unittest"""
import unittest

import assess


def q(id_, weight, domain="Test"):
    return {"id": id_, "domain": domain, "question": "?", "iso27001_ref": "", "regulation_ref": "",
            "weight": str(weight), "evidence_expected": ""}


def a(id_, answer, evidence):
    return {"id": id_, "answer": answer, "evidence_status": evidence, "evidence_reviewed": "",
            "assessor_comment": "", "required_action": ""}


class Tiering(unittest.TestCase):
    def supplier(self, d, acc, imp, crit="No"):
        return {"data_sensitivity": str(d), "access_level": str(acc), "business_impact": str(imp),
                "critical_function": crit}

    def test_critical_function_is_always_tier_1(self):
        self.assertEqual(assess.tier(self.supplier(0, 0, 1, "Yes"))[1], 1)

    def test_thresholds(self):
        self.assertEqual(assess.tier(self.supplier(3, 2, 2))[1], 1)  # 7
        self.assertEqual(assess.tier(self.supplier(2, 2, 2))[1], 2)  # 6
        self.assertEqual(assess.tier(self.supplier(2, 1, 1))[1], 2)  # 4
        self.assertEqual(assess.tier(self.supplier(1, 1, 1))[1], 3)  # 3


class Scoring(unittest.TestCase):
    def test_declared_yes_counts_less_than_verified_yes(self):
        rows = assess.score([q("A", 2), q("B", 2)], [a("A", "Yes", "Verified"), a("B", "Yes", "Declared")])
        self.assertEqual(rows[0]["points"], 1.0)
        self.assertEqual(rows[1]["points"], 0.6)

    def test_severity_from_weight_and_gap(self):
        rows = assess.score(
            [q("A", 3), q("B", 3), q("C", 2), q("D", 1)],
            [a("A", "No", "None"), a("B", "Yes", "Declared"), a("C", "Partial", "Verified"), a("D", "Partial", "Verified")],
        )
        self.assertEqual([r["severity"] for r in rows], ["High", "Medium", "Medium", "Low"])

    def test_not_applicable_is_left_out_of_the_score(self):
        rows = assess.score([q("A", 3), q("B", 1)], [a("A", "Yes", "Verified"), a("B", "N/A", "None")])
        self.assertEqual(assess.pct(rows), 100)

    def test_bad_input_is_rejected(self):
        with self.assertRaises(SystemExit):
            assess.score([q("A", 2)], [a("A", "Maybe", "Verified")])
        with self.assertRaises(SystemExit):
            assess.score([q("A", 2)], [a("A", "Yes", "None")])
        with self.assertRaises(SystemExit):
            assess.score([q("A", 2), q("B", 2)], [a("A", "Yes", "Verified")])


class Decision(unittest.TestCase):
    def test_critical_no_blocks_approval(self):
        rows = assess.score([q("A", 3)] + [q(f"X{i}", 3) for i in range(9)],
                            [a("A", "No", "None")] + [a(f"X{i}", "Yes", "Verified") for i in range(9)])
        self.assertEqual(assess.decision(rows, assess.pct(rows))[0], "Not approved")

    def test_high_finding_gives_conditions(self):
        rows = assess.score([q("A", 2)] + [q(f"X{i}", 3) for i in range(9)],
                            [a("A", "No", "None")] + [a(f"X{i}", "Yes", "Verified") for i in range(9)])
        self.assertEqual(assess.decision(rows, assess.pct(rows))[0], "Approved with conditions")

    def test_clean_supplier_is_approved(self):
        rows = assess.score([q("A", 3)], [a("A", "Yes", "Verified")])
        self.assertEqual(assess.decision(rows, assess.pct(rows))[0], "Approved")


class RiskRegister(unittest.TestCase):
    def test_levels(self):
        self.assertEqual(assess.level(1, 3), "Low")
        self.assertEqual(assess.level(2, 2), "Medium")
        self.assertEqual(assess.level(2, 4), "High")
        self.assertEqual(assess.level(3, 4), "Critical")

    def test_sample_register_meets_the_risk_criteria(self):
        questions = assess.read(assess.ROOT / "questionnaire.csv")
        risks = assess.load_risks(assess.ROOT / "risks" / "clarivo-hr.csv", questions)
        self.assertTrue(all(r["residual_level"] in {"Low", "Medium"} for r in risks))


if __name__ == "__main__":
    unittest.main()
