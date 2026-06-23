import unittest
from categories import categorize, verify_sourced, CATEGORIES

class TestCategorize(unittest.TestCase):
    def test_each_memo_maps(self):
        self.assertEqual(categorize("월 매출 목표 80% 달성"), "영업/매출")
        self.assertEqual(categorize("CS 문의 12% 증가"), "고객/CS")
        self.assertEqual(categorize("신입 2명 입사"), "인력")
        self.assertEqual(categorize("클라우드 비용 7% 상승"), "비용")
        self.assertEqual(categorize("결제 모듈 장애 0건"), "리스크")

    def test_verify_sourced_detects_fabrication(self):
        # 999는 원문에 없음 → 환각 탐지
        self.assertFalse(verify_sourced("매출 80% 달성, 추가 999건", "매출 80% 달성"))
        self.assertTrue(verify_sourced("매출 80% 달성", "월 매출 목표의 80% 달성"))
