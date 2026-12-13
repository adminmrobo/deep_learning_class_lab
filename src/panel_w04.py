# -*- coding: utf-8 -*-
"""4주 실험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 값을 뽑습니다."""
import os, json, pathlib, contextlib, io
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import code_w04 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
os.chdir("/tmp")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
out = {}
out["x"] = np.round(ns["x_raw"], 8).tolist(); out["y"] = np.round(ns["y"], 8).tolist()
H = ns["train"]
out["batch"] = {name: np.round(H(B, eta), 5).tolist() for name, B, eta in [("배치", 158, 0.1), ("미니배치", 16, 0.1), ("확률적", 1, 0.01)]}
out["sched"] = {name: np.round(H(1, 0.03, epochs=30, schedule=s), 5).tolist() for name, s in ns["schedules"].items()}
out["lr"] = {name: [round(0.03 if s is None else float(s(ep, 0.03)), 5) for ep in range(30)] for name, s in ns["schedules"].items()}
out["grads"] = {k: [float(f"{g:.3e}") for g in v] for k, v in ns["grads"].items()}
out["astd"] = {k: [round(v, 5) for v in vals] for k, vals in ns["astd"].items()}
out["train"] = ns["train_acc"]
out["pre"] = {k: np.round(v, 4).tolist() for k, v in ns["curves"].items()}
(ROOT / "out" / "w04_panel.json").write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print({k: (v if k in ("train",) else "…") for k, v in out.items()})
print("batch last", {k: v[-1] for k, v in out["batch"].items()}, "astd", {k: [v[0], v[9], v[19]] for k, v in out["astd"].items()})
print("pre", {k: [v[19], v[49], v[-1]] for k, v in out["pre"].items()})
