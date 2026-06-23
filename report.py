# 기술1(초기 프롬프트): 자기점검(CoT) 내장 주간보고 생성기
# LLM 호출 대신, 통제 로직(분류·근거검증)을 규칙으로 구현해 오프라인 검증 가능하게 함.
from reader import read_folder
from categories import categorize, verify_sourced, CATEGORIES

def build_report(folder="data/weekly_memos"):
    memos = read_folder(folder)
    rows, issues = [], []
    for name, text in sorted(memos.items()):
        text = text.strip()
        cat = categorize(text)
        if cat is None:                       # 분류 실패
            issues.append(f"분류 실패: {name}")
            continue
        summary = text                        # 요약(여기선 원문 사용)
        if not verify_sourced(summary, text): # 자기점검: 근거 없는 수치 차단
            issues.append(f"근거 없는 수치: {name}")
        rows.append((cat, summary))
    present = {c for c, _ in rows}
    missing = [c for c in CATEGORIES if c not in present]
    if missing:
        issues.append("누락 카테고리: " + ", ".join(missing))
    return rows, issues

def render(rows):
    out = ["| 구분 | 주요 내용 |", "|---|---|"]
    for c, s in rows:
        out.append(f"| {c} | {s} |")
    return "\n".join(out)
