# -*- coding: utf-8 -*-
"""6주 실험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 값을 뽑습니다."""
import os, json, pathlib, contextlib, io
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import code_w06 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
os.chdir("/tmp")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
I, t, te = ns["I"], ns["t"], ns["te"]
W1, b1 = ns["cnn"].layers[0].get_weights()
out = {"imgs": [[int(t[i]), [int(round(v * 16)) for v in I[i].ravel()]] for i in te[:24]],
       "W1": np.round(W1[:, :, 0, :].transpose(2, 0, 1).astype(float), 4).tolist(), "b1": np.round(b1.astype(float), 4).tolist(),
       "mlp": ns["mlp_shift"], "cnn": ns["cnn_shift"], "aug": ns["res"], "x0": ns["x0"].astype(int).tolist(),
       "pcount": [int(ns["mlp"].count_params()), int(ns["cnn"].count_params())]}
(ROOT / "out" / "w06_panel.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(out["mlp"], out["cnn"], out["pcount"])
