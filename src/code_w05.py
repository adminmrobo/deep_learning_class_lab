# -*- coding: utf-8 -*-
TITLE = "5주 — 덜 외우고 더 이해한다: 최적화기와 규제"
NB_NAME = "w05_optimizer_regularization"
"""5주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("opt", "최적화기 여섯 — 4주의 길쭉한 골짜기를 다시 내려간다", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd

fish = pd.read_csv("https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/fish_market_full.csv")
fish = fish[fish["weight_g"] > 0]
y = np.log(fish["weight_g"].to_numpy()); x = np.log(fish["length2_cm"].to_numpy())   # 4주와 같은 데이터, 표준화하지 않음(861배 골짜기)
J = lambda p: np.mean((p[0] * x + p[1] - y) ** 2)
def grad(p):
    e = p[0] * x + p[1] - y
    return np.array([2 * np.mean(e * x), 2 * np.mean(e)])
J_min = J(np.polyfit(x, y, 1))

def run(step, eta, steps=300):
    p, s, path = np.zeros(2), {}, []
    for t in range(1, steps + 1):
        p = step(p, grad, s, t, eta); path.append(J(p))
        if not np.isfinite(path[-1]) or path[-1] > 1e6: return None          # 발산
    return path

def sgd(p, g, s, t, eta): return p - eta * g(p)                             # w ← w − η∇J
def momentum(p, g, s, t, eta):
    s["v"] = 0.9 * s.get("v", 0) - eta * g(p); return p + s["v"]           # v ← βv − η∇J, w ← w + v
def nesterov(p, g, s, t, eta):
    v = s.get("v", 0); s["v"] = 0.9 * v - eta * g(p + 0.9 * v); return p + s["v"]   # 미리 가 본 자리의 기울기
def adagrad(p, g, s, t, eta):
    gr = g(p); s["G"] = s.get("G", 0) + gr ** 2
    return p - eta / (np.sqrt(s["G"]) + 1e-8) * gr                         # 방향마다 η / √(지금까지 기울기² 합)
def rmsprop(p, g, s, t, eta):
    gr = g(p); s["G"] = 0.9 * s.get("G", 0) + 0.1 * gr ** 2
    return p - eta / (np.sqrt(s["G"]) + 1e-8) * gr                         # 최근 기울기²의 지수평균으로 나눔
def adam(p, g, s, t, eta):
    gr = g(p); s["m"] = 0.9 * s.get("m", 0) + 0.1 * gr; s["v"] = 0.999 * s.get("v", 0) + 0.001 * gr ** 2
    m_hat, v_hat = s["m"] / (1 - 0.9 ** t), s["v"] / (1 - 0.999 ** t)       # 처음 몇 걸음의 치우침 보정
    return p - eta * m_hat / (np.sqrt(v_hat) + 1e-8)

ETAS = [0.001, 0.003, 0.01, 0.03, 0.05, 0.08, 0.1, 0.3, 0.5, 1, 2]          # 공평하게: 저마다 가장 좋은 η로
paths, best_eta = {}, {}
for name, f in [("SGD", sgd), ("모멘텀", momentum), ("네스테로프", nesterov), ("AdaGrad", adagrad), ("RMSProp", rmsprop), ("Adam", adam)]:
    ok = {e: P for e in ETAS if (P := run(f, e)) is not None}
    e = min(ok, key=lambda e: ok[e][-1]); best_eta[name], paths[name] = e, ok[e]
    P = np.array(paths[name]); near = P < J_min + 0.01
    print(f"{name:7s} | 가장 좋은 η = {e:<5} | 300걸음 뒤 J = {P[-1]:.4f} (바닥 {J_min:.4f}) | 바닥 근처까지 {int(np.argmax(near)) + 1 if near.any() else '300걸음 안에 못 감'}")''',
 [("v ← βv − η∇J, &nbsp; w ← w + v", 's["v"] = 0.9 * s.get("v", 0) - eta * g(p)', "모멘텀: 지난 걸음 방향을 β = 0.9만큼 이어 감"),
  ("v ← βv − η∇J(w + βv)", "g(p + 0.9 * v)", "네스테로프: 관성으로 갈 자리에서 기울기를 봄"),
  ("G ← G + g², &nbsp; w ← w − η g / √G", 's["G"] = s.get("G", 0) + gr ** 2', "AdaGrad: 많이 움직인 방향은 걸음을 줄임"),
  ("G ← ρG + (1 − ρ)g²", 's["G"] = 0.9 * s.get("G", 0) + 0.1 * gr ** 2', "RMSProp: 최근 기울기만 기억"),
  ("m̂ = m / (1 − β₁ᵗ), &nbsp; w ← w − η m̂ / √v̂", "m_hat, v_hat = s", "Adam: 모멘텀 + RMSProp + 치우침 보정")]),

("digits", "손글씨 숫자 — 8×8 사진 1,797장", '''from sklearn.datasets import load_digits
import keras

digits = load_digits()                                   # 0~9 손글씨, 8×8 회색조(0~16)
X = (digits.data / 16.0).astype("float32")               # 밝기를 0~1로 바꾼 64개 특징
t = digits.target
rng = np.random.default_rng(0); idx = rng.permutation(len(t))
tr, va, te = idx[:300], idx[300:800], idx[800:]          # 학습 300 · 검증 500 · 시험 997
print("사진 모양", digits.images.shape, "→ 펼친 모양", X.shape)
print("학습·검증·시험", len(tr), len(va), len(te), "| 숫자별 학습용 장수", np.bincount(t[tr]))
print("첫 사진의 정답", t[0], "\\n", digits.images[0].astype(int))''',
 [("x ∈ [0, 1]⁶⁴", "digits.data / 16.0", "8×8 밝기를 한 줄 64개로 펴고 0~1로"),
  ("학습 · 검증 · 시험", "tr, va, te = idx[:300]", "검증용은 학습 중 점검, 시험용은 마지막 한 번만")]),

("history", "학습 이력 그리기 — 외우기 시작하는 순간", '''def mlp(reg=None, drop=0.0, bn=False, seed=0):
    keras.utils.set_random_seed(seed)
    L = [keras.Input(shape=(64,))]
    for _ in range(2):
        L.append(keras.layers.Dense(256, kernel_regularizer=reg))
        if bn: L.append(keras.layers.BatchNormalization())
        L.append(keras.layers.Activation("relu"))
        if drop: L.append(keras.layers.Dropout(drop))
    L.append(keras.layers.Dense(10, activation="softmax"))
    m = keras.Sequential(L)
    m.compile(optimizer=keras.optimizers.Adam(0.001), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return m

def fit(m, epochs=200, **kw):
    h = m.fit(X[tr], t[tr], validation_data=(X[va], t[va]), epochs=epochs, batch_size=32, verbose=0, **kw).history
    return h

H = {}
H["규제 없음"] = fit(mlp())
h = H["규제 없음"]; best = int(np.argmin(h["val_loss"]))
print(f"가중치 수 {mlp().count_params():,}개 · 학습용 300장")
print(f"검증 손실이 가장 낮은 에포크: {best + 1} (손실 {h['val_loss'][best]:.3f}, 정확도 {h['val_accuracy'][best]:.3f})")
print(f"200에포크: 학습 손실 {h['loss'][-1]:.4f} · 정확도 {h['accuracy'][-1]:.3f} | 검증 손실 {h['val_loss'][-1]:.3f} · 정확도 {h['val_accuracy'][-1]:.3f}")''',
 [("학습 손실 ↓, 검증 손실 ↑", "validation_data=(X[va], t[va])", "두 곡선이 벌어지기 시작하면 외우기 시작"),
  ("argmin 검증 손실", 'np.argmin(h["val_loss"])', "검증 손실이 가장 낮은 때가 '알맞게 배운' 때")]),

("l2", "L2 · L1 규제 — 큰 가중치에 벌점", '''for lam in [1e-4, 1e-3, 1e-2]:
    H[f"L2 λ={lam:g}"] = fit(mlp(reg=keras.regularizers.L2(lam)))
H["L1 λ=1e-4"] = fit(mlp(reg=keras.regularizers.L1(1e-4)))
for k in ["규제 없음", "L2 λ=0.0001", "L2 λ=0.001", "L2 λ=0.01", "L1 λ=1e-4"]:
    h = H[k]
    print(f"{k:12s} | 학습 정확도 {h['accuracy'][-1]:.3f} | 검증 정확도 {h['val_accuracy'][-1]:.3f} | 검증 손실 {h['val_loss'][-1]:.3f}")
m2 = mlp(reg=keras.regularizers.L2(1e-3)); fit(m2)
m0 = mlp(); fit(m0)
for name, m in [("규제 없음", m0), ("L2 λ=0.001", m2)]:
    w = m.layers[0].get_weights()[0]
    print(f"{name:10s} 첫 층 가중치 크기 평균 |w| = {np.abs(w).mean():.4f} | 가장 큰 |w| = {np.abs(w).max():.3f}")''',
 [("L = 교차 엔트로피 + λ Σ w²", "keras.regularizers.L2(lam)", "L2: 가중치 제곱합을 벌점으로 더함"),
  ("L = 교차 엔트로피 + λ Σ |w|", "keras.regularizers.L1(1e-4)", "L1: 절댓값 합 — 많은 가중치를 0으로"),
  ("∂(λw²)/∂w = 2λw", "np.abs(w).mean()", "고칠 때마다 가중치를 0 쪽으로 조금씩 당김(가중치 감쇠)")]),

("adamw", "Adam + L2와 AdamW — 벌점을 섞을 때와 따로 적용할 때", '''# 공평하게: 벌점의 세기 λ는 검증용으로 미리 골랐습니다(시작값 5개 평균. Adam + L2는 0.0002~0.06 중 0.002, AdamW는 0.1~30 중 1).
# 여기서는 새 시작값 10개로 시험용 997장에 확인합니다. 시간이 몇 분 걸립니다.
def penal(kind, lam, seed):
    reg = keras.regularizers.L2(lam / 2) if kind == "Adam + L2" else None     # λ/2 · w² → 기울기에 λw가 섞임
    m = mlp(reg=reg, seed=seed)
    if kind == "AdamW":
        opt = keras.optimizers.AdamW(0.001, weight_decay=lam)                 # w ← w − ηλw 를 따로 적용
        opt.exclude_from_weight_decay(var_names=["bias"])
        opt.exclude_from_weight_decay(var_list=[m.layers[-1].kernel])         # 위의 L2와 같은 두 층에만 벌점
        m.compile(optimizer=opt, loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    m.fit(X[tr], t[tr], epochs=200, batch_size=32, verbose=0)
    p = m.predict(X[te], verbose=0)
    return -np.log(p[np.arange(len(te)), t[te]] + 1e-12).mean(), (p.argmax(1) == t[te]).mean(), np.abs(m.layers[0].get_weights()[0]).mean()

for kind, lam in [("규제 없음", 0), ("Adam + L2", 0.002), ("AdamW", 1.0)]:
    R = np.array([penal(kind, lam, s) for s in range(10, 20)])                # 손실은 벌점을 뺀 교차 엔트로피만
    a, d = R.mean(0), R.std(0, ddof=1)
    print(f"{kind:10s} λ={lam:<5} | 시험 손실 {a[0]:.3f} ± {d[0]:.3f} | 시험 정확도 {a[1]:.3f} ± {d[1]:.3f} | 첫 층 평균 |w| {a[2]:.4f}")''',
 [("w ← w − ηλw (따로)", "weight_decay=lam", "AdamW: 벌점을 나누기 밖에서 적용"),
  ("g + λw (섞음)", "keras.regularizers.L2(lam / 2)", "Adam + L2: 벌점이 √v̂로 함께 나뉨")]),

("dropout", "드롭아웃 — 학습 때마다 뉴런 일부를 끈다", '''for p in [0.2, 0.5]:
    H[f"드롭아웃 {p}"] = fit(mlp(drop=p))
    h = H[f"드롭아웃 {p}"]
    print(f"드롭아웃 {p} | 학습 정확도 {h['accuracy'][-1]:.3f} | 검증 정확도 {h['val_accuracy'][-1]:.3f} | 검증 손실 {h['val_loss'][-1]:.3f}")
d = keras.layers.Dropout(0.5); keras.utils.set_random_seed(1); a = np.ones((1, 10), "float32")
print("학습 때 :", d(a, training=True).numpy().round(1))     # 절반은 0, 나머지는 1/(1−p) = 2배
print("판정 때 :", d(a, training=False).numpy().round(1))    # 그대로''',
 [("h̃ = h ⊙ r / (1 − p), &nbsp; r ~ 베르누이(1 − p)", "Dropout(0.5)", "확률 p로 끄고, 남은 것은 1/(1 − p)배"),
  ("판정 때는 끄지 않음", "training=False", "학습 때 키워 둔 덕에 평균 크기가 같음")]),

("early", "조기 종료 — 검증 손실이 나빠지면 멈춘다", '''es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)
m_es = mlp(); h = fit(m_es, callbacks=[es]); H["조기 종료"] = h
stop = len(h["loss"]); best = int(np.argmin(h["val_loss"])) + 1
print(f"{stop}에포크에서 멈춤 (가장 좋았던 {best}에포크의 가중치로 되돌림)")
print(f"되돌린 모델 검증 정확도 {m_es.evaluate(X[va], t[va], verbose=0)[1]:.3f} · 검증 손실 {m_es.evaluate(X[va], t[va], verbose=0)[0]:.3f}")''',
 [("멈춤: 검증 손실이 patience번 연속 안 좋아지면", "patience=15", "15에포크 기다려도 나아지지 않으면 멈춤"),
  ("가장 좋았던 가중치로", "restore_best_weights=True", "멈춘 때가 아니라 가장 좋았던 때로 되돌림")]),

("bn", "배치 정규화 — 층마다 크기를 다시 맞춘다", '''def bn_demo(bn):
    keras.utils.set_random_seed(0)
    L = [keras.Input(shape=(64,))]
    for _ in range(10):                                   # 4주에 못 배우던 10층 시그모이드
        L.append(keras.layers.Dense(32))
        if bn: L.append(keras.layers.BatchNormalization())   # û = (u − μ_B)/√(σ²_B + ε), 출력 γû + β
        L.append(keras.layers.Activation("sigmoid"))
    m = keras.Sequential(L + [keras.layers.Dense(10, activation="softmax")])
    m.compile(optimizer=keras.optimizers.SGD(0.05, momentum=0.9), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return m.fit(X[tr], t[tr], validation_data=(X[va], t[va]), epochs=60, batch_size=32, verbose=0).history

for bn in [False, True]:
    h = bn_demo(bn); H[f"10층 시그모이드 {'+ 배치 정규화' if bn else ''}".strip()] = h
    print(f"10층 시그모이드 {'+ 배치 정규화' if bn else '(없음)        '} | 10에포크 검증 {h['val_accuracy'][9]:.3f} | 60에포크 검증 {h['val_accuracy'][-1]:.3f}")
H["배치 정규화(2층)"] = fit(mlp(bn=True))
print(f"2층 MLP + 배치 정규화 | 검증 정확도 {H['배치 정규화(2층)']['val_accuracy'][-1]:.3f}")''',
 [("μ_B, σ²_B", "BatchNormalization()", "미니배치 안에서 층 입력의 평균·분산을 잼"),
  ("û = (u − μ_B) / √(σ²_B + ε)", "# û = (u − μ_B)", "평균 0, 분산 1로 다시 맞춤 — 4주 표준화를 층마다"),
  ("γ û + β", 'Activation("sigmoid")', "γ·β도 학습해 필요하면 크기를 되돌림")]),

("final", "시험 — 규제를 합쳐 처음 보는 997장에", '''es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)
final = mlp(reg=keras.regularizers.L2(1e-4), drop=0.2); fit(final, callbacks=[es])
plain = mlp(); fit(plain)
for name, m in [("규제 없음(200에포크)", plain), ("L2 + 드롭아웃 + 조기 종료", final)]:
    print(f"{name:20s} 시험 정확도 {m.evaluate(X[te], t[te], verbose=0)[1]:.3f}")
pred = final.predict(X[te], verbose=0).argmax(1)
C = np.zeros((10, 10), int)
for a, b in zip(t[te], pred): C[a, b] += 1
wrong = [(int(a), int(b), int(C[a, b])) for a in range(10) for b in range(10) if a != b and C[a, b] >= 3]
print("자주 헷갈린 짝(정답→예측, 3번 이상):", wrong)''',
 [("시험용은 마지막 한 번", "X[te], t[te]", "규제·멈춤 시점은 검증용으로 고르고 시험용으로 확인"),
  ("혼동 행렬 C[정답, 예측]", "C[a, b] += 1", "어떤 숫자를 어떤 숫자로 헷갈렸나")]),
]
