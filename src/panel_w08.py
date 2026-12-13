# -*- coding: utf-8 -*-
"""8주 시험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 값을 뽑습니다."""
import os, json, pathlib, contextlib, io
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import code_w08 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
os.chdir("/tmp")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
r3 = lambda a: [round(float(v), 4 if float(v) < 0.01 else 3) for v in a]
I, td, te, shift, SH = ns["I"], ns["td"], ns["te"], ns["shift"], ns["SH"]
ev = lambda m: [float(m.evaluate(shift(I[te], dx)[..., None], td[te], verbose=0)[1]) for dx in SH]
out = {"a": {"sia": r3(ns["H_a_sia"]["loss"]), "moa": r3(ns["H_a_moa"]["loss"])},
       "b": {"moa": r3(ns["H_b_moa"]["val_loss"]), "sia": r3(ns["H_b_sia"]["val_loss"]), "moa_tr": r3(ns["H_b_moa"]["loss"])},
       "c": {"moa": ev(ns["m_c_moa"]), "sia": ev(ns["m_c_sia"])}, "base": ns["base"]}
(ROOT / "out" / "w08_panel.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(out["c"], len(out["b"]["sia"]), out["a"]["sia"][-1], out["a"]["moa"][-1])
