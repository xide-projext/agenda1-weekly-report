# 기술6(에이전트 워크): 공용 도구 - 동료가 메모만 넣고 실행하면 동일 산출
from report import build_report, render

def main():
    rows, issues = build_report()
    print("# 운영팀 주간보고 (자동 생성)\n")
    print(render(rows))
    print("\n[자기점검]", "이슈 없음 ✅" if not issues else issues)

if __name__ == "__main__":
    main()
