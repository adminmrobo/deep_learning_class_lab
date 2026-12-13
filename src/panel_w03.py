# -*- coding: utf-8 -*-
"""3주 실험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 값을 뽑습니다."""
import os, json, pathlib, contextlib, io, re
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import code_w03 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
os.chdir("/tmp")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
out = {}
L, Wg = ns["L"], ns["Wg"]
xs = np.linspace(8, 66, 59).astype(np.float32)
out["reg"] = dict(L=np.round(L, 2).tolist(), W=np.round(Wg, 1).tolist(), xs=xs.round(1).tolist(),
                  lin=np.round(ns["line"](xs), 1).tolist(), log=np.round(np.exp(ns["loglin"](np.log(xs))), 1).tolist())
h = ns["hist"].history
idx = sorted(set([int(round(v)) for v in np.geomspace(1, 3000, 80)]))
out["hist"] = [[i, round(h["loss"][i - 1], 4), round(h["accuracy"][i - 1], 4)] for i in idx]
m = ns["model"]
W1, b1 = m.layers[0].get_weights(); W2, b2 = m.layers[1].get_weights()
out["net"] = dict(W1=np.round(W1, 5).tolist(), b1=np.round(b1, 5).tolist(), W2=np.round(W2, 5).tolist(), b2=np.round(b2, 5).tolist(),
                  mu=np.round(ns["mu"], 5).tolist(), sd=np.round(ns["sd"], 5).tolist(), sp=ns["SP"])
# 브라우저 계산이 Keras와 같은지 검사
X = ns["X6"][ns["te"]]
hh = 1 / (1 + np.exp(-(X @ np.round(W1, 5) + np.round(b1, 5)))); z = hh @ np.round(W2, 5) + np.round(b2, 5)
same = (z.argmax(1) == m.predict(X, verbose=0).argmax(1)).mean()
out["acc"] = [float(m.evaluate(ns["X6"][ns["tr"]], ns["t"][ns["tr"]], verbose=0)[1]), float(m.evaluate(X, ns["t"][ns["te"]], verbose=0)[1])]
(ROOT / "out" / "w03_panel.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print("rounded weights agree with keras on test:", same, out["acc"], len(out["hist"]))
