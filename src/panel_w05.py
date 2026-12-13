# -*- coding: utf-8 -*-
"""5주 실험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 값을 뽑습니다."""
import os, json, pathlib, contextlib, io
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import code_w05 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
os.chdir("/tmp")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
out = {"x": np.round(ns["x"], 8).tolist(), "y": np.round(ns["y"], 8).tolist(), "eta": ns["best_eta"],
       "J": {k: [round(float(v), 4) for v in P] for k, P in ns["paths"].items()}}
r4 = lambda a: [round(float(v), 4 if float(v) < 0.01 else 3) for v in a]
out["H"] = {k: {m: r4(h[m]) for m in ("loss", "val_loss", "accuracy", "val_accuracy")} for k, h in ns["H"].items()}
X, t, te = ns["X"], ns["t"], ns["te"]
out["C"] = ns["C"].tolist()
pick = [int(i) for i in te[:40]]
out["imgs"] = [[int(t[i]), int(ns["pred"][k]), [int(round(v * 16)) for v in X[i]]] for k, i in enumerate(pick)]
wrong = [k for k in range(len(te)) if ns["pred"][k] != t[te[k]]]
out["wrong"] = [[int(t[te[k]]), int(ns["pred"][k]), [int(round(v * 16)) for v in X[te[k]]]] for k in wrong[:24]]
(ROOT / "out" / "w05_panel.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print(out["eta"], {k: v[-1] for k, v in out["J"].items()}, list(out["H"]), len(out["wrong"]))
