# -*- coding: utf-8 -*-
"""2주 실험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 필요한 값을 뽑습니다(숫자가 노트북과 같도록)."""
import json, pathlib, numpy as np, pandas as pd
import code_w02 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
ns = {}
import contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
np_ = ns["np"]; MLPmean = ns["MLPmean"]; MLP = ns["MLP"]
out = {}
# 농어 vs 나머지: 은닉 수별 스냅샷 (fit과 같은 계산을 한 걸음씩)
snaps_at = [0, 25, 50, 100, 200, 400, 800, 1500, 2500, 5000]
perch = {}
for H in [1, 2, 4, 8]:
    m = MLPmean(2, H, seed=0); y = ns["y_perch"].reshape(-1, 1).astype(float); X = ns["X2"]; S = []
    for t in range(5001):
        if t in snaps_at:
            acc = float(((m.forward(X).ravel() >= 0.5) == ns["y_perch"]).mean())
            S.append(dict(ep=t, W1=m.W1.round(5).tolist(), b1=m.b1.round(5).tolist(), W2=m.W2.ravel().round(5).tolist(), b2=float(m.b2[0]), acc=round(acc, 4)))
        if t == 5000: break
        m.forward(X); g = m.backward(X, y)
        for i, (p, gg) in enumerate(zip([m.W1, m.b1, m.W2, m.b2], g)):
            m.v[i] = 0.9 * m.v[i] - 2.0 * gg; p += m.v[i]
    perch[H] = S
out["perch"] = perch
out["fishxy"] = np_.round(ns["X2"], 4).tolist(); out["isperch"] = ns["y_perch"].tolist()
# 모멘텀 손실 곡선
curves = {}
for mm in [0.0, 0.5, 0.9]:
    net = MLP(2, 2, seed=1); L = net.fit(ns["X_xor"], ns["y_xor"], epochs=5000, eta=0.5, mom=mm)
    idx = sorted(set([int(round(v)) for v in np_.geomspace(1, 5000, 120)]))
    curves[str(mm)] = [[i, float(L[i - 1])] for i in idx]
    curves[str(mm) + "_first"] = next((t + 1 for t, e in enumerate(L) if e < 0.01), None)
out["mom"] = curves
# 물고기 7종
out["sp"] = ns["SP"]; out["t_te"] = ns["t"][ns["te"]].tolist()
out["p_te"] = {str(H): np_.round(ns["models"][H](ns["X6"][ns["te"]]), 4).tolist() for H in [0, 16]}
out["acc"] = {str(H): [float((ns["models"][H](ns["X6"][ns["tr"]]).argmax(1) == ns["t"][ns["tr"]]).mean()),
                       float((ns["models"][H](ns["X6"][ns["te"]]).argmax(1) == ns["t"][ns["te"]]).mean())] for H in [0, 16]}
out["base_te"] = float(np_.mean(ns["t"][ns["te"]] == ns["SP"].index("Perch")))
(ROOT / "out" / "w02_panel.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print({H: perch[H][-1]["acc"] for H in perch}, curves["0.0_first"], curves["0.5_first"], curves["0.9_first"], out["acc"], round(out["base_te"], 3))
