import unittest
from report import build_report
from categories import CATEGORIES

class TestReport(unittest.TestCase):
    def test_no_missing_category(self):
        rows, issues = build_report()
        self.assertEqual({c for c, _ in rows}, set(CATEGORIES))  # 5칸 누락 0

    def test_no_issue(self):
        rows, issues = build_report()
        self.assertEqual(issues, [])                             # 환각·분류실패 0
