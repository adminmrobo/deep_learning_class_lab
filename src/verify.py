# -*- coding: utf-8 -*-
"""커밋 전 점검: 금지 표현, 원 자료 흔적, 빌드된 페이지 크기. 사용: python3 verify.py"""
import pathlib, re, sys
REPO = pathlib.Path(__file__).parent.parent
BANNED = ["칸", "사다리", "관통", "수포자", "통포자", "강의록", "붓꽃", "방송통신"]
files = list(REPO.glob("*.html")) + list((REPO / "src").glob("*.py")) + list((REPO / "src").glob("*.js")) + [REPO / "README.md"]
bad = 0
for f in files:
    if f.name == "verify.py": continue
    t = re.sub(r"data:[^\"')]+", "", f.read_text(encoding="utf-8"))
    for w in BANNED:
        for m in re.finditer(w, t):
            print(f"[금지어] {f.name}: …{t[max(0, m.start() - 20):m.end() + 10]}…"); bad += 1
for f in REPO.glob("w*.html"):
    kb = f.stat().st_size // 1024
    if kb > 480: print(f"[크기] {f.name} {kb} KB"); bad += 1
print("점검 통과" if not bad else f"문제 {bad}건"); sys.exit(1 if bad else 0)
