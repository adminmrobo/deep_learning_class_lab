# -*- coding: utf-8 -*-
TITLE = "10주 — 요약해 기억하고 떠올린다: 오토인코더와 GAN"
NB_NAME = "w10_autoencoder_gan"
"""10주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("ae", "오토인코더 — 64개를 2개로 요약했다가 되살리기", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import tensorflow as tf
import keras
from sklearn.datasets import load_digits

digits = load_digits(); X = (digits.data / 16.0).astype("float32"); t = digits.target   # 정답 t는 학습에 쓰지 않음
d = np.random.default_rng(0).permutation(len(t)); tr, te = d[:1200], d[1200:]

def autoencoder(k, seed=0):
    keras.utils.set_random_seed(seed)
    enc = keras.Sequential([keras.Input(shape=(64,)), keras.layers.Dense(32, activation="relu"), keras.layers.Dense(k)], name="encoder")   # z = f(x)
    dec = keras.Sequential([keras.Input(shape=(k,)), keras.layers.Dense(32, activation="relu"), keras.layers.Dense(64, activation="sigmoid")], name="decoder")   # x̂ = g(z)
    ae = keras.Sequential([enc, dec]); ae.compile(optimizer=keras.optimizers.Adam(3e-3), loss="mse")
    return enc, dec, ae

enc2, dec2, ae2 = autoencoder(2)
h = ae2.fit(X[tr], X[tr], validation_data=(X[te], X[te]), epochs=150, batch_size=64, verbose=0).history   # 입력이 곧 정답
print(f"잠재 공간 2개 | 복원 오차(MSE) 학습 {h['loss'][-1]:.4f} · 시험 {h['val_loss'][-1]:.4f}")
Z = enc2.predict(X[te], verbose=0)
cent = np.array([Z[t[te] == k].mean(axis=0) for k in range(10)])
print("숫자별 잠재 좌표 평균(정답은 학습에 안 썼고, 그림에 색을 칠할 때만 씀):")
for k in range(10): print(f"  {k}: ({cent[k, 0]:6.2f}, {cent[k, 1]:6.2f})")''',
 [("z = f(x), &nbsp; x̂ = g(z)", 'name="encoder"', "인코더가 64개를 k개로 요약, 디코더가 되살림"),
  ("L = (1/64) Σ (x − x̂)²", 'loss="mse"', "복원 오차 — 정답 대신 입력 자신과 비교"),
  ("정답 없이 학습", "ae2.fit(X[tr], X[tr]", "입력이 곧 목표 — 정답 t는 쓰지 않음")]),

("size", "요약을 몇 개로 할까 — 잠재 공간 크기와 복원", '''AE = {2: (enc2, dec2, ae2)}
for k in [4, 8, 16]:
    AE[k] = autoencoder(k); AE[k][2].fit(X[tr], X[tr], epochs=150, batch_size=64, verbose=0)
mse = {k: float(AE[k][2].evaluate(X[te], X[te], verbose=0)) for k in [2, 4, 8, 16]}
for k, v in mse.items(): print(f"잠재 {k:2d}개 | 시험 복원 오차 {v:.4f} | 압축률 64 → {k} ({64 / k:.0f}배)")
mean_only = float(np.mean((X[te] - X[tr].mean(axis=0)) ** 2))
print(f"기준선(모든 사진을 학습용 평균 사진으로 답하기): {mean_only:.4f}")''',
 [("압축률 = 64 / k", "64 / k", "요약이 작을수록 많이 버림"),
  ("기준선 = 평균 사진", "X[tr].mean(axis=0)", "아무것도 배우지 않고 평균만 답할 때의 오차")]),

("anomaly", "불량 찾기 — 되살리지 못하면 이상하다", '''ae8 = AE[8][2]
def defect(x, seed=0):                                       # 불량: 3×3 얼룩이 찍힌 라벨
    r = np.random.default_rng(seed); x = x.copy().reshape(-1, 8, 8)
    for i in range(len(x)):
        a, b = r.integers(0, 6, 2); x[i, a:a + 3, b:b + 3] = 1.0
    return x.reshape(-1, 64)
bad = defect(X[te])
err = lambda A: np.mean((A - ae8.predict(A, verbose=0)) ** 2, axis=1)   # 사진마다 복원 오차
e_ok, e_bad, e_tr = err(X[te]), err(bad), err(X[tr])
th = float(np.quantile(e_tr, 0.95))                             # 정상 학습용의 95%가 넘지 않는 문턱
print(f"복원 오차 평균 — 정상 {e_ok.mean():.4f} · 불량 {e_bad.mean():.4f} | 문턱 {th:.4f}")
print(f"불량을 잡은 비율 {np.mean(e_bad > th):.3f} | 정상을 불량으로 잘못 잡은 비율 {np.mean(e_ok > th):.3f}")''',
 [("이상 점수 = ‖x − g(f(x))‖²", "np.mean((A - ae8.predict(A, verbose=0)) ** 2, axis=1)", "정상만 배운 오토인코더는 처음 보는 모양을 잘 못 되살림"),
  ("문턱 = 정상 오차의 95% 지점", "np.quantile(e_tr, 0.95)", "정상의 5%는 잘못 잡을 각오로 정한 선")]),

("imagine", "떠올리기 — 잠재 공간에서 디코더로 그리기", '''grid = np.array([[a, b] for b in np.linspace(cent[:, 1].max(), cent[:, 1].min(), 5) for a in np.linspace(cent[:, 0].min(), cent[:, 0].max(), 5)], "float32")
gen = dec2.predict(grid, verbose=0)                            # 사진에 없던 좌표도 그림이 됨
z_mix = 0.5 * (cent[0] + cent[1])                               # 0과 1의 중간
mix = dec2.predict(z_mix[None], verbose=0)[0].reshape(8, 8)
print("잠재 좌표 5×5 격자 → 그린 사진 25장, 밝기 평균", round(float(gen.mean()), 3))
print("0과 1 사이 좌표에서 그린 사진(밝기 0~9):")
for row in mix: print("  " + "".join(str(int(v * 9.99)) for v in row))''',
 [("x̂ = g(z), z는 아무 좌표", "dec2.predict(grid", "디코더만 쓰면 요약에서 사진을 '떠올릴' 수 있음"),
  ("중간 좌표 = ½(z₀ + z₁)", "0.5 * (cent[0] + cent[1])", "두 숫자 사이를 섞은 상상")]),

("gan", "GAN — 위조범과 감별사의 경쟁", '''keras.utils.set_random_seed(1)
G = keras.Sequential([keras.Input(shape=(8,)), keras.layers.Dense(64, activation="relu"), keras.layers.Dense(64, activation="sigmoid")], name="G")   # 잡음 z → 가짜 사진
D = keras.Sequential([keras.Input(shape=(64,)), keras.layers.Dense(64, activation="relu"), keras.layers.Dense(1, activation="sigmoid")], name="D")   # 사진 → 진짜일 확률
bce = keras.losses.BinaryCrossentropy(); optG, optD = keras.optimizers.Adam(1e-3), keras.optimizers.Adam(1e-3)
real_all = X[tr]

@tf.function
def step(real):
    z = tf.random.normal((tf.shape(real)[0], 8))
    with tf.GradientTape() as tD, tf.GradientTape() as tG:
        fake = G(z, training=True)
        p_real, p_fake = D(real, training=True), D(fake, training=True)
        lossD = bce(tf.ones_like(p_real), p_real) + bce(tf.zeros_like(p_fake), p_fake)   # 감별사: 진짜는 1, 가짜는 0
        lossG = bce(tf.ones_like(p_fake), p_fake)                                          # 위조범: 가짜를 1로 속이기
    optD.apply_gradients(zip(tD.gradient(lossD, D.trainable_weights), D.trainable_weights))
    optG.apply_gradients(zip(tG.gradient(lossG, G.trainable_weights), G.trainable_weights))
    return lossD, lossG, tf.reduce_mean(p_fake)

rng = np.random.default_rng(0); LOG, SNAP = [], {}
z_fixed = tf.random.normal((8, 8), seed=7)
for s in range(1, 3001):
    lD, lG, pf = step(real_all[rng.integers(0, len(real_all), 64)])
    if s % 100 == 0: LOG.append((s, float(lD), float(lG), float(pf)))
    if s in (1, 300, 1000, 3000): SNAP[s] = G(z_fixed).numpy()
for s, lD, lG, pf in LOG[::6] + [LOG[-1]]:
    print(f"{s:5d}걸음 | 감별사 손실 {lD:.3f} | 위조범 손실 {lG:.3f} | 가짜를 진짜로 본 확률 평균 {pf:.3f}")''',
 [("min_G max_D E[log D(x)] + E[log(1 − D(G(z)))]", "lossD = bce(tf.ones_like(p_real), p_real) + bce(tf.zeros_like(p_fake), p_fake)", "감별사는 진짜·가짜를 가르게 배움"),
  ("G는 D(G(z))를 1로", "lossG = bce(tf.ones_like(p_fake), p_fake)", "위조범은 감별사를 속이게 배움"),
  ("번갈아 한 걸음씩", "optD.apply_gradients", "두 신경망이 같은 걸음에서 각자 고침")]),

("judge", "가짜를 판정하기 — 숫자 분류기와 가짜 탐지기", '''keras.utils.set_random_seed(0)
clf = keras.Sequential([keras.Input(shape=(64,)), keras.layers.Dense(64, activation="relu"), keras.layers.Dense(10, activation="softmax")])
clf.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"]); clf.fit(X[tr], t[tr], epochs=60, verbose=0)
fakes = G(tf.random.normal((500, 8), seed=3)).numpy()
pf = clf.predict(fakes, verbose=0); pr = clf.predict(X[te], verbose=0)
print(f"숫자 분류기의 확신 평균 — 진짜 시험 사진 {pr.max(1).mean():.3f} · GAN 가짜 {pf.max(1).mean():.3f}")
print("가짜 500장을 분류기가 고른 숫자 분포:", np.bincount(pf.argmax(1), minlength=10).tolist())
# 가짜 탐지기: 진짜(학습용) 대 가짜를 가르는 새 분류기 → 처음 보는 진짜·가짜로 시험
fk_tr, fk_te = G(tf.random.normal((1200, 8), seed=4)).numpy(), G(tf.random.normal((597, 8), seed=5)).numpy()
det = keras.Sequential([keras.Input(shape=(64,)), keras.layers.Dense(32, activation="relu"), keras.layers.Dense(1, activation="sigmoid")])
det.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
det.fit(np.vstack([X[tr], fk_tr]), np.r_[np.ones(1200), np.zeros(1200)], epochs=30, verbose=0)
print(f"가짜 탐지기 정확도(처음 보는 진짜 597 · 가짜 597): {det.evaluate(np.vstack([X[te], fk_te]), np.r_[np.ones(597), np.zeros(597)], verbose=0)[1]:.3f}")''',
 [("확신 = max p", "pf.max(1).mean()", "가짜 사진을 숫자 분류기가 얼마나 '숫자답게' 보나"),
  ("가짜 탐지기", 'loss="binary_crossentropy"', "진짜 1, 가짜 0 — 딥페이크 탐지의 가장 단순한 모양")]),
]
