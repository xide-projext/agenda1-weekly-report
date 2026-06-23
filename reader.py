# 기술2(도구): 폴더의 파일을 직접 읽는다 (MCP 파일시스템 시뮬레이션)
import os

def read_folder(path):
    out = {}
    for fn in sorted(os.listdir(path)):
        if fn.endswith((".md", ".txt")):
            with open(os.path.join(path, fn), encoding="utf-8") as f:
                out[fn] = f.read()
    return out

if __name__ == "__main__":
    for k, v in read_folder("data/weekly_memos").items():
        print(k, "->", v.strip())
