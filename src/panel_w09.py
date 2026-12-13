# -*- coding: utf-8 -*-
"""9주 패널 데이터: 노트북 실행 출력(out/w09.json)을 읽고, 카메라 사진은 같은 식·같은 시드로 다시 만듭니다(학습 없음)."""
import json, re, pathlib
import numpy as np
from sklearn.datasets import load_digits
ROOT = pathlib.Path(__file__).parent
O = json.loads((ROOT / "out" / "w09.json").read_text(encoding="utf-8"))
fam = {m[0].strip(): [int(m[1].replace(",", "")), int(m[2])] for m in re.findall(r"^(.+?)\s+매개변수\s+([\d,]+) \| 합성곱 층\s+(\d+)개", O["family"], re.M)}
R = {m[0]: [float(m[1]), float(m[2]), float(m[3])] for m in re.findall(r"^(\S+ \d+층): .*?10에포크 학습 ([\d.]+) \| 40에포크 학습 ([\d.]+) · 검증 ([\d.]+)", O["resnet"], re.M)}
def grab(txt):
    out = {}
    for n, a, b, c in re.findall(r"정답\s+(\d+)장 \| 처음부터 ([\d.]+) \| 눈 고정 ([\d.]+) \| 미세 조정 ([\d.]+)", txt):
        out[f"처음부터|{n}"], out[f"눈 고정|{n}"], out[f"미세 조정|{n}"] = float(a), float(b), float(c)
    return out
acc = [float(x) for x in re.findall(r"(?:정확도|쓰면) ([\d.]+)", O["source"])[:2]]
d = load_digits(); I = (d.images / 16.0)[..., None]
Xn = np.clip(0.3 + 0.6 * I + np.random.default_rng(1).normal(0, 0.15, I.shape), 0, 1)
te = np.random.default_rng(0).permutation(len(d.target))[800:]
cams = [[int(d.target[i]), [int(round(v * 16)) for v in I[i].ravel()], [int(round(v * 16)) for v in Xn[i].ravel()]] for i in te[:6]]
out = dict(family=fam, R=R, TL=grab(O["transfer"]), NEG=grab(O["negative"]), acc=acc, cams=cams)
(ROOT / "out" / "w09_panel.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(fam, R, out["TL"], out["NEG"], acc)
