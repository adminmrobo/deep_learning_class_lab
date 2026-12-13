# -*- coding: utf-8 -*-
TITLE = "3주 — 도구를 손에 쥔다: 텐서와 프레임워크"
NB_NAME = "w03_tensor_framework"
"""3주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("tensor", "텐서 — 차수와 모양", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd
import tensorflow as tf
import keras

a = tf.constant(3.0)                                   # 0차 텐서(스칼라)
v = tf.constant([25.4, 11.52])                         # 1차 텐서(벡터): 길이, 높이
M = tf.constant([[25.4, 11.52], [26.3, 12.48]])        # 2차 텐서(행렬): 물고기 2마리 × 특징 2개
fish = pd.read_csv("https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/fish_market_full.csv")
T = tf.constant(fish[["weight_g", "length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]].to_numpy(), dtype=tf.float32)
for name, t in [("a", a), ("v", v), ("M", M), ("물고기 표", T)]:
    print(f"{name:6s} 차수 {t.ndim} | 모양 {tuple(t.shape)} | 자료형 {t.dtype.name}")

w = tf.Variable([0.0, 0.0])                            # 학습으로 바뀌는 값은 Variable
w.assign_add([0.5, -0.2])                              # w ← w + (0.5, −0.2)
print("Variable w =", w.numpy(), "| 모양을 바꾸면 :", tuple(tf.reshape(T, (159, 2, 3)).shape))''',
 [("스칼라 · 벡터 · 행렬 · 텐서", "a = tf.constant(3.0)|v = tf.constant|M = tf.constant", "차수 0 · 1 · 2 · 3 이상"),
  ("모양 (159, 6)", "T = tf.constant", "물고기 159마리 × 특징 6개"),
  ("w ← w + Δw", "w.assign_add", "학습으로 바뀌는 값(가중치)은 Variable에 담아 제자리에서 고침")]),

("graph", "실행 모드 — 즉시 실행과 그래프", '''x = tf.random.stateless_normal((64, 6), seed=(1, 2))
W = tf.random.stateless_normal((6, 6), seed=(3, 4)) * 0.3

def deep_forward(x):                               # 작은 층 50개를 차례로 지나는 계산
    for _ in range(50):
        x = tf.tanh(x @ W)                         # 즉시 실행(eager): 한 줄씩 바로 계산
    return x

graph_forward = tf.function(deep_forward, autograph=False)   # 그래프: 처음 한 번 설계도로 바꿔 두고 재사용
graph_forward(x)                                   # 첫 호출 = 설계도 만들기

import time
for name, f in [("즉시 실행", deep_forward), ("그래프(tf.function)", graph_forward)]:
    t0 = time.perf_counter()
    for _ in range(100): f(x)
    print(f"{name:18s} 100번 {1000 * (time.perf_counter() - t0):7.1f} ms")
print("두 결과의 최대 차이:", float(tf.reduce_max(tf.abs(deep_forward(x) - graph_forward(x)))))''',
 [("x ← tanh(xW)  × 50번", "x = tf.tanh(x @ W)", "작은 연산을 여러 번 — 한 줄씩 실행하면 준비 시간이 쌓임"),
  ("그래프 = 연산을 미리 짜 둔 설계도", "tf.function(deep_forward", "한 번 짜 두면 반복 계산이 빨라짐(결과는 같음)")]),

("tape", "자동 미분 — GradientTape", '''x = tf.Variable(1.0); y = tf.Variable(2.0)
with tf.GradientTape() as tape:                    # 테이프: 계산 과정을 녹화
    f = x ** 3 + 2 * x * y                          # f(x, y) = x³ + 2xy
dfdx, dfdy = tape.gradient(f, [x, y])              # 녹화를 거꾸로 재생 → 기울기
print("f =", f.numpy(), "| ∂f/∂x =", dfdx.numpy(), "| ∂f/∂y =", dfdy.numpy())

u = tf.Variable(0.0)
with tf.GradientTape() as tape:
    s = tf.sigmoid(u)
print("σ(0) =", s.numpy(), "| σ′(0) =", tape.gradient(s, u).numpy(), " ← 2주 손계산 σ(1−σ) = 0.25와 같음")''',
 [("f = x³ + 2xy", "f = x ** 3", "계산을 테이프에 녹화"),
  ("∂f/∂x = 3x² + 2y,  ∂f/∂y = 2x", "tape.gradient", "녹화를 거꾸로 재생 = 역전파를 자동으로"),
  ("σ′(0) = 0.25", "tape.gradient(s, u)", "2주의 손계산과 같은 값")]),

("linreg", "자동 미분으로 선형 회귀 — 물고기 길이로 무게 맞히기", '''L = fish["length2_cm"].to_numpy(np.float32); Wg = fish["weight_g"].to_numpy(np.float32)
keep = Wg > 0                                        # 무게 0g으로 적힌 한 마리는 뺌(기록 오류)
L, Wg = L[keep], Wg[keep]

def fit_line(x, y, epochs=300, lr=0.1):
    m, s = x.mean(), x.std()
    xs = (x - m) / s                                 # 표준화
    w, b = tf.Variable(0.0), tf.Variable(float(y.mean()))
    opt = keras.optimizers.SGD(learning_rate=lr)
    for t in range(epochs):
        with tf.GradientTape() as tape:
            yhat = w * xs + b                        # ŷ = w·x̃ + b
            loss = tf.reduce_mean((yhat - y) ** 2)   # 평균제곱오차 MSE
        opt.apply_gradients(zip(tape.gradient(loss, [w, b]), [w, b]))   # w ← w − η∂L/∂w
    return lambda xx: (w * ((xx - m) / s) + b).numpy()

line = fit_line(L, Wg)                               # 무게 = w·길이 + b
loglin = fit_line(np.log(L), np.log(Wg))             # log 무게 = w·log 길이 + b  (무게 ∝ 길이^지수)
p_lin, p_log = line(L), np.exp(loglin(np.log(L)))

rmse = lambda p: float(np.sqrt(np.mean((p - Wg) ** 2)))
mape = lambda p: float(np.mean(np.abs(p - Wg) / Wg) * 100)
small = Wg < 200
print(f"{len(L)}마리 | 평균으로만 답하기 RMSE {rmse(np.full_like(Wg, Wg.mean())):.1f} g")
print(f"직선       RMSE {rmse(p_lin):6.1f} g | 평균 % 오차 {mape(p_lin):6.1f}% | 무게를 음수로 예측 {int((p_lin < 0).sum())}마리 | 200g 미만 RMSE {float(np.sqrt(np.mean((p_lin - Wg)[small] ** 2))):.1f} g")
print(f"로그-로그  RMSE {rmse(p_log):6.1f} g | 평균 % 오차 {mape(p_log):6.1f}% | 무게를 음수로 예측 {int((p_log < 0).sum())}마리 | 200g 미만 RMSE {float(np.sqrt(np.mean((p_log - Wg)[small] ** 2))):.1f} g")
print("로그 모델이 배운 지수(무게 ∝ 길이^지수):", round(float((loglin(np.log(np.float32(40))) - loglin(np.log(np.float32(20)))) / np.log(2.0)), 2))
print("길이 30cm 물고기 예측: 직선", round(float(line(np.float32(30))), 1), "g | 로그-로그", round(float(np.exp(loglin(np.log(np.float32(30))))), 1), "g")''',
 [("ŷ = w x̃ + b", "yhat = w * xs + b", "길이로 무게를 맞히는 직선"),
  ("MSE = (1/n) Σ (ŷ − y)²", "loss = tf.reduce_mean", "평균제곱오차"),
  ("w ← w − η ∂MSE/∂w", "opt.apply_gradients", "기울기는 테이프가, 고치기는 최적화기가"),
  ("log ŷ = w log x + b", "loglin = fit_line", "무게는 길이의 거듭제곱에 가까움 → 로그를 씌우면 직선"),
  ("RMSE = √MSE", "rmse = lambda", "단위가 g: 큰 물고기의 오차가 크게 반영됨"),
  ("평균 % 오차 = (1/n) Σ |ŷ − y| / y", "mape = lambda", "작은 물고기의 오차도 같은 무게로 봄")]),

("keras", "Keras — 2주의 7종 분류기를 몇 줄로", '''SP = sorted(fish["species"].unique()); t = np.array([SP.index(s) for s in fish["species"]])
raw6 = fish[["weight_g", "length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]].to_numpy()
rng = np.random.default_rng(42); tr, te = [], []
for k in range(7):                                           # 2주와 같은 나누기
    idx = rng.permutation(np.where(t == k)[0]); n = round(len(idx) * 0.3)
    te += list(idx[:n]); tr += list(idx[n:])
tr, te = np.array(tr), np.array(te)
mu, sd = raw6[tr].mean(axis=0), raw6[tr].std(axis=0)
X6 = ((raw6 - mu) / sd).astype("float32")

keras.utils.set_random_seed(0)
model = keras.Sequential([
    keras.Input(shape=(6,)),
    keras.layers.Dense(16, activation="sigmoid"),            # h = σ(xW⁽¹⁾ + b⁽¹⁾)
    keras.layers.Dense(7, activation="softmax"),             # p = softmax(hW⁽²⁾ + b⁽²⁾)
])
model.compile(optimizer=keras.optimizers.SGD(learning_rate=0.1, momentum=0.9),   # v ← mv − η∇, w ← w + v
              loss="sparse_categorical_crossentropy",                           # L = −log p_정답
              metrics=["accuracy"])
hist = model.fit(X6[tr], t[tr], epochs=3000, batch_size=len(tr), verbose=0)    # 역전파는 fit 안에서 자동
print("가중치 수:", model.count_params())
print("학습용 정확도", round(model.evaluate(X6[tr], t[tr], verbose=0)[1], 3), "| 시험용 정확도", round(model.evaluate(X6[te], t[te], verbose=0)[1], 3), "| (2주 NumPy 손코드: 1.000 / 0.936)")''',
 [("h = σ(xW⁽¹⁾ + b⁽¹⁾)", 'Dense(16, activation="sigmoid")', "은닉층 한 줄"),
  ("p = softmax(hW⁽²⁾ + b⁽²⁾)", 'Dense(7, activation="softmax")', "출력층 한 줄"),
  ("L = −log p_정답", "sparse_categorical_crossentropy", "정답을 원-핫 대신 종 번호로 주는 교차 엔트로피"),
  ("v ← m v − η∇,  w ← w + v", "SGD(learning_rate=0.1, momentum=0.9)", "2주의 모멘텀"),
  ("δ, ∂L/∂W (역전파)", "model.fit", "2주에 손으로 짠 역전파를 fit이 자동으로")]),

("save", "저장하고 불러오기 — 현장 배포", '''model.save("fish7.keras")                                   # 구조 + 가중치를 파일 하나로
loaded = keras.models.load_model("fish7.keras")
same = np.allclose(model.predict(X6[te], verbose=0), loaded.predict(X6[te], verbose=0))
print("파일 크기:", round(os.path.getsize("fish7.keras") / 1024, 1), "KB | 불러온 모델의 예측이 같은가:", same)

new_fish = np.array([[500.0, 29.0, 31.5, 35.0, 13.8, 4.9]])  # 새로 들어온 물고기(무게, 길이 셋, 높이, 너비)
p = loaded.predict(((new_fish - mu) / sd).astype("float32"), verbose=0)[0]
print("새 물고기 판정:", SP[int(p.argmax())], "| 확률", {s: round(float(q), 3) for s, q in zip(SP, p) if q > 0.01})''',
 [("파일 = 구조 + 가중치", "model.save", "학습이 끝난 두뇌를 파일로"),
  ("x̃ = (x − μ) ÷ σ", "(new_fish - mu) / sd", "배포할 때도 학습용 평균·표준편차를 그대로 써야 함"),
  ("판정 = argmax p", "p.argmax()", "가장 큰 확률의 종")]),
]
