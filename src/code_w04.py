# -*- coding: utf-8 -*-
TITLE = "4주 — 내려가는 길을 고른다: 경사하강법·학습률·초기화"
NB_NAME = "w04_gradient_descent"
"""4주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("gd1", "경사하강법 — 학습률이 걸음을 정한다", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd

fish = pd.read_csv("https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/fish_market_full.csv")
fish = fish[fish["weight_g"] > 0]                       # 무게 0g 기록 1마리 제외 → 158마리
y = np.log(fish["weight_g"].to_numpy())                 # log 무게 (3주 로그-로그 회귀)
x_raw = np.log(fish["length2_cm"].to_numpy())           # log 길이 (표준화 전)
x_std = (x_raw - x_raw.mean()) / x_raw.std()            # 표준화

def gd(x, eta, steps=500):
    w, b, path = 0.0, 0.0, []
    for t in range(steps):
        e = w * x + b - y                               # 오차 ŷ − y
        J = np.mean(e ** 2)                             # J(w, b) = 평균 (ŷ − y)²
        path.append((w, b, J))
        if not np.isfinite(J) or J > 1e6: break         # 발산하면 멈춤
        gw, gb = 2 * np.mean(e * x), 2 * np.mean(e)     # ∇J = (∂J/∂w, ∂J/∂b)
        w, b = w - eta * gw, b - eta * gb               # (w, b) ← (w, b) − η∇J
    return path

for name, x in [("표준화 전", x_raw), ("표준화 후", x_std)]:
    for eta in [0.01, 0.05, 0.1, 0.5]:
        P = gd(x, eta)
        state = "발산" if len(P) < 500 else f"500걸음 뒤 J = {P[-1][2]:.4f}"
        print(f"{name} η = {eta:<4}: {state}")
print("가장 낮은 J(최소제곱 해):", round(float(np.mean((np.polyval(np.polyfit(x_std, y, 1), x_std) - y) ** 2)), 4))''',
 [("J(w, b) = (1/n) Σ (wx + b − y)²", "J = np.mean(e ** 2)", "손실: 모든 물고기의 오차 제곱 평균"),
  ("∇J = (∂J/∂w, ∂J/∂b)", "gw, gb = 2 * np.mean", "기울기: (2/n)Σe·x, (2/n)Σe"),
  ("(w, b) ← (w, b) − η ∇J", "w, b = w - eta * gw", "기울기 반대 방향으로 η만큼"),
  ("x̃ = (x − 평균) ÷ 표준편차", "x_std = (x_raw - x_raw.mean())", "표준화하면 손실 면이 둥글어짐")]),

("cond", "손실 면의 모양 — 왜 표준화가 필요한가", '''for name, x in [("표준화 전", x_raw), ("표준화 후", x_std)]:
    H = 2 * np.array([[np.mean(x * x), np.mean(x)], [np.mean(x), 1.0]])    # 손실 면의 굽은 정도(헤세 행렬)
    lam = np.linalg.eigvalsh(H)
    print(f"{name}: 가장 가파른 방향 {lam[1]:.3f}, 가장 완만한 방향 {lam[0]:.3f} | 비율 {lam[1] / lam[0]:.0f}배 | 발산하지 않는 학습률 η < {2 / lam[1]:.4f}")''',
 [("H = 2·[[E x², E x], [E x, 1]]", "H = 2 * np.array", "손실 면이 방향마다 얼마나 굽었는지"),
  ("η < 2 / λ_max", "2 / lam[1]", "가장 가파른 방향에서 넘어가지 않을 학습률의 한계"),
  ("λ_max / λ_min", "lam[1] / lam[0]", "길쭉함(조건수): 클수록 지그재그")]),

("batch", "배치 · 확률적 · 미니배치 경사하강", '''F6 = ["weight_g", "length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
X6 = np.log(fish[["length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]].to_numpy())
X6 = (X6 - X6.mean(axis=0)) / X6.std(axis=0)            # 특징 5개(log 길이 셋·높이·너비) 표준화
n = len(y)

def train(batch, eta, epochs=30, schedule=None, seed=0):
    rng = np.random.default_rng(seed); w, b = np.zeros(5), 0.0; hist = []
    for ep in range(epochs):
        lr = eta if schedule is None else schedule(ep, eta)
        idx = rng.permutation(n)
        for s in range(0, n, batch):                    # 묶음 B마다 한 번 고침
            B = idx[s:s + batch]
            e = X6[B] @ w + b - y[B]
            w -= lr * 2 * X6[B].T @ e / len(B)          # ∇J_B = (2/|B|) Σ_{i∈B} e_i x_i
            b -= lr * 2 * e.mean()
        hist.append(float(np.mean((X6 @ w + b - y) ** 2)))
    return hist

for name, B, eta in [("배치(158마리 한 번에)", n, 0.1), ("미니배치(16마리씩)", 16, 0.1), ("확률적(1마리씩)", 1, 0.01)]:
    h = train(B, eta)
    print(f"{name:16s} 에포크당 고침 {int(np.ceil(n / B)):3d}번 | 1에포크 뒤 J {h[0]:.4f} | 30에포크 뒤 J {h[-1]:.4f}")''',
 [("J_B = (1/|B|) Σ_{i∈B} (ŷᵢ − yᵢ)²", "B = idx[s:s + batch]", "물고기 전체 대신 묶음 B로 기울기를 어림"),
  ("w ← w − η ∇J_B", "w -= lr * 2 * X6[B].T @ e", "묶음마다 한 번씩 고침"),
  ("|B| = n · 16 · 1", "train(B, eta)", "배치 · 미니배치 · 확률적")]),

("sched", "동적 학습률 — 처음엔 성큼, 나중엔 살살", '''schedules = {
    "고정": None,
    "계단 감소": lambda ep, eta: eta * 0.5 ** (ep // 10),            # 10에포크마다 반으로
    "지수 감소": lambda ep, eta: eta * 0.9 ** ep,                    # 매 에포크 0.9배
    "코사인": lambda ep, eta: eta * 0.5 * (1 + np.cos(np.pi * ep / 30)),   # 0까지 부드럽게
}
for name, sch in schedules.items():
    h = train(1, 0.03, epochs=30, schedule=sch)
    print(f"{name:6s} | 마지막 5에포크 J 평균 {np.mean(h[-5:]):.5f} | 흔들림(표준편차) {np.std(h[-5:]):.5f}")''',
 [("η_t = η₀ · 0.5^⌊t/10⌋", "0.5 ** (ep // 10)", "계단 감소"),
  ("η_t = η₀ · 0.9^t", "0.9 ** ep", "지수 감소"),
  ("η_t = η₀ · ½(1 + cos(πt/T))", "np.cos(np.pi * ep / 30)", "코사인 감소")]),

("vanish", "불안정한 경사 — 층이 깊어지면 앞 층은 못 배운다", '''import tensorflow as tf
import keras

SP = sorted(fish["species"].unique()); t = np.array([SP.index(s) for s in fish["species"]])
raw = fish[F6].to_numpy(); Xc = ((raw - raw.mean(axis=0)) / raw.std(axis=0)).astype("float32")

def deep_net(act, init, depth=10, width=16, seed=0):
    keras.utils.set_random_seed(seed)
    pick = lambda i: keras.initializers.RandomNormal(0, 1, seed=seed * 100 + i) if init == "N01" else init   # "N01" = 표준정규 N(0, 1)
    layers = [keras.Input(shape=(6,))] + [keras.layers.Dense(width, activation=act, kernel_initializer=pick(i)) for i in range(depth)]
    return keras.Sequential(layers + [keras.layers.Dense(7, activation="softmax")])

def layer_grads(model):
    with tf.GradientTape() as tape:
        loss = keras.losses.sparse_categorical_crossentropy(t, model(Xc))
        loss = tf.reduce_mean(loss)
    g = tape.gradient(loss, model.trainable_weights)
    return [float(tf.norm(g[2 * i])) for i in range(len(model.layers))]   # 층마다 ‖∂L/∂W‖

settings = [("sigmoid", "N01"), ("sigmoid", "glorot_normal"), ("tanh", "N01"), ("tanh", "glorot_normal"), ("relu", "he_normal")]
grads = {}
for act, init in settings:
    name = f"{act} + {'표준정규 N(0,1)' if init == 'N01' else init}"
    grads[name] = layer_grads(deep_net(act, init))
    G = grads[name]
    print(f"{name:28s} 첫 층 {G[0]:.2e} | 마지막 은닉층 {G[-2]:.2e} | 비율 {G[0] / G[-2]:.1e}")''',
 [("δ⁽ˡ⁾ = (δ⁽ˡ⁺¹⁾W⁽ˡ⁺¹⁾ᵀ) ⊙ φ′(u⁽ˡ⁾)", "tape.gradient", "층을 하나 거꾸로 갈 때마다 W와 φ′를 곱함"),
  ("σ′(u) ≤ 0.25", '("sigmoid", keras', "시그모이드는 곱할 때마다 신호가 1/4 이하로"),
  ("‖∂L/∂W⁽ˡ⁾‖", "tf.norm(g[2 * i])", "층마다 고칠 양의 크기")]),

("init", "Glorot · He 초기화 — 신호의 크기를 층마다 지킨다", '''def act_std(act, init, depth=20):
    model = deep_net(act, init, depth=depth, width=64)
    h, out = Xc, []
    for layer in model.layers[:-1]:
        h = layer(h); out.append(float(tf.math.reduce_std(h)))
    return out

astd = {}
for act, init, note in [("tanh", "N01", "Var(w) = 1"), ("tanh", "glorot_normal", "Var(w) = 2/(n_in + n_out)"),
                        ("relu", "glorot_normal", "ReLU에 Glorot"), ("relu", "he_normal", "Var(w) = 2/n_in")]:
    s = act_std(act, init); astd[note] = s
    print(f"{act:5s} {note:26s} 1층 출력 표준편차 {s[0]:.3f} | 10층 {s[9]:.3f} | 20층 {s[19]:.3e}")

train_acc = {}
for act, init in [("sigmoid", "N01"), ("sigmoid", "glorot_normal"), ("tanh", "N01"), ("tanh", "glorot_normal"), ("relu", "he_normal")]:
    acc50, acc300 = [], []
    for seed in [0, 1, 2]:                                  # 시작값 운에 따라 다르므로 세 번 평균
        m = deep_net(act, init, seed=seed)
        m.compile(optimizer=keras.optimizers.SGD(0.02, momentum=0.9), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
        h = m.fit(Xc, t, epochs=300, batch_size=32, verbose=0).history["accuracy"]
        acc50.append(h[49]); acc300.append(h[-1])
    train_acc[f"{act} + {init}"] = (float(np.mean(acc50)), float(np.mean(acc300)), [round(a, 3) for a in acc300])
    print(f"10층 {act:7s} + {init:13s}: 50에포크 {np.mean(acc50):.3f} | 300에포크 {np.mean(acc300):.3f} (세 번: {[round(a, 3) for a in acc300]}) | 기준선 {np.bincount(t).max() / len(t):.3f}")''',
 [("Var(w) = 2 / (n_in + n_out)", "glorot_normal", "Glorot(Xavier): 앞으로도 거꾸로도 분산을 지킴 — 시그모이드·tanh"),
  ("Var(w) = 2 / n_in", "he_normal", "He: ReLU가 절반을 0으로 만드는 만큼 두 배 — ReLU"),
  ("std(h⁽ˡ⁾)", "tf.math.reduce_std(h)", "층을 지날 때 신호 크기가 유지되는지")]),

("pretrain", "사전 학습으로 시작점 잡기 — 층마다 먼저 '요약'을 배운다", '''def pretrain_stack(widths=(16, 16, 16, 16), epochs=200):
    """층마다 오토인코더(입력 → 압축 → 복원)로 먼저 학습해 가중치를 얻는다(2006년 방식)."""
    keras.utils.set_random_seed(1); h, Ws = Xc, []
    for k in widths:
        enc = keras.layers.Dense(k, activation="sigmoid")
        ae = keras.Sequential([keras.Input(shape=(h.shape[1],)), enc, keras.layers.Dense(h.shape[1])])
        ae.compile(optimizer=keras.optimizers.Adam(0.01), loss="mse")
        ae.fit(h, h, epochs=epochs, batch_size=len(h), verbose=0)       # 복원 오차를 줄이며 '요약'을 배움
        Ws.append(enc.get_weights()); h = enc(h).numpy()
    return Ws

def deep_sigmoid(Ws=None):
    keras.utils.set_random_seed(2)
    m = keras.Sequential([keras.Input(shape=(6,))] + [keras.layers.Dense(16, activation="sigmoid", kernel_initializer=keras.initializers.RandomNormal(0, 0.05)) for _ in range(4)]
                         + [keras.layers.Dense(7, activation="softmax")])
    if Ws:
        for layer, w in zip(m.layers[:4], Ws): layer.set_weights(w)          # 사전 학습 가중치로 시작
    m.compile(optimizer=keras.optimizers.SGD(0.02, momentum=0.9), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return m

curves = {}
for name, Ws in [("무작위 작은 값으로 시작", None), ("사전 학습으로 시작", pretrain_stack())]:
    curves[name] = deep_sigmoid(Ws).fit(Xc, t, epochs=200, batch_size=32, verbose=0).history["accuracy"]
    c = curves[name]
    print(f"{name:14s} 정확도 20에포크 {c[19]:.3f} | 50에포크 {c[49]:.3f} | 200에포크 {c[-1]:.3f}")''',
 [("오토인코더: x → h → x̂, min ‖x − x̂‖²", "ae.fit(h, h", "입력을 스스로 복원하도록 배우며 층마다 '요약'을 얻음(10주에 자세히)"),
  ("층마다 차례로", "for k in widths", "1층 요약 → 그 요약을 2층이 다시 요약 → …"),
  ("사전 학습 가중치로 시작", "layer.set_weights(w)", "좋은 시작점에서 전체를 다시 학습(미세 조정) — 9주 전이학습의 선배")]),
]
