# -*- coding: utf-8 -*-
"""7주 실험 패널 데이터: 노트북 셀을 그대로 실행한 뒤 값을 뽑습니다."""
import os, json, pathlib, contextlib, io
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd
import code_w07 as CW
ROOT = pathlib.Path(__file__).parent; REPO = ROOT.parent
_orig = pd.read_csv
pd.read_csv = lambda p, *a, **k: _orig(REPO / p.split("deep_learning_class_lab/main/")[1]) if "deep_learning_class_lab/main/" in str(p) else _orig(p, *a, **k)
os.chdir("/tmp")
ns = {}
with contextlib.redirect_stdout(io.StringIO()):
    for key, title, code, _ in CW.CELLS:
        exec(code, ns)
import keras
I, I8, t, te = ns["I"], ns["I8"], ns["t"], ns["te"]
r3 = lambda a: [round(float(v), 4 if float(v) < 0.01 else 3) for v in a]
def q(a):                                                   # 지도마다 0~9 정수로 줄이기
    a = np.maximum(a, 0); m = a.max() or 1
    return "".join(str(int(round(v / m * 9))) for v in a.ravel())
lenet = ns["lenet"]
probe = keras.Model(lenet.inputs, [lenet.get_layer(n).output for n in ["C1", "C3", "C5"]])
samples = []
for i in te[:3]:
    c1, c3, c5 = [o.numpy()[0] for o in probe(I[i:i + 1])]
    samples.append({"t": int(t[i]), "p": int(lenet.predict(I[i:i + 1], verbose=0).argmax()), "img": [int(round(v * 16)) for v in I[i].ravel()],
                    "c1": [q(c1[:, :, k]) for k in range(6)], "c3": [q(c3[:, :, k]) for k in range(16)], "c5": r3(c5.ravel())})
out = {"H": {k: {m: r3(h[m]) for m in ("val_accuracy", "accuracy")} for k, h in ns["H"].items() if "LeNet" not in k},
       "table": ns["table"], "grow": {f"{a}|{b}": v for (a, b), v in ns["grow"].items()}, "C": ns["C"].tolist(),
       "conf": [round(float(v), 3) for v in ns["conf"]], "ok": "".join("1" if a == b else "0" for a, b in zip(ns["pred"], t[te])),
       "samples": samples, "small": [[int(t[i]), [int(round(v * 16)) for v in I8[i].ravel()], [int(round(v * 16)) for v in I[i].ravel()]] for i in te[3:7]]}
(ROOT / "out" / "w07_panel.json").write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(list(out["H"]), out["grow"], len(json.dumps(out)) // 1024, "KB")
