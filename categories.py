# 기술3(지식화): 분류 지식 + 근거 검증 도구
import re

CATEGORIES = {
    "영업/매출": ["계약", "매출", "수주", "영업", "목표", "OKR"],
    "고객/CS": ["CS", "고객", "응대", "문의", "클레임"],
    "인력": ["입사", "퇴사", "채용", "온보딩", "교육", "인력"],
    "비용": ["비용", "예산", "단가", "지출", "원가"],
    "리스크": ["장애", "리스크", "사고", "가동률", "보안"],
}

def categorize(text):
    for cat, kws in CATEGORIES.items():
        if any(k in text for k in kws):
            return cat
    return None

def numbers(text):
    return set(re.findall(r"\d+(?:\.\d+)?%?", text))

def verify_sourced(summary, source):
    # summary 의 모든 숫자가 source 에 존재하면 True (환각 수치 탐지)
    return numbers(summary).issubset(numbers(source))
