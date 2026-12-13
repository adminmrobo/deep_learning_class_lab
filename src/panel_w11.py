# -*- coding: utf-8 -*-
"""11주 실험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 값을 뽑습니다."""
import os, json, pathlib, contextlib, io
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import code_w11 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
os.chdir("/tmp")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
r1 = lambda a: [round(float(v), 1) for v in np.ravel(a)]
out = {"y": r1(ns["y"]), "month": ns["air"]["Month"].tolist(), "split": ns["split"],
       "base": {"지난달 그대로": r1(ns["naive"]), "작년 같은 달 그대로": r1(ns["snaive"]), "작년 같은 달 × 성장률": r1(ns["growth"])},
       "P": {k: r1(v) for k, v in ns["P"].items()}, "RS": ns["RS"],
       "G": {k: [float(f"{x:.3e}") for x in v] for k, v in ns["G"].items()}, "MEM": {f"{a}|{b}": v for (a, b), v in ns["MEM"].items()}}
(ROOT / "out" / "w11_panel.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print({k: round(float(np.sqrt(np.mean((np.array(v) - ns["test"]) ** 2))), 1) for k, v in out["P"].items()}, out["MEM"])
