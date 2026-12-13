# -*- coding: utf-8 -*-
"""10주 실험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 값을 뽑습니다."""
import os, json, pathlib, contextlib, io
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import code_w10 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
os.chdir("/tmp")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
import tensorflow as tf
X, t, te, tr = ns["X"], ns["t"], ns["te"], ns["tr"]
q16 = lambda a: [int(round(float(v) * 16)) for v in np.ravel(a)]
pick = te[:6]
rec = {k: [q16(r) for r in ns["AE"][k][2].predict(X[pick], verbose=0)] for k in [2, 4, 8, 16]}
hist = lambda e: np.histogram(e, bins=20, range=(0, 0.2))[0].tolist()
out = {"Z": [[round(float(a), 2), round(float(b), 2), int(c)] for (a, b), c in zip(ns["Z"], t[te])],
       "orig": [q16(X[i]) for i in pick], "rec": rec, "mse": ns["mse"], "base": ns["mean_only"],
       "eok": [round(float(v), 4) for v in ns["e_ok"]], "ebad": [round(float(v), 4) for v in ns["e_bad"]], "th": ns["th"], "bad": [q16(b) for b in ns["bad"][:6]],
       "grid": [q16(g) for g in ns["gen"]], "snap": {str(k): [q16(v) for v in s] for k, s in ns["SNAP"].items()},
       "log": ns["LOG"], "fakes": [q16(v) for v in ns["fakes"][:16]], "fdist": np.bincount(ns["pf"].argmax(1), minlength=10).tolist()}
(ROOT / "out" / "w10_panel.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(out["mse"], out["th"], out["fdist"], len(json.dumps(out)) // 1024, "KB")
