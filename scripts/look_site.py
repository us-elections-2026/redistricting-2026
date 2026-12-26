#!/usr/bin/env python3
"""이 사이트의 메뉴, 제목 띠, 바닥글. _quarto.yml의 post-render가 부른다. 공통 틀은 quarto_look.py(정본 projects/US_Congress/site_common)."""
import json, os
from pathlib import Path
from quarto_look import apply

# 수집을 마치고 보관할 때 이 값 하나만 바꾼다. 예를 들어 "2027-01-03"을 넣으면 모든 쪽 위에 "수집 마침, 보관" 띠가 켜진다. 빈 글이면 띠가 없다.
ENDED = ""

ROOT = Path(__file__).resolve().parent.parent
ST = ["tx", "ca", "fl", "oh", "nc", "tn", "la", "al", "ut"]
info = {st: json.loads((ROOT / f"data/states/{st}.json").read_text(encoding="utf-8")) for st in ST}
y, m, d = (int(x) for x in max(s["checked"] for s in info.values()).split("-"))
apply(os.environ.get("QUARTO_PROJECT_OUTPUT_DIR") or ROOT / "_site",
      menu=[("index.html", "한눈에 보기"), ("trends.html", "지역구 추세")] + [(f"states/{st}.html", info[st]["name"]) for st in ST] + [("methodology.html", "출처와 방법")],
      foot='<span>수치는 출처 링크가 달린 값만 싣습니다. 확인하지 못한 값은 미확인으로 둡니다.</span><a href="https://us-elections-2026.github.io/">2026 중간선거</a>',
      title="2026 선거구 재획정",
      heads={"index.html": ("2026 선거구 재획정", f"{y}년 {m}월 {d}일 조사, 선거 결과는 12월 27일 확인", "2026년 하원 선거를 앞두고 선거구를 다시 그린 주에서 지도가 어떻게 바뀌었고 결과가 어땠는지 보여 줍니다")},
      ended=ENDED)
